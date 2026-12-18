from pathlib import Path
import gzip
import numpy as np
import pandas as pd
import scanpy as sc

BASE = Path("/mnt/e/Projection/scRNAseq-egfp-krt8-adi")
H5AD = BASE / "data/processed/adata_tulane_normalized.h5ad"
META = BASE / "data/input/GSE141259_HighResolution_cellinfo.csv.gz"
BARCODES = BASE / "data/input/GSE141259_HighResolution_barcodes.txt.gz"

OUT = Path("results/reports/h5ad_barcode_qc_diagnostic.txt")
OUT.parent.mkdir(parents=True, exist_ok=True)

lines = []

def log(x=""):
    lines.append(str(x))
    print(x)

# 1. Read raw metadata and barcodes
metadata = pd.read_csv(META)
with gzip.open(BARCODES, "rt") as f:
    raw_barcodes = [x.strip() for x in f if x.strip()]

log("=== RAW METADATA ===")
log(f"Metadata shape: {metadata.shape}")
log(f"Metadata columns: {metadata.columns.tolist()}")
log(f"Raw barcode count: {len(raw_barcodes)}")
log(f"Metadata first barcodes: {metadata.iloc[:5, 0].tolist()}")
log(f"Raw barcode examples: {raw_barcodes[:5]}")

barcode_col = "cell_barcode" if "cell_barcode" in metadata.columns else None
if barcode_col is None:
    candidates = [
        c for c in metadata.columns
        if "barcode" in c.lower() or "cell" in c.lower()
    ]
    log(f"Possible barcode columns: {candidates}")
    raise RuntimeError("Could not identify metadata barcode column.")

raw_set = set(raw_barcodes)
meta_set = set(metadata[barcode_col].astype(str))

log(f"Metadata/raw barcode exact match: {meta_set == raw_set}")
log(f"Metadata barcodes absent from barcode file: {len(meta_set - raw_set)}")
log(f"Barcode-file entries absent from metadata: {len(raw_set - meta_set)}")

# 2. Read H5AD in backed mode
log("\n=== H5AD ===")
adata = sc.read_h5ad(H5AD, backed="r")

obs_names = pd.Index(adata.obs_names.astype(str))
log(f"H5AD shape: {adata.shape}")
log(f"obs columns: {adata.obs.columns.tolist()}")
log(f"First 10 obs_names: {obs_names[:10].tolist()}")

# Check exact matching and suffix matching
exact = obs_names.isin(raw_set)
suffix = pd.Index([x.split("_", 1)[-1] for x in obs_names])
suffix_match = suffix.isin(raw_set)

log(f"Exact H5AD obs_name matches raw barcodes: {int(exact.sum())}/{len(obs_names)}")
log(f"Suffix matches raw barcodes: {int(suffix_match.sum())}/{len(obs_names)}")

# Check whether suffix is unique
log(f"Unique H5AD suffixes: {suffix.nunique()}")
log(f"Duplicate H5AD suffixes: {int(suffix.duplicated().sum())}")

# Check whether suffix order matches metadata order
if len(suffix) == len(metadata):
    same_order = np.array_equal(
        suffix.to_numpy(),
        metadata[barcode_col].astype(str).to_numpy()
    )
    log(f"Suffix order matches metadata order: {same_order}")

# 3. Inspect H5AD QC columns
log("\n=== H5AD QC METRICS ===")
obs = adata.obs

for col in [
    "total_counts", "n_genes", "n_genes_by_counts",
    "total_counts_mt", "pct_counts_mt"
]:
    if col in obs:
        x = pd.to_numeric(obs[col], errors="coerce")
        log(
            f"{col}: dtype={obs[col].dtype}, "
            f"non-null={x.notna().sum()}, "
            f"min={x.min()}, median={x.median()}, max={x.max()}"
        )
    else:
        log(f"{col}: MISSING")

if {"total_counts_mt", "pct_counts_mt", "total_counts"}.issubset(obs.columns):
    total = pd.to_numeric(obs["total_counts"], errors="coerce").to_numpy()
    mt = pd.to_numeric(obs["total_counts_mt"], errors="coerce").to_numpy()
    pct = pd.to_numeric(obs["pct_counts_mt"], errors="coerce").to_numpy()

    calculated = np.divide(
        mt * 100,
        total,
        out=np.full_like(mt, np.nan, dtype=float),
        where=total != 0
    )
    valid = np.isfinite(calculated) & np.isfinite(pct)

    if valid.any():
        diff = np.abs(calculated[valid] - pct[valid])
        log(f"pct_counts_mt formula max absolute difference: {diff.max()}")
        log(f"pct_counts_mt formula median absolute difference: {np.median(diff)}")

# 4. Inspect mitochondrial gene annotation
log("\n=== MITOCHONDRIAL GENE ANNOTATION ===")
log(f"var columns: {adata.var.columns.tolist()}")

if "mt" in adata.var.columns:
    mt_flag = adata.var["mt"].fillna(False).astype(bool)
    log(f"Genes marked mt=True: {int(mt_flag.sum())}")
    log(f"Example mitochondrial genes: {adata.var_names[mt_flag][:30].tolist()}")
else:
    log("No 'mt' column found in var.")

log("\n=== INTERPRETATION NOTE ===")
log("H5AD X is backed float32 and has no raw/layers according to prior audit.")
log("Do not treat X as raw counts without provenance confirmation.")
log("This script does not modify any input files.")

adata.file.close()

OUT.write_text("\n".join(lines), encoding="utf-8")
log(f"\nREPORT SAVED: {OUT.resolve()}")

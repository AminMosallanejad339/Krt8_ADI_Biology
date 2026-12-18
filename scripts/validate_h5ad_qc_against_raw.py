from pathlib import Path
import gzip
import numpy as np
import pandas as pd
import scanpy as sc

from scipy.io import mmread
from scipy import sparse
from scipy.stats import pearsonr, spearmanr

BASE = Path("/mnt/e/Projection/scRNAseq-egfp-krt8-adi")
RAW = BASE / "data/input"

H5AD_FILE = BASE / "data/processed/adata_tulane_normalized.h5ad"
META_FILE = RAW / "GSE141259_HighResolution_cellinfo.csv.gz"
BARCODE_FILE = RAW / "GSE141259_HighResolution_barcodes.txt.gz"
GENE_FILE = RAW / "GSE141259_HighResolution_genes.txt.gz"
MATRIX_FILE = RAW / "GSE141259_HighResolution_rawcounts.mtx.gz"

OUT = Path("results/reports/raw_h5ad_qc_validation.txt")
OUT.parent.mkdir(parents=True, exist_ok=True)

lines = []

def log(message=""):
    message = str(message)
    print(message)
    lines.append(message)

def compare(label, a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    valid = np.isfinite(a) & np.isfinite(b)

    a, b = a[valid], b[valid]

    log(f"\n{label}")
    log(f"Compared cells: {len(a)}")

    if len(a) == 0:
        log("No valid values.")
        return

    diff = a - b
    log(f"Exact matches: {np.isclose(a, b, rtol=1e-5, atol=1e-5).sum()}/{len(a)}")
    log(f"Mean absolute difference: {np.mean(np.abs(diff)):.8f}")
    log(f"Maximum absolute difference: {np.max(np.abs(diff)):.8f}")

    if len(a) > 1 and np.std(a) > 0 and np.std(b) > 0:
        log(f"Pearson r: {pearsonr(a, b).statistic:.6f}")
        log(f"Spearman rho: {spearmanr(a, b).statistic:.6f}")

# 1. Read metadata correctly: tab-separated
log("=== 1. READ METADATA ===")

metadata = pd.read_csv(META_FILE, sep="\t")
log(f"Metadata shape: {metadata.shape}")
log(f"Columns: {metadata.columns.tolist()}")

required = ["cell_barcode", "percent_mito", "n_counts", "n_genes"]
missing = [x for x in required if x not in metadata.columns]
if missing:
    raise ValueError(f"Missing metadata columns: {missing}")

metadata["cell_barcode"] = metadata["cell_barcode"].astype(str)

# 2. Read barcodes and genes
log("\n=== 2. READ RAW FEATURES ===")

with gzip.open(BARCODE_FILE, "rt") as f:
    barcodes = [x.strip() for x in f if x.strip()]

with gzip.open(GENE_FILE, "rt") as f:
    genes = [x.strip() for x in f if x.strip()]

log(f"Barcodes: {len(barcodes)}")
log(f"Genes: {len(genes)}")
log(f"Unique barcodes: {len(set(barcodes))}")
log(f"Unique genes: {len(set(genes))}")

# 3. Read raw matrix
log("\n=== 3. READ RAW COUNTS MATRIX ===")

with gzip.open(MATRIX_FILE, "rb") as f:
    matrix = mmread(f).tocsr()

log(f"Raw matrix shape: {matrix.shape}")
log(f"Raw matrix nnz: {matrix.nnz}")

if matrix.shape != (len(barcodes), len(genes)):
    raise ValueError(
        "Matrix dimensions do not match barcode/gene files: "
        f"{matrix.shape}"
    )

raw_total = np.asarray(matrix.sum(axis=1)).ravel()
raw_detected = np.asarray((matrix > 0).sum(axis=1)).ravel()

log(f"Raw total counts: min={raw_total.min()}, median={np.median(raw_total)}, max={raw_total.max()}")
log(f"Raw detected genes: min={raw_detected.min()}, median={np.median(raw_detected)}, max={raw_detected.max()}")

# 4. Read H5AD
log("\n=== 4. READ H5AD ===")

adata = sc.read_h5ad(H5AD_FILE, backed="r")
obs = adata.obs.copy()
obs.index = obs.index.astype(str)

log(f"H5AD shape: {adata.shape}")
log(f"H5AD obs columns: {obs.columns.tolist()}")

# 5. Align all sources by barcode
log("\n=== 5. BARCODE ALIGNMENT ===")

raw_df = pd.DataFrame({
    "cell_barcode": barcodes,
    "raw_total": raw_total,
    "raw_detected": raw_detected
})

meta = metadata.set_index("cell_barcode")
raw = raw_df.set_index("cell_barcode")

log(f"Raw/meta exact barcode set match: {set(raw.index) == set(meta.index)}")
log(f"Raw/H5AD exact obs_name set match: {set(raw.index) == set(obs.index)}")

common = raw.index.intersection(meta.index).intersection(obs.index)
log(f"Common cells across all three sources: {len(common)}")

if len(common) == 0:
    raise RuntimeError("No common cell barcodes; stopping validation.")

raw = raw.loc[common]
meta = meta.loc[common]
obs = obs.loc[common]

# 6. Compare raw counts with H5AD metadata
log("\n=== 6. RAW COUNTS VS H5AD ===")

if "total_counts" in obs:
    compare("Raw row sums vs H5AD total_counts",
            raw["raw_total"], obs["total_counts"])

if "n_genes_by_counts" in obs:
    compare("Raw detected genes vs H5AD n_genes_by_counts",
            raw["raw_detected"], obs["n_genes_by_counts"])

if "n_genes" in obs:
    compare("Raw detected genes vs H5AD n_genes",
            raw["raw_detected"], obs["n_genes"])

# 7. Compare metadata counts
log("\n=== 7. RAW COUNTS VS CELLINFO ===")

compare("Raw row sums vs metadata n_counts",
        raw["raw_total"], meta["n_counts"])

compare("Raw detected genes vs metadata n_genes",
        raw["raw_detected"], meta["n_genes"])

# 8. Mitochondrial gene validation
log("\n=== 8. MITOCHONDRIAL GENES ===")

if "mt" not in adata.var.columns:
    log("H5AD var has no 'mt' annotation; mitochondrial validation skipped.")
else:
    mt_mask = adata.var["mt"].fillna(False).astype(bool).to_numpy()
    h5ad_genes = pd.Index(adata.var_names.astype(str))

    mt_genes = set(h5ad_genes[mt_mask])
    raw_gene_index = {g: i for i, g in enumerate(genes)}

    matched_mt = [g for g in mt_genes if g in raw_gene_index]
    mt_indices = [raw_gene_index[g] for g in matched_mt]

    log(f"H5AD genes marked mitochondrial: {len(mt_genes)}")
    log(f"Matched mitochondrial genes in raw matrix: {len(matched_mt)}")
    log(f"Example matched genes: {matched_mt[:20]}")

    if mt_indices:
        raw_mt = np.asarray(matrix[:, mt_indices].sum(axis=1)).ravel()
        raw_pct_mt = np.divide(
            raw_mt * 100,
            raw_total,
            out=np.full(len(raw_total), np.nan),
            where=raw_total != 0
        )

        compare("Raw mitochondrial percentage vs H5AD pct_counts_mt",
                raw_pct_mt,
                obs["pct_counts_mt"])

        # Metadata percent_mito appears to be a fraction, not a percentage.
        compare("Raw mitochondrial fraction vs metadata percent_mito",
                raw_pct_mt / 100,
                meta["percent_mito"])

        compare("Raw mitochondrial percentage vs H5AD total_counts_mt",
                raw_mt,
                obs["total_counts_mt"])
    else:
        log("No mitochondrial genes matched; do not infer QC validity.")

# 9. Save report
adata.file.close()

OUT.write_text("\n".join(lines), encoding="utf-8")
log(f"\nREPORT SAVED: {OUT.resolve()}")

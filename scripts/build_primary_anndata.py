from pathlib import Path
import gzip
import argparse
import os

import numpy as np
import pandas as pd
import scanpy as sc
import anndata as ad

from scipy import sparse
from scipy.io import mmread

BASE = Path("/mnt/e/Projection/scRNAseq-egfp-krt8-adi")
RAW = BASE / "data/input"

MATRIX_FILE = RAW / "GSE141259_HighResolution_rawcounts.mtx.gz"
BARCODE_FILE = RAW / "GSE141259_HighResolution_barcodes.txt.gz"
GENE_FILE = RAW / "GSE141259_HighResolution_genes.txt.gz"
META_FILE = RAW / "GSE141259_HighResolution_cellinfo.csv.gz"

H5AD_REFERENCE = (
    BASE / "data/processed/adata_tulane_normalized.h5ad"
)

OUTPUT = Path("data/processed/GSE141259_primary_raw.h5ad")
TEMP = OUTPUT.with_suffix(".tmp.h5ad")
REPORT = Path("results/reports/primary_anndata_build_report.txt")

parser = argparse.ArgumentParser()
parser.add_argument(
    "--force",
    action="store_true",
    help="Allow replacing an existing output file."
)
args = parser.parse_args()

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
REPORT.parent.mkdir(parents=True, exist_ok=True)

if OUTPUT.exists() and not args.force:
    raise FileExistsError(
        f"{OUTPUT} already exists. "
        "Inspect it first or rerun with --force."
    )

if TEMP.exists():
    raise FileExistsError(
        f"Temporary file already exists: {TEMP}. "
        "Inspect/remove it manually before rerunning."
    )

report = []

def log(message):
    print(message)
    report.append(str(message))

def read_gzip_lines(path):
    with gzip.open(path, "rt") as f:
        return [line.strip() for line in f if line.strip()]

log("=== PRIMARY ANNData BUILD ===")

# 1. Read identifiers
barcodes = read_gzip_lines(BARCODE_FILE)
genes = read_gzip_lines(GENE_FILE)

log(f"Barcodes: {len(barcodes)}")
log(f"Genes: {len(genes)}")

if len(set(barcodes)) != len(barcodes):
    raise ValueError("Duplicate cell barcodes detected.")

if len(set(genes)) != len(genes):
    raise ValueError("Duplicate gene names detected.")

# 2. Read metadata with tab delimiter
metadata = pd.read_csv(META_FILE, sep="\t")

if "cell_barcode" not in metadata.columns:
    raise ValueError("cell_barcode column is missing.")

metadata["cell_barcode"] = metadata["cell_barcode"].astype(str)

if metadata["cell_barcode"].duplicated().any():
    raise ValueError("Duplicate metadata cell barcodes detected.")

if set(metadata["cell_barcode"]) != set(barcodes):
    raise ValueError("Metadata/barcode sets do not match.")

metadata = metadata.set_index("cell_barcode").loc[barcodes].copy()

log(f"Metadata shape: {metadata.shape}")
log("Metadata barcode order aligned.")

# 3. Read raw count matrix
log("Reading raw Matrix Market matrix...")

with gzip.open(MATRIX_FILE, "rb") as f:
    counts = mmread(f).tocsr()

if counts.shape != (len(barcodes), len(genes)):
    raise ValueError(
        f"Unexpected matrix dimensions: {counts.shape}"
    )

if counts.nnz and np.any(counts.data < 0):
    raise ValueError("Negative count values detected.")

if counts.nnz and not np.all(
    np.isclose(counts.data, np.round(counts.data))
):
    raise ValueError("Non-integer raw counts detected.")

counts = counts.astype(np.int32)
counts.sum_duplicates()
counts.sort_indices()

log(f"Raw matrix shape: {counts.shape}")
log(f"Nonzero entries: {counts.nnz}")
log(f"Matrix dtype: {counts.dtype}")

# 4. Calculate QC directly from raw counts
log("Calculating raw-derived QC metrics...")

raw_total = np.asarray(counts.sum(axis=1)).ravel()
raw_detected = np.asarray((counts > 0).sum(axis=1)).ravel()

# 5. Obtain mitochondrial annotation from validated H5AD
log("Reading mitochondrial gene annotation...")

reference = sc.read_h5ad(H5AD_REFERENCE, backed="r")

if "mt" not in reference.var.columns:
    reference.file.close()
    raise ValueError("Reference H5AD has no var['mt'] annotation.")

reference_mt = set(
    reference.var_names[
        reference.var["mt"].fillna(False).astype(bool).to_numpy()
    ].astype(str)
)

reference.file.close()

mt_mask = np.array([gene in reference_mt for gene in genes], dtype=bool)

if mt_mask.sum() != 25:
    raise ValueError(
        f"Expected 25 validated mitochondrial genes; "
        f"found {mt_mask.sum()}. Review annotation."
    )

mt_indices = np.flatnonzero(mt_mask)
raw_mt = np.asarray(counts[:, mt_indices].sum(axis=1)).ravel()

raw_pct_mt = np.divide(
    raw_mt * 100.0,
    raw_total,
    out=np.zeros(len(raw_total), dtype=np.float64),
    where=raw_total > 0
)

log(f"Mitochondrial genes: {int(mt_mask.sum())}")

# 6. Add clearly named QC columns; preserve original metadata
metadata["raw_total_counts"] = raw_total
metadata["raw_n_genes_by_counts"] = raw_detected
metadata["raw_total_counts_mt"] = raw_mt
metadata["raw_pct_counts_mt"] = raw_pct_mt

# 7. Build AnnData
var = pd.DataFrame(
    {"mt": mt_mask},
    index=pd.Index(genes, name="gene_symbol")
)

adata = ad.AnnData(
    X=counts,
    obs=metadata,
    var=var
)

adata.uns["project"] = "Krt8-ADI-Biology"
adata.uns["dataset"] = "GSE141259_HighResolution"
adata.uns["count_source"] = "Original raw Matrix Market counts"
adata.uns["qc_provenance"] = (
    "QC metrics calculated directly from the complete raw count matrix."
)
adata.uns["mitochondrial_annotation_source"] = (
    "Validated var['mt'] annotation from the existing H5AD reference, "
    "matched by gene symbol."
)

# Preserve an explicit raw-count layer
adata.layers["counts"] = counts.copy()

# 8. Validate in-memory object
assert adata.shape == (32559, 24051)
assert adata.obs_names.is_unique
assert adata.var_names.is_unique
assert adata.layers["counts"].shape == adata.shape
assert np.array_equal(
    np.asarray(adata.X.sum(axis=1)).ravel(),
    raw_total
)

log(f"AnnData shape: {adata.shape}")
log(f"Observation columns: {adata.obs.columns.tolist()}")
log(f"Variable columns: {adata.var.columns.tolist()}")
log(f"Layers: {list(adata.layers.keys())}")

# 9. Write temporary file
log(f"Writing temporary file: {TEMP}")

adata.write_h5ad(TEMP, compression="gzip")

# 10. Reopen and validate written file
log("Reopening temporary file for independent validation...")

check = sc.read_h5ad(TEMP, backed="r")

if check.shape != (32559, 24051):
    check.file.close()
    raise ValueError("Output shape validation failed.")

if not check.obs_names.is_unique or not check.var_names.is_unique:
    check.file.close()
    raise ValueError("Output identifiers are not unique.")

if "counts" not in check.layers:
    check.file.close()
    raise ValueError("Raw counts layer is missing.")

if not np.array_equal(
    check.obs["raw_total_counts"].to_numpy(),
    raw_total
):
    check.file.close()
    raise ValueError("QC total-count validation failed.")

if not np.array_equal(
    check.obs["raw_n_genes_by_counts"].to_numpy(),
    raw_detected
):
    check.file.close()
    raise ValueError("QC detected-gene validation failed.")

if int(check.var["mt"].sum()) != 25:
    check.file.close()
    raise ValueError("Mitochondrial annotation validation failed.")

check.file.close()

# 11. Publish only after successful validation
os.replace(TEMP, OUTPUT)

log("VALIDATION: PASSED")
log(f"FINAL OUTPUT: {OUTPUT.resolve()}")
log(f"File size: {OUTPUT.stat().st_size / (1024**2):.2f} MB")

REPORT.write_text("\n".join(report), encoding="utf-8")
log(f"REPORT: {REPORT.resolve()}")

print("\nPRIMARY ANNData BUILD COMPLETED SUCCESSFULLY.")

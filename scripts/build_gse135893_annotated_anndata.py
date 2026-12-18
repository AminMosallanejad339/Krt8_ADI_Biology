from pathlib import Path
import gc
import gzip
import json
import os

import numpy as np
import pandas as pd
import scipy.io
import scipy.sparse as sp
import anndata as ad

BASE = Path("/mnt/e/Projection/Krt8-ADI-Biology")
RAW = BASE / "data/raw/GSE135893"
OUTDIR = BASE / "data/processed"
REPORTDIR = BASE / "results/reports"

MATRIX = RAW / "GSE135893_matrix.mtx.gz"
GENES = RAW / "GSE135893_genes.tsv.gz"
BARCODES = RAW / "GSE135893_barcodes.tsv.gz"
METADATA = RAW / "GSE135893_IPF_metadata.csv.gz"

OUT = OUTDIR / "GSE135893_annotated_raw_counts.h5ad"
REPORT = REPORTDIR / "GSE135893_anndata_build_report.txt"

OUTDIR.mkdir(parents=True, exist_ok=True)
REPORTDIR.mkdir(parents=True, exist_ok=True)

# Never overwrite an existing output.
if OUT.exists():
    raise FileExistsError(
        f"Output already exists; refusing to overwrite: {OUT}"
    )

# Memory preflight.
try:
    import psutil
    available_gib = psutil.virtual_memory().available / (1024**3)
except ImportError:
    available_gib = None

if available_gib is not None:
    print(f"Available RAM: {available_gib:.1f} GiB")
    if available_gib < 14:
        raise MemoryError(
            "Less than 14 GiB RAM available. Close other applications "
            "and rerun; no output has been created."
        )

print("Reading gene and barcode identifiers...")
genes = pd.read_csv(GENES, header=None, sep="\t", compression="gzip")[0].astype(str).tolist()

with gzip.open(BARCODES, "rt") as f:
    barcodes = [line.strip() for line in f if line.strip()]

if len(genes) != len(set(genes)):
    raise ValueError("Duplicate gene identifiers detected.")
if len(barcodes) != len(set(barcodes)):
    raise ValueError("Duplicate barcodes detected.")

print("Reading metadata...")
obs = pd.read_csv(
    METADATA,
    compression="gzip",
    sep=None,
    engine="python",
    dtype=str
)

barcode_col = obs.columns[0]
obs["barcode_id"] = obs[barcode_col].astype(str)

if obs["barcode_id"].duplicated().any():
    raise ValueError("Duplicate metadata barcodes detected.")

barcode_to_col = {barcode: i for i, barcode in enumerate(barcodes)}

missing = [
    barcode for barcode in obs["barcode_id"]
    if barcode not in barcode_to_col
]
if missing:
    raise ValueError(
        f"{len(missing)} metadata barcodes are absent from raw matrix."
    )

# Preserve metadata row order in the resulting AnnData.
selected_columns = np.asarray(
    [barcode_to_col[b] for b in obs["barcode_id"]],
    dtype=np.int64
)

if len(set(selected_columns.tolist())) != len(selected_columns):
    raise ValueError("Selected matrix columns are not unique.")

print("Loading sparse Matrix Market matrix...")
matrix = scipy.io.mmread(MATRIX)

if not sp.issparse(matrix):
    raise TypeError("Matrix Market input was not read as a sparse matrix.")

matrix = matrix.tocoo(copy=False)

if matrix.shape != (len(genes), len(barcodes)):
    raise ValueError(
        f"Matrix shape {matrix.shape} does not match "
        f"genes/barcodes {(len(genes), len(barcodes))}."
    )

if matrix.nnz != 338061955:
    raise ValueError(f"Unexpected nnz: {matrix.nnz}")

if np.any(matrix.data < 0):
    raise ValueError("Negative count values detected.")

if not np.all(np.equal(matrix.data, np.floor(matrix.data))):
    raise ValueError("Non-integer values detected in raw count matrix.")

print("Extracting annotated cells in metadata order...")

# Map original matrix columns to output cell positions.
column_map = np.full(len(barcodes), -1, dtype=np.int32)
column_map[selected_columns] = np.arange(
    len(selected_columns), dtype=np.int32
)

# Filter COO entries without converting the full matrix to CSR.
mapped_columns = column_map[matrix.col]
mask = mapped_columns >= 0

selected_genes = matrix.row[mask].astype(np.int32, copy=False)
selected_cells = mapped_columns[mask].astype(np.int32, copy=False)
selected_counts = matrix.data[mask].astype(np.int32, copy=False)

if selected_counts.size == 0:
    raise ValueError("No matrix entries remained after barcode selection.")

X = sp.coo_matrix(
    (selected_counts, (selected_cells, selected_genes)),
    shape=(len(obs), len(genes)),
    dtype=np.int32
).tocsr()

X.sum_duplicates()
X.sort_indices()

# Release large intermediate objects before writing.
del matrix, mapped_columns, mask
del selected_genes, selected_cells, selected_counts
del column_map, selected_columns
gc.collect()

if X.shape != (len(obs), len(genes)):
    raise ValueError(f"Unexpected output shape: {X.shape}")

if X.nnz == 0:
    raise ValueError("Output matrix contains no nonzero values.")

# Metadata indexed by the exact cell barcode.
obs = obs.set_index("barcode_id", drop=True)
obs.index.name = "barcode"

var = pd.DataFrame(index=pd.Index(genes, name="gene"))

adata = ad.AnnData(X=X, obs=obs, var=var)

# Explicit provenance; X contains unnormalized raw counts.
adata.uns["data_provenance"] = {
    "geo_series": "GSE135893",
    "matrix_orientation_original": "genes_by_barcodes",
    "matrix_orientation_anndata": "cells_by_genes",
    "cell_selection": "barcodes present in supplied GEO metadata",
    "normalization_applied": False,
    "qc_filtering_applied": False,
    "raw_counts_preserved_in_X": True,
    "separate_counts_layer": False,
}

# Compare raw matrix library sums with metadata nCount_RNA if available.
report_lines = [
    "GSE135893 AnnData build report",
    "================================",
    f"AnnData shape: {adata.shape}",
    f"Nonzero entries: {adata.X.nnz}",
    f"X dtype: {adata.X.dtype}",
    f"X sparse format: {adata.X.getformat()}",
    f"Raw count minimum: {adata.X.data.min()}",
    f"Raw count maximum: {adata.X.data.max()}",
    f"Raw count sum: {int(adata.X.sum())}",
    "Normalization applied: no",
    "QC filtering applied: no",
    "Separate counts layer: no; raw counts are stored in X",
]

if "nCount_RNA" in adata.obs.columns:
    reported = pd.to_numeric(
        adata.obs["nCount_RNA"], errors="coerce"
    ).to_numpy()
    observed = np.asarray(adata.X.sum(axis=1)).ravel()

    valid = np.isfinite(reported)
    equal = valid & (reported == observed)

    report_lines.extend([
        "",
        "[nCount_RNA comparison]",
        f"Comparable metadata values: {int(valid.sum())}",
        f"Exact matches: {int(equal.sum())}",
        f"Exact match fraction: "
        f"{equal.sum() / valid.sum():.4f}" if valid.any()
        else "Exact match fraction: unavailable",
    ])

# Save atomically to avoid leaving a partial final file.
tmp = OUT.with_suffix(".h5ad.tmp")
try:
    adata.write_h5ad(tmp, compression="gzip")
    os.replace(tmp, OUT)
except Exception:
    if tmp.exists():
        tmp.unlink()
    raise

report_lines.extend([
    "",
    f"Output: {OUT}",
    f"Output size bytes: {OUT.stat().st_size}",
])

REPORT.write_text("\n".join(report_lines) + "\n", encoding="utf-8")

print("\n".join(report_lines))
print(f"\nReport saved: {REPORT}")
print("Build completed successfully.")

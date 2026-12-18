
from pathlib import Path

import numpy as np
import pandas as pd
import scanpy as sc
from scipy import sparse

ROOT = Path(__file__).resolve().parents[1]
H5AD = ROOT / "data/processed/GSE141259_primary_raw.h5ad"

print("=== INDEPENDENT PRIMARY ANNData VERIFICATION ===")

assert H5AD.exists(), f"Missing file: {H5AD}"

adata = sc.read_h5ad(H5AD)

print("Shape:", adata.shape)
print("X type:", type(adata.X).__name__)
print("X dtype:", adata.X.dtype)
print("Layers:", list(adata.layers.keys()))

assert adata.shape == (32559, 24051)
assert "counts" in adata.layers
assert adata.obs_names.is_unique
assert adata.var_names.is_unique

X = adata.X
C = adata.layers["counts"]

if sparse.issparse(X):
    assert sparse.issparse(C)
    assert (X != C).nnz == 0
else:
    assert np.array_equal(X, C)

print("X and counts layer: IDENTICAL")

if sparse.issparse(C):
    values = C.data
else:
    values = np.asarray(C).ravel()

assert np.isfinite(values).all()
assert (values >= 0).all()
assert np.all(values == np.floor(values))

print("Counts: finite, nonnegative integers")

row_sums = np.asarray(C.sum(axis=1)).ravel()
detected = np.asarray((C > 0).sum(axis=1)).ravel()

assert np.array_equal(
    row_sums,
    adata.obs["raw_total_counts"].to_numpy()
)

assert np.array_equal(
    detected,
    adata.obs["raw_n_genes_by_counts"].to_numpy()
)

print("Raw total counts: VERIFIED")
print("Detected genes: VERIFIED")

mt = adata.var["mt"].fillna(False).to_numpy(dtype=bool)
assert mt.sum() == 25

if sparse.issparse(C):
    mt_counts = np.asarray(C[:, mt].sum(axis=1)).ravel()
else:
    mt_counts = C[:, mt].sum(axis=1)

assert np.array_equal(
    mt_counts,
    adata.obs["raw_total_counts_mt"].to_numpy()
)

expected_pct = np.divide(
    mt_counts,
    row_sums,
    out=np.zeros_like(mt_counts, dtype=float),
    where=row_sums > 0
) * 100

assert np.allclose(
    expected_pct,
    adata.obs["raw_pct_counts_mt"].to_numpy(),
    rtol=1e-6,
    atol=1e-6
)

print("Mitochondrial QC metrics: VERIFIED")

print("\nSample count:", adata.obs["sample_id"].nunique())
print("Cell annotations:", adata.obs["cell_type"].nunique())
print("Total counts range:", int(row_sums.min()), "-", int(row_sums.max()))

print("\nINDEPENDENT VERIFICATION: PASSED")

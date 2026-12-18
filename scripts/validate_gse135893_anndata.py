from pathlib import Path
import numpy as np
import pandas as pd
import scipy.sparse as sp
import anndata as ad

BASE = Path("/mnt/e/Projection/Krt8-ADI-Biology")
H5AD = BASE / "data/processed/GSE135893_annotated_raw_counts.h5ad"
META = BASE / "data/raw/GSE135893/GSE135893_IPF_metadata.csv.gz"
REPORT = BASE / "results/reports/GSE135893_anndata_validation.txt"

adata = ad.read_h5ad(H5AD)

assert adata.shape == (114396, 33694)
assert sp.issparse(adata.X)
assert adata.X.getformat() == "csr"
assert adata.X.dtype == np.int32
assert adata.obs_names.is_unique
assert adata.var_names.is_unique
assert np.all(adata.X.data >= 0)
assert np.all(adata.X.data == np.floor(adata.X.data))

metadata = pd.read_csv(
    META, compression="gzip", sep=None, engine="python", dtype=str
)
metadata_ids = metadata.iloc[:, 0].astype(str).tolist()

assert list(adata.obs_names) == metadata_ids

# Verify raw library sums after reloading from disk.
observed = np.asarray(adata.X.sum(axis=1)).ravel()
reported = pd.to_numeric(
    adata.obs["nCount_RNA"], errors="coerce"
).to_numpy()

valid = np.isfinite(reported)
matches = valid & (observed == reported)

assert valid.all()
assert matches.all()

# Check that the metadata categories survived serialization.
diagnosis_counts = adata.obs["Diagnosis"].value_counts(dropna=False)
population_counts = adata.obs["population"].value_counts(dropna=False)
celltype_counts = adata.obs["celltype"].value_counts(dropna=False)

lines = [
    "GSE135893 H5AD independent validation",
    "======================================",
    f"Shape: {adata.shape}",
    f"X format: {adata.X.getformat()}",
    f"X dtype: {adata.X.dtype}",
    f"Unique cell barcodes: {adata.obs_names.is_unique}",
    f"Unique genes: {adata.var_names.is_unique}",
    f"Nonzero entries: {adata.X.nnz}",
    f"Total raw counts: {int(adata.X.sum())}",
    f"Metadata barcode order exact: {list(adata.obs_names) == metadata_ids}",
    f"nCount_RNA exact matches: {int(matches.sum())}/{len(matches)}",
    f"nCount_RNA match fraction: {matches.mean():.6f}",
    "",
    "[Diagnosis counts]",
    diagnosis_counts.to_string(),
    "",
    "[Population counts]",
    population_counts.to_string(),
    "",
    "[Cell type counts]",
    celltype_counts.to_string(),
    "",
    "[Provenance]",
    str(adata.uns.get("data_provenance", {})),
]

REPORT.parent.mkdir(parents=True, exist_ok=True)
REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

print("\n".join(lines))
print(f"\nReport saved: {REPORT}")
print("Independent validation passed.")

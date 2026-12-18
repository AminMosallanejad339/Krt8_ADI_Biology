from pathlib import Path
import gzip
import numpy as np
import pandas as pd
import scanpy as sc
from scipy.io import mmread

BASE = Path("/mnt/e/Projection/scRNAseq-egfp-krt8-adi")
RAW = BASE / "data/input"
H5AD_FILE = BASE / "data/processed/adata_tulane_normalized.h5ad"

OUT = Path("results/reports/h5ad_count_difference_investigation.txt")
OUT.parent.mkdir(parents=True, exist_ok=True)

lines = []

def log(x=""):
    print(x)
    lines.append(str(x))

# Raw feature names and matrix
with gzip.open(RAW / "GSE141259_HighResolution_genes.txt.gz", "rt") as f:
    genes = [x.strip() for x in f if x.strip()]

with gzip.open(RAW / "GSE141259_HighResolution_barcodes.txt.gz", "rt") as f:
    barcodes = [x.strip() for x in f if x.strip()]

with gzip.open(RAW / "GSE141259_HighResolution_rawcounts.mtx.gz", "rb") as f:
    raw_matrix = mmread(f).tocsr()

adata = sc.read_h5ad(H5AD_FILE, backed="r")

# Explicit alignment by cell barcode
if set(barcodes) != set(adata.obs_names.astype(str)):
    raise RuntimeError("Raw and H5AD barcode sets do not match.")

adata = adata[barcodes, :]
obs = adata.obs.copy()

raw_gene_index = {g: i for i, g in enumerate(genes)}
h5ad_genes = list(map(str, adata.var_names))
shared_genes = [g for g in h5ad_genes if g in raw_gene_index]
raw_only = [g for g in genes if g not in set(h5ad_genes)]
h5ad_only = [g for g in h5ad_genes if g not in raw_gene_index]

log("=== GENE OVERLAP ===")
log(f"Raw genes: {len(genes)}")
log(f"H5AD genes: {len(h5ad_genes)}")
log(f"Shared genes: {len(shared_genes)}")
log(f"Raw-only genes: {len(raw_only)}")
log(f"H5AD-only genes: {len(h5ad_only)}")
log(f"Raw-only examples: {raw_only[:30]}")
log(f"H5AD-only examples: {h5ad_only[:30]}")

# Raw counts restricted to H5AD feature set
indices = [raw_gene_index[g] for g in shared_genes]
restricted = raw_matrix[:, indices].tocsr()

raw_all_sum = np.asarray(raw_matrix.sum(axis=1)).ravel()
raw_shared_sum = np.asarray(restricted.sum(axis=1)).ravel()
raw_all_detected = np.asarray((raw_matrix > 0).sum(axis=1)).ravel()
raw_shared_detected = np.asarray((restricted > 0).sum(axis=1)).ravel()

h5ad_total = pd.to_numeric(obs["total_counts"]).to_numpy()
h5ad_detected = pd.to_numeric(obs["n_genes_by_counts"]).to_numpy()

def compare(label, a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    d = a - b
    log(f"\n{label}")
    log(f"Exact matches: {np.isclose(a, b, atol=1e-5, rtol=1e-5).sum()}/{len(a)}")
    log(f"Mean absolute difference: {np.mean(np.abs(d)):.8f}")
    log(f"Median absolute difference: {np.median(np.abs(d)):.8f}")
    log(f"Maximum absolute difference: {np.max(np.abs(d)):.8f}")
    log(f"Difference quantiles: {np.quantile(d, [0, .25, .5, .75, 1]).tolist()}")

log("\n=== COUNT COMPARISONS ===")
compare("All raw genes vs H5AD total_counts", raw_all_sum, h5ad_total)
compare("Shared raw genes vs H5AD total_counts", raw_shared_sum, h5ad_total)
compare("All raw genes vs H5AD n_genes_by_counts", raw_all_detected, h5ad_detected)
compare("Shared raw genes vs H5AD n_genes_by_counts", raw_shared_detected, h5ad_detected)

# Compare H5AD X sampled values to understand representation
log("\n=== H5AD X REPRESENTATION ===")
X_sample = adata.X[:min(100, adata.n_obs), :min(100, adata.n_vars)]
values = X_sample.data if hasattr(X_sample, "data") else np.asarray(X_sample).ravel()
values = np.asarray(values)

if values.size:
    log(f"Sampled X values: min={values.min()}, median={np.median(values)}, max={values.max()}")
    log(f"Sampled X integer fraction: {np.mean(np.isclose(values, np.round(values))):.6f}")

log(f"uns log1p metadata: {adata.uns.get('log1p', 'NOT PRESENT')}")

# Save cell-level discrepancy table
report = pd.DataFrame({
    "cell_barcode": barcodes,
    "raw_total_all_genes": raw_all_sum,
    "raw_total_shared_genes": raw_shared_sum,
    "h5ad_total_counts": h5ad_total,
    "raw_detected_all_genes": raw_all_detected,
    "raw_detected_shared_genes": raw_shared_detected,
    "h5ad_n_genes_by_counts": h5ad_detected,
})

report["total_diff_all"] = report["raw_total_all_genes"] - report["h5ad_total_counts"]
report["total_diff_shared"] = report["raw_total_shared_genes"] - report["h5ad_total_counts"]
report["detected_diff_all"] = report["raw_detected_all_genes"] - report["h5ad_n_genes_by_counts"]
report["detected_diff_shared"] = report["raw_detected_shared_genes"] - report["h5ad_n_genes_by_counts"]

csv_out = Path("results/tables/h5ad_count_differences_by_cell.csv")
csv_out.parent.mkdir(parents=True, exist_ok=True)
report.to_csv(csv_out, index=False)

log(f"\nCell-level table saved: {csv_out.resolve()}")

adata.file.close()
OUT.write_text("\n".join(lines), encoding="utf-8")
log(f"Summary saved: {OUT.resolve()}")

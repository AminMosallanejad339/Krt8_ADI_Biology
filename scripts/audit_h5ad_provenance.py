from pathlib import Path
import json
import numpy as np
import pandas as pd
import scanpy as sc
from scipy import sparse

FILES = [
    Path("/mnt/e/Projection/scRNAseq-egfp-krt8-adi/data/processed/adata_tulane_normalized.h5ad"),
    Path("/mnt/e/Projection/scRNAseq-egfp-krt8-adi/data/processed/adata_tulane_normalized_labeled.h5ad"),
    Path("/mnt/e/Projection/scRNAseq-egfp-krt8-adi/outputs/umap_leiden_res017/20261206_044726/adata_with_leiden_res017_20261206_044726.h5ad"),
]

OUT = Path("results/reports/h5ad_provenance_audit.txt")
OUT.parent.mkdir(parents=True, exist_ok=True)

def describe_vector(series):
    numeric = pd.to_numeric(series, errors="coerce")
    return {
        "dtype": str(series.dtype),
        "non_null": int(series.notna().sum()),
        "min": float(numeric.min()) if numeric.notna().any() else None,
        "median": float(numeric.median()) if numeric.notna().any() else None,
        "max": float(numeric.max()) if numeric.notna().any() else None,
    }

lines = []

for path in FILES:
    lines.append(f"\n{'=' * 80}\nFILE: {path}\n")

    if not path.exists():
        lines.append("STATUS: NOT FOUND\n")
        continue

    try:
        adata = sc.read_h5ad(path, backed="r")

        lines.append(f"Shape: {adata.shape}")
        lines.append(f"X type: {type(adata.X).__name__}")
        lines.append(f"X dtype: {getattr(adata.X, 'dtype', 'unknown')}")
        lines.append(f"Layers: {list(adata.layers.keys())}")
        lines.append(f"Raw available: {adata.raw is not None}")
        lines.append(f"obs columns: {list(adata.obs.columns)}")
        lines.append(f"var columns: {list(adata.var.columns)}")
        lines.append(f"uns keys: {list(adata.uns.keys())}")

        for col in ["n_counts", "n_genes", "percent_mito",
                    "total_counts", "n_genes_by_counts"]:
            if col in adata.obs:
                lines.append(
                    f"obs[{col}]: {describe_vector(adata.obs[col])}"
                )

        lines.append(
            f"First 10 obs_names: {list(adata.obs_names[:10])}"
        )
        lines.append(
            f"First 20 var_names: {list(adata.var_names[:20])}"
        )

        # Inspect X without loading the complete matrix into memory.
        X = adata.X
        if sparse.issparse(X):
            values = X.data
        else:
            values = np.asarray(X).ravel()

        if values.size:
            sample = values[:min(1_000_000, values.size)]
            lines.append(
                "X sampled values: "
                f"min={float(np.min(sample))}, "
                f"median={float(np.median(sample))}, "
                f"max={float(np.max(sample))}, "
                f"integer_fraction={float(np.mean(np.isclose(sample, np.round(sample)))):.4f}"
            )

        # Inspect metadata annotations only; no modifications.
        for key in ["log1p", "hvg", "rank_genes_groups"]:
            if key in adata.uns:
                lines.append(f"uns[{key}] exists")

        adata.file.close()
        lines.append("STATUS: READ SUCCESSFULLY")

    except Exception as exc:
        lines.append(f"ERROR: {type(exc).__name__}: {exc}")

OUT.write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))
print(f"\nREPORT SAVED: {OUT.resolve()}")

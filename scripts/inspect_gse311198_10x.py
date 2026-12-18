from pathlib import Path
import hashlib

import h5py
import scanpy as sc
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

H5 = (
    ROOT / "data/raw/GSE311198/extracted/"
    "GSM9320915_filtered_feature_bc_matrix.h5"
)

REPORT = ROOT / "results/reports/GSE311198_10x_structure_audit.txt"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    if not H5.exists():
        raise FileNotFoundError(f"10x H5 not found: {H5}")

    lines = [
        "GSE311198 10X STRUCTURE AUDIT",
        "=" * 65,
        f"File: {H5}",
        f"Size: {H5.stat().st_size:,} bytes",
        f"SHA256: {sha256(H5)}",
        "",
        "HDF5 STRUCTURE:",
    ]

    # Inspect the original 10x HDF5 layout.
    with h5py.File(H5, "r") as f:
        def visitor(name, obj):
            if isinstance(obj, h5py.Dataset):
                lines.append(
                    f"DATASET {name}: shape={obj.shape}, dtype={obj.dtype}"
                )
            else:
                lines.append(f"GROUP {name}")

        f.visititems(visitor)

        if "matrix" in f:
            matrix = f["matrix"]
            lines.extend([
                "",
                "MATRIX ATTRIBUTES:",
                str(dict(matrix.attrs)),
            ])

            if "features" in matrix:
                features = matrix["features"]
                lines.append("\nFEATURE ATTRIBUTES:")
                lines.append(str(dict(features.attrs)))

                for key in features.keys():
                    obj = features[key]
                    if isinstance(obj, h5py.Dataset):
                        values = obj[:]
                        preview = values[:10]
                        lines.append(
                            f"{key}: n={len(values)}, "
                            f"first_values={preview}"
                        )

    lines.extend(["", "SCANPY 10X READER:"])

    # Read as a 10x feature-barcode matrix.
    adata = sc.read_10x_h5(H5, gex_only=False)

    lines.extend([
        f"AnnData shape: {adata.shape}",
        f"X type: {type(adata.X).__name__}",
        f"X dtype: {adata.X.dtype}",
        f"Nonzero entries: {adata.X.nnz if hasattr(adata.X, 'nnz') else 'unknown'}",
        f"Obs columns: {list(adata.obs.columns)}",
        f"Var columns: {list(adata.var.columns)}",
        "",
        "FEATURE TYPE COUNTS:",
    ])

    if "feature_types" in adata.var.columns:
        counts = adata.var["feature_types"].value_counts(dropna=False)
        lines.extend(f"{k}: {v}" for k, v in counts.items())
    else:
        lines.append("No feature_types column.")

    lines.extend(["", "GENE/FEATURE AVAILABILITY:"])

    candidate_genes = [
        "Sprr1a", "Krt8", "Krt18", "Krt19", "Cldn4",
        "Ager", "Pdpn", "Hopx", "Aqp5", "Cav1",
        "Isg15", "Ifit1", "Ifit3", "Mx2", "Stat1", "Irf7",
        "Ctgf", "Itgb6", "Areg", "Hbegf", "Edn1", "Lgals3",
        "Mmp7", "Serpine1", "Timp1", "Fn1", "Cthrc1",
        "Il11", "Il11ra1", "EGFP", "Egfp", "GFP",
    ]

    names = set(map(str, adata.var_names))
    if "gene_symbols" in adata.var.columns:
        names.update(map(str, adata.var["gene_symbols"]))

    for gene in candidate_genes:
        lines.append(f"{gene}: {'FOUND' if gene in names else 'not found'}")

    lines.extend([
        "",
        "FIRST 30 BARCODE NAMES:",
        *map(str, adata.obs_names[:30]),
        "",
        "FIRST 30 FEATURE NAMES:",
        *map(str, adata.var_names[:30]),
    ])

    if "gene_symbols" in adata.var.columns:
        lines.extend([
            "",
            "FIRST 30 GENE SYMBOLS:",
            *map(str, adata.var["gene_symbols"][:30]),
        ])

    lines.extend([
        "",
        "OBSERVATION METADATA:",
        "The 10x filtered matrix normally stores barcodes, not animal-level metadata.",
        "Absence of sample annotations here does not prove they do not exist elsewhere.",
        "",
        "LIMITATIONS:",
        "- No normalization or filtering performed.",
        "- No biological replicate inference performed.",
        "- No EGFP-positive/negative grouping assumed.",
        "- No integration with GSE141259 performed.",
    ])

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8")

    print("\n".join(lines))
    print(f"\nREPORT: {REPORT}")
    print("D20-B2 COMPLETED.")

if __name__ == "__main__":
    main()

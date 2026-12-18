from pathlib import Path
import numpy as np
import pandas as pd
import scanpy as sc
from scipy import sparse
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]

H5 = (
    ROOT / "data/raw/GSE311198/extracted/"
    "GSM9320915_filtered_feature_bc_matrix.h5"
)

OUT = ROOT / "results/tables/GSE311198_egfp_audit"
REPORT = ROOT / "results/reports/GSE311198_egfp_signal_audit.txt"

CANDIDATES = [
    "EGFP", "Sprr1a", "Krt8", "Krt18", "Krt19", "Cldn4",
    "Ager", "Pdpn", "Hopx", "Aqp5", "Cav1",
    "Isg15", "Ifit1", "Ifit3", "Stat1", "Irf7",
    "Itgb6", "Areg", "Hbegf", "Edn1", "Lgals3",
    "Mmp7", "Serpine1", "Timp1", "Fn1", "Cthrc1", "Il11"
]

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)

    adata = sc.read_10x_h5(H5, gex_only=True)

    if not sparse.issparse(adata.X):
        raise TypeError("Expected sparse count matrix.")

    X = adata.X.tocsr()
    genes = pd.Index(adata.var_names.astype(str))

    # Confirm exact feature mapping.
    feature_rows = []
    for gene in CANDIDATES:
        matches = np.flatnonzero(
            genes.str.lower().to_numpy() == gene.lower()
        )
        for idx in matches:
            feature_rows.append({
                "query": gene,
                "feature_name": genes[idx],
                "gene_id": adata.var.iloc[idx].get("gene_ids", ""),
                "feature_type": adata.var.iloc[idx].get("feature_types", ""),
                "matrix_index": int(idx)
            })

    feature_table = pd.DataFrame(feature_rows)
    feature_table.to_csv(OUT / "candidate_feature_mapping.csv", index=False)

    # Per-cell raw count metrics.
    total = np.asarray(X.sum(axis=1)).ravel()
    detected = np.asarray((X > 0).sum(axis=1)).ravel()

    cell_data = pd.DataFrame({
        "barcode": adata.obs_names.astype(str),
        "total_counts": total,
        "n_detected_genes": detected
    })

    # Add candidate gene counts and detection flags.
    for gene in CANDIDATES:
        matches = np.flatnonzero(
            genes.str.lower().to_numpy() == gene.lower()
        )
        if len(matches) == 1:
            values = np.asarray(X[:, matches[0]].toarray()).ravel()
            cell_data[gene + "_counts"] = values
            cell_data[gene + "_detected"] = values > 0

    # EGFP group definitions are operational and descriptive only.
    if "EGFP_counts" not in cell_data.columns:
        raise RuntimeError(
            "EGFP feature was not found as an exact feature name. "
            "Inspect candidate_feature_mapping.csv."
        )

    cell_data["EGFP_positive"] = cell_data["EGFP_counts"] > 0
    cell_data["Sprr1a_positive"] = cell_data["Sprr1a_counts"] > 0
    cell_data["Krt8_positive"] = cell_data["Krt8_counts"] > 0

    cell_data.to_csv(OUT / "cell_level_reporter_counts.csv", index=False)

    # Summaries.
    n = len(cell_data)
    egfp_n = int(cell_data["EGFP_positive"].sum())
    sprr_n = int(cell_data["Sprr1a_positive"].sum())
    krt8_n = int(cell_data["Krt8_positive"].sum())

    overlap = pd.crosstab(
        cell_data["EGFP_positive"],
        cell_data["Sprr1a_positive"],
        rownames=["EGFP_positive"],
        colnames=["Sprr1a_positive"],
        dropna=False
    )
    overlap.to_csv(OUT / "egfp_sprr1a_overlap.csv")

    group_rows = []
    for group_name, mask in {
        "All_cells": np.ones(n, dtype=bool),
        "EGFP_positive": cell_data["EGFP_positive"].to_numpy(),
        "EGFP_negative": ~cell_data["EGFP_positive"].to_numpy(),
        "Sprr1a_positive": cell_data["Sprr1a_positive"].to_numpy(),
        "EGFP_and_Sprr1a_positive": (
            cell_data["EGFP_positive"] &
            cell_data["Sprr1a_positive"]
        ).to_numpy()
    }.items():
        sub = cell_data.loc[mask]
        row = {
            "group": group_name,
            "n_cells": len(sub),
            "median_total_counts": sub["total_counts"].median(),
            "median_detected_genes": sub["n_detected_genes"].median(),
            "EGFP_detection_rate": sub["EGFP_positive"].mean(),
            "Sprr1a_detection_rate": sub["Sprr1a_positive"].mean(),
            "Krt8_detection_rate": sub["Krt8_positive"].mean()
        }

        for gene in CANDIDATES:
            col = gene + "_detected"
            if col in sub.columns:
                row[gene + "_detection_rate"] = sub[col].mean()

        group_rows.append(row)

    group_summary = pd.DataFrame(group_rows)
    group_summary.to_csv(OUT / "reporter_group_summary.csv", index=False)

    # Correlation is descriptive only; zero inflation is expected.
    correlations = []
    for gene in CANDIDATES:
        col = gene + "_counts"
        if gene == "EGFP" or col not in cell_data.columns:
            continue

        rho, p = spearmanr(
            cell_data["EGFP_counts"],
            cell_data[col]
        )
        correlations.append({
            "gene": gene,
            "spearman_rho": rho,
            "p_value_descriptive_only": p
        })

    pd.DataFrame(correlations).to_csv(
        OUT / "egfp_gene_correlations_descriptive.csv", index=False
    )

    lines = [
        "GSE311198 EGFP SIGNAL AUDIT",
        "=" * 65,
        f"Cells: {n:,}",
        f"Genes/features: {adata.n_vars:,}",
        f"Matrix type: {type(X).__name__}",
        f"Matrix dtype: {X.dtype}",
        f"Nonzero entries: {X.nnz:,}",
        "",
        "RAW MATRIX CHECKS:",
        f"All counts nonnegative: {bool(X.data.min() >= 0)}",
        f"All stored values integer-valued: {bool(np.allclose(X.data, np.round(X.data)))}",
        "",
        "REPORTER AND IDENTITY DETECTION:",
        f"EGFP-positive cells: {egfp_n:,} ({egfp_n/n:.2%})",
        f"Sprr1a-positive cells: {sprr_n:,} ({sprr_n/n:.2%})",
        f"Krt8-positive cells: {krt8_n:,} ({krt8_n/n:.2%})",
        "",
        "EGFP x SPRR1A OVERLAP:",
        overlap.to_string(),
        "",
        "GROUP SUMMARY:",
        group_summary.to_string(index=False),
        "",
        "FEATURE MAPPING:",
        feature_table.to_string(index=False),
        "",
        "INTERPRETATION LIMITATIONS:",
        "- EGFP detection is not automatically equivalent to validated cell sorting.",
        "- EGFP-negative cells are not necessarily non-ADI cells.",
        "- Sprr1a expression is not an independent validation of ADI identity.",
        "- Co-detection does not establish lineage or cell fate.",
        "- No biological replicate-level inference is possible from this matrix alone.",
        "- Correlations and p-values are descriptive, not confirmatory.",
        "- No normalization, filtering, scoring, or integration performed.",
    ]

    REPORT.write_text("\n".join(lines), encoding="utf-8")

    print("\n".join(lines))
    print(f"\nTables: {OUT}")
    print(f"Report: {REPORT}")
    print("D20-B3 COMPLETED.")

if __name__ == "__main__":
    main()

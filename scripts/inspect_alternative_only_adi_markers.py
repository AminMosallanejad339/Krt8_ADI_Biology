
from pathlib import Path
import numpy as np
import pandas as pd
import scanpy as sc
from scipy import sparse

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/processed/GSE141259_primary_raw.h5ad"

OUT = ROOT / "results/tables/adi_marker_sensitivity"
REPORT = ROOT / "results/reports/adi_marker_sensitivity_report.txt"

OUT.mkdir(parents=True, exist_ok=True)
REPORT.parent.mkdir(parents=True, exist_ok=True)

print("=== ALTERNATIVE-ONLY ADI MARKER INSPECTION ===")

adata = sc.read_h5ad(INPUT)

if "counts" not in adata.layers:
    raise ValueError("Raw counts layer is missing.")

if not adata.obs_names.is_unique or not adata.var_names.is_unique:
    raise ValueError("Duplicated cell barcodes or gene names detected.")

required = [
    "cell_type", "meta_celltype", "sample_id", "time_point"
]
missing = [x for x in required if x not in adata.obs.columns]
if missing:
    raise ValueError(f"Missing metadata: {missing}")

primary = adata.obs["cell_type"].astype(str).eq("Krt8+ ADI")
alternative = adata.obs["meta_celltype"].astype(str).eq("Krt8 ADI")

shared = primary & alternative
alternative_only = alternative & ~primary
non_adi = ~primary & ~alternative

if int(primary.sum()) != 2388:
    raise ValueError("Unexpected primary ADI count.")
if int(alternative.sum()) != 2417:
    raise ValueError("Unexpected alternative ADI count.")
if int(alternative_only.sum()) != 29:
    raise ValueError("Unexpected alternative-only cell count.")

obs = adata.obs.copy()
obs["comparison_group"] = "non_ADI_by_both"
obs.loc[shared, "comparison_group"] = "ADI_shared"
obs.loc[alternative_only, "comparison_group"] = "alternative_only"

# Candidate marker panels.
panels = {
    "ADI_associated": [
        "Krt8", "Krt18", "Krt19", "Cldn4", "Sprr1a"
    ],
    "AT2": [
        "Sftpc", "Sftpb", "Abca3", "Napsa"
    ],
    "Club": [
        "Scgb1a1", "Scgb3a1", "Cyp2f2"
    ],
    "MHC_II": [
        "H2-Ab1", "H2-Aa", "Cd74"
    ],
}

available = set(adata.var_names.astype(str))
panel_rows = []
for panel, genes in panels.items():
    for gene in genes:
        panel_rows.append({
            "panel": panel,
            "gene": gene,
            "available": gene in available
        })

panel_status = pd.DataFrame(panel_rows)
panel_status.to_csv(OUT / "marker_gene_availability.csv", index=False)

present_genes = [
    gene for genes in panels.values()
    for gene in genes if gene in available
]

if not present_genes:
    raise ValueError(
        "None of the requested marker genes were found. "
        "Check gene naming in adata.var_names."
    )

# Raw counts only; no normalization or transformation.
gene_positions = {
    str(gene): i for i, gene in enumerate(adata.var_names)
}
cell_positions = {
    str(barcode): i for i, barcode in enumerate(adata.obs_names)
}

barcodes = obs.index.astype(str).tolist()
rows = np.array([cell_positions[x] for x in barcodes], dtype=int)
cols = np.array([gene_positions[x] for x in present_genes], dtype=int)

X = adata.layers["counts"][rows, :][:, cols]
if sparse.issparse(X):
    X = X.toarray()
X = np.asarray(X)

if not np.isfinite(X).all() or (X < 0).any():
    raise ValueError("Invalid raw count values detected.")

# Per-cell marker counts for the three comparison groups.
cell_marker = pd.DataFrame(
    X,
    index=obs.index,
    columns=present_genes
)
cell_marker.index.name = "obs_index"

cell_info = obs[
    ["cell_type", "meta_celltype", "sample_id", "time_point",
     "comparison_group"]
].copy()
cell_info.index.name = "obs_index"

cell_output = cell_info.join(cell_marker)
cell_output = cell_output.loc[alternative_only]

cell_output.to_csv(
    OUT / "alternative_only_per_cell_marker_counts.csv"
)

# Group-level descriptive expression summaries.
summary_rows = []

for group in ["ADI_shared", "alternative_only", "non_ADI_by_both"]:
    group_mask = obs["comparison_group"].eq(group).to_numpy()
    group_X = X[group_mask, :]
    n_cells = group_X.shape[0]

    for j, gene in enumerate(present_genes):
        values = group_X[:, j]
        detected = values > 0

        summary_rows.append({
            "comparison_group": group,
            "n_cells": n_cells,
            "gene": gene,
            "cells_detected": int(detected.sum()),
            "percent_detected": (
                detected.mean() * 100 if n_cells else np.nan
            ),
            "mean_raw_counts_per_cell": (
                values.mean() if n_cells else np.nan
            ),
            "median_raw_counts_per_cell": (
                np.median(values) if n_cells else np.nan
            ),
            "mean_counts_among_detected": (
                values[detected].mean() if detected.any() else 0
            ),
        })

summary = pd.DataFrame(summary_rows)
summary.to_csv(
    OUT / "marker_expression_by_annotation_group.csv",
    index=False
)

# Alternative-only cells by original annotation and sample.
alt_obs = obs.loc[alternative_only].copy()
alt_obs.index.name = "cell_barcode"

alt_obs.reset_index().to_csv(
    OUT / "alternative_only_annotation_and_sample.csv",
    index=False
)

label_summary = (
    alt_obs["cell_type"].astype(str)
    .value_counts()
    .rename_axis("original_cell_type")
    .reset_index(name="n_cells")
)
label_summary.to_csv(
    OUT / "alternative_only_original_labels.csv",
    index=False
)

sample_summary = (
    alt_obs.groupby(
        ["sample_id", "time_point", "cell_type"],
        observed=True
    )
    .size()
    .reset_index(name="n_cells")
)
sample_summary.to_csv(
    OUT / "alternative_only_by_sample.csv",
    index=False
)

# Report.
lines = [
    "ALTERNATIVE-ONLY ADI MARKER INSPECTION",
    "=" * 48,
    "",
    f"Primary ADI cells: {int(primary.sum())}",
    f"Alternative ADI cells: {int(alternative.sum())}",
    f"Shared cells: {int(shared.sum())}",
    f"Alternative-only cells: {int(alternative_only.sum())}",
    "",
    "MARKER AVAILABILITY",
    "-" * 48,
    panel_status.to_string(index=False),
    "",
    "ALTERNATIVE-ONLY ORIGINAL ANNOTATIONS",
    "-" * 48,
    label_summary.to_string(index=False),
    "",
    "ALTERNATIVE-ONLY CELLS BY SAMPLE",
    "-" * 48,
    sample_summary.to_string(index=False),
    "",
    "MARKER EXPRESSION SUMMARY",
    "-" * 48,
    summary.to_string(index=False),
    "",
    "LIMITATIONS",
    "-" * 48,
    "Expression values are raw counts; no normalization was performed.",
    "This is a descriptive marker inspection, not a differential-expression test.",
    "The 29 alternative-only cells are a small group.",
    "Marker expression alone does not establish cell identity or fate.",
    "ADI-associated genes are not independent proof of ADI identity.",
    "No cells were filtered and the source AnnData was not modified.",
]

REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

print("\nAlternative-only cells:", int(alternative_only.sum()))
print("\nOriginal labels:")
print(label_summary.to_string(index=False))
print("\nMarker availability:")
print(panel_status.to_string(index=False))
print("\nCompleted.")
print("Tables:", OUT)
print("Report:", REPORT)

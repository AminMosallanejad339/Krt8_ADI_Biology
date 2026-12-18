
from pathlib import Path
import numpy as np
import pandas as pd
import scanpy as sc

ROOT = Path(__file__).resolve().parents[1]

H5AD = ROOT / "data/processed/GSE141259_primary_raw.h5ad"
FLAG_FILE = (
    ROOT / "results/tables/adi_qc_sensitivity/"
    "adi_qc_cell_level_flags.csv"
)

OUT = ROOT / "results/tables/adi_qc_annotation_sensitivity"
REPORT = ROOT / "results/reports/adi_qc_annotation_sensitivity_report.txt"

OUT.mkdir(parents=True, exist_ok=True)
REPORT.parent.mkdir(parents=True, exist_ok=True)

print("=== ADI FLAG AND ANNOTATION INSPECTION ===")

if not H5AD.exists():
    raise FileNotFoundError(H5AD)
if not FLAG_FILE.exists():
    raise FileNotFoundError(FLAG_FILE)

# --------------------------------------------------
# 1. Load and validate source data
# --------------------------------------------------

adata = sc.read_h5ad(H5AD)

required = [
    "sample_id",
    "time_point",
    "cell_type",
    "meta_celltype",
    "raw_total_counts",
    "raw_n_genes_by_counts",
    "raw_pct_counts_mt",
]

missing = [x for x in required if x not in adata.obs.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}")

obs = adata.obs[required].copy()
obs.index.name = "cell_barcode"
obs = obs.reset_index()

if obs["cell_barcode"].duplicated().any():
    raise ValueError("Duplicated barcodes in AnnData.")

flags = pd.read_csv(FLAG_FILE)

if flags["cell_barcode"].duplicated().any():
    raise ValueError("Duplicated barcodes in flag table.")

# --------------------------------------------------
# 2. Verify flag table against current AnnData
# --------------------------------------------------

merged = flags.merge(
    obs,
    on="cell_barcode",
    how="left",
    suffixes=("_flag", "_source"),
    validate="one_to_one",
    indicator=True,
)

if not (merged["_merge"] == "both").all():
    raise ValueError("Some flagged-table barcodes are absent from AnnData.")

for col in [
    "raw_total_counts",
    "raw_n_genes_by_counts",
    "raw_pct_counts_mt",
]:
    flag_col = f"{col}_flag"
    source_col = f"{col}_source"

    if flag_col in merged.columns:
        if not np.allclose(
            merged[flag_col],
            merged[source_col],
            equal_nan=True,
        ):
            raise ValueError(f"QC metric mismatch: {col}")

# Use source metadata as authoritative
merged["sample_id"] = merged["sample_id_source"]
merged["time_point"] = merged["time_point_source"]
merged["cell_type"] = merged["cell_type_source"]
merged["meta_celltype"] = merged["meta_celltype"]

# --------------------------------------------------
# 3. Inspect individual flag reasons
# --------------------------------------------------

individual_flags = [
    "flag_low_counts_300",
    "flag_low_counts_500",
    "flag_low_genes_250",
    "flag_low_genes_300",
    "flag_high_mito_5",
    "flag_high_mito_10",
]

for col in individual_flags:
    if col not in merged.columns:
        raise ValueError(f"Missing flag column: {col}")

reason_rows = []

for _, row in merged.iterrows():
    active = [
        col.replace("flag_", "")
        for col in individual_flags
        if bool(row[col])
    ]

    if active:
        reason_rows.append({
            "cell_barcode": row["cell_barcode"],
            "sample_id": row["sample_id"],
            "time_point": row["time_point"],
            "raw_total_counts": row["raw_total_counts_source"],
            "raw_n_genes_by_counts": row["raw_n_genes_by_counts_source"],
            "raw_pct_counts_mt": row["raw_pct_counts_mt_source"],
            "n_individual_flags": len(active),
            "flag_reasons": ";".join(active),
        })

reasons = pd.DataFrame(reason_rows)

reasons.to_csv(
    OUT / "flagged_cell_reasons.csv",
    index=False,
)

# --------------------------------------------------
# 4. Flag overlap and reason frequencies
# --------------------------------------------------

reason_counts = []

for col in individual_flags:
    reason_counts.append({
        "criterion": col.replace("flag_", ""),
        "flagged_cells": int(merged[col].sum()),
    })

pd.DataFrame(reason_counts).to_csv(
    OUT / "individual_flag_counts.csv",
    index=False,
)

if len(reasons):
    overlap = (
        reasons["n_individual_flags"]
        .value_counts()
        .sort_index()
        .rename_axis("number_of_reasons")
        .reset_index(name="number_of_cells")
    )
else:
    overlap = pd.DataFrame(
        columns=["number_of_reasons", "number_of_cells"]
    )

overlap.to_csv(
    OUT / "flag_overlap_summary.csv",
    index=False,
)

# --------------------------------------------------
# 5. Annotation comparison
# --------------------------------------------------

primary_mask = (
    obs["cell_type"].astype(str) == "Krt8+ ADI"
)

alternative_mask = (
    obs["meta_celltype"].astype(str) == "Krt8 ADI"
)

primary_barcodes = set(obs.loc[primary_mask, "cell_barcode"])
alternative_barcodes = set(obs.loc[alternative_mask, "cell_barcode"])

intersection = primary_barcodes & alternative_barcodes
primary_only = primary_barcodes - alternative_barcodes
alternative_only = alternative_barcodes - primary_barcodes

if len(primary_barcodes) != 2388:
    raise ValueError(f"Unexpected primary ADI count: {len(primary_barcodes)}")

if len(alternative_barcodes) != 2417:
    raise ValueError(
        f"Unexpected alternative ADI count: {len(alternative_barcodes)}"
    )

if primary_only:
    raise ValueError(
        "Unexpected primary-only cells; prior annotation audit expected zero."
    )

annotation_summary = pd.DataFrame([
    {"group": "primary_ADI", "cells": len(primary_barcodes)},
    {"group": "alternative_ADI", "cells": len(alternative_barcodes)},
    {"group": "intersection", "cells": len(intersection)},
    {"group": "primary_only", "cells": len(primary_only)},
    {"group": "alternative_only", "cells": len(alternative_only)},
])

annotation_summary.to_csv(
    OUT / "annotation_set_comparison.csv",
    index=False,
)

# --------------------------------------------------
# 6. Inspect alternative-only cells
# --------------------------------------------------

alt_only = obs[
    obs["cell_barcode"].isin(alternative_only)
].copy()

alt_only.to_csv(
    OUT / "alternative_only_cells.csv",
    index=False,
)

alt_label_counts = (
    alt_only["cell_type"]
    .astype(str)
    .value_counts()
    .rename_axis("cell_type")
    .reset_index(name="number_of_cells")
)

alt_label_counts.to_csv(
    OUT / "alternative_only_cell_type_counts.csv",
    index=False,
)

# --------------------------------------------------
# 7. Compare QC distributions by annotation group
# --------------------------------------------------

obs["annotation_group"] = "non_ADI_by_both"
obs.loc[obs["cell_barcode"].isin(intersection), "annotation_group"] = (
    "ADI_by_both"
)
obs.loc[obs["cell_barcode"].isin(alternative_only), "annotation_group"] = (
    "alternative_only"
)

qc_metrics = [
    "raw_total_counts",
    "raw_n_genes_by_counts",
    "raw_pct_counts_mt",
]

qc_summary = (
    obs.groupby("annotation_group", observed=True)[qc_metrics]
    .agg(["count", "median", "mean", "std", "min", "max"])
)

qc_summary.to_csv(
    OUT / "qc_by_annotation_group.csv"
)

# --------------------------------------------------
# 8. Check whether alternative-only cells are flagged
# --------------------------------------------------

flag_lookup = flags.set_index("cell_barcode")

alt_only_flags = alt_only[
    ["cell_barcode", "sample_id", "time_point", "cell_type",
     "raw_total_counts", "raw_n_genes_by_counts", "raw_pct_counts_mt"]
].copy()

alt_only_flags["flagged_in_primary_qc_table"] = (
    alt_only_flags["cell_barcode"].isin(flag_lookup.index)
)

alt_only_flags.to_csv(
    OUT / "alternative_only_qc_context.csv",
    index=False,
)

# --------------------------------------------------
# 9. Report
# --------------------------------------------------

lines = [
    "ADI QC FLAG AND ANNOTATION SENSITIVITY REPORT",
    "=" * 52,
    "",
    "FLAG REASON COUNTS",
    "-" * 52,
    pd.DataFrame(reason_counts).to_string(index=False),
    "",
    "FLAG OVERLAP",
    "-" * 52,
    overlap.to_string(index=False),
    "",
    "FLAGGED CELLS AND THEIR REASONS",
    "-" * 52,
    reasons.to_string(index=False) if len(reasons) else "No flagged cells.",
    "",
    "ANNOTATION SET COMPARISON",
    "-" * 52,
    annotation_summary.to_string(index=False),
    "",
    "ALTERNATIVE-ONLY CELL TYPE LABELS",
    "-" * 52,
    alt_label_counts.to_string(index=False),
    "",
    "QC DISTRIBUTIONS BY ANNOTATION GROUP",
    "-" * 52,
    qc_summary.to_string(),
    "",
    "ALTERNATIVE-ONLY CELLS FLAGGED IN PRIMARY QC TABLE",
    "-" * 52,
    str(int(alt_only_flags["flagged_in_primary_qc_table"].sum()))
    + f" / {len(alt_only_flags)}",
    "",
    "INTERPRETATION",
    "-" * 52,
    "The primary ADI annotation is cell_type == 'Krt8+ ADI'.",
    "The alternative annotation is meta_celltype == 'Krt8 ADI'.",
    "Alternative-only cells are not automatically accepted as primary ADI.",
    "QC flags are diagnostic and do not establish biological invalidity.",
    "No filtering or modification of the source AnnData was performed.",
]

REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

print("\nANNOTATION COMPARISON")
print(annotation_summary.to_string(index=False))

print("\nALTERNATIVE-ONLY CELL LABELS")
print(alt_label_counts.to_string(index=False))

print("\nFLAG OVERLAP")
print(overlap.to_string(index=False))

print("\nCOMPLETED")
print("Tables:", OUT)
print("Report:", REPORT)
print("Source AnnData unchanged.")

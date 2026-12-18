
from pathlib import Path
import numpy as np
import pandas as pd
import scanpy as sc

ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "data/processed/GSE141259_primary_raw.h5ad"
OUT_TABLES = ROOT / "results/tables/adi_qc_sensitivity"
OUT_REPORT = ROOT / "results/reports/adi_qc_sensitivity_report.txt"

OUT_TABLES.mkdir(parents=True, exist_ok=True)
OUT_REPORT.parent.mkdir(parents=True, exist_ok=True)

print("=== ADI-FOCUSED QC SENSITIVITY ANALYSIS ===")
print("Input:", INPUT)

if not INPUT.exists():
    raise FileNotFoundError(INPUT)

# --------------------------------------------------
# 1. Load source data (read-only)
# --------------------------------------------------

adata = sc.read_h5ad(INPUT)

required_obs = [
    "sample_id",
    "time_point",
    "cell_type",
    "raw_total_counts",
    "raw_n_genes_by_counts",
    "raw_pct_counts_mt",
]

missing = [x for x in required_obs if x not in adata.obs.columns]
if missing:
    raise ValueError(f"Missing required obs columns: {missing}")

if not adata.obs_names.is_unique:
    raise ValueError("Duplicated cell barcodes detected.")

# Primary ADI annotation only
mask = adata.obs["cell_type"].astype(str) == "Krt8+ ADI"
adi = adata.obs.loc[mask, required_obs].copy()

if len(adi) != 2388:
    raise ValueError(
        f"Expected 2388 primary ADI cells, found {len(adi)}"
    )

adi.index.name = "cell_barcode"
adi = adi.reset_index()

# Ensure numeric metrics
metrics = [
    "raw_total_counts",
    "raw_n_genes_by_counts",
    "raw_pct_counts_mt",
]

for col in metrics:
    adi[col] = pd.to_numeric(adi[col], errors="raise")

if not np.isfinite(adi[metrics].to_numpy()).all():
    raise ValueError("Non-finite QC metric detected.")

# --------------------------------------------------
# 2. Define exploratory scenarios
# --------------------------------------------------

flags = pd.DataFrame(index=adi.index)

flags["low_counts_300"] = adi["raw_total_counts"] < 300
flags["low_counts_500"] = adi["raw_total_counts"] < 500

flags["low_genes_250"] = adi["raw_n_genes_by_counts"] < 250
flags["low_genes_300"] = adi["raw_n_genes_by_counts"] < 300

flags["high_mito_5"] = adi["raw_pct_counts_mt"] > 5
flags["high_mito_10"] = adi["raw_pct_counts_mt"] > 10

flags["combined_conservative"] = (
    flags["low_counts_300"]
    | flags["low_genes_250"]
    | flags["high_mito_5"]
)

flags["combined_moderate"] = (
    flags["low_counts_500"]
    | flags["low_genes_300"]
    | flags["high_mito_5"]
)

scenario_names = list(flags.columns)

# --------------------------------------------------
# 3. Cell-level output
# --------------------------------------------------

cell_output = pd.concat(
    [
        adi,
        flags.add_prefix("flag_")
    ],
    axis=1
)

cell_output["flagged_by_any_scenario"] = flags.any(axis=1)

cell_output.to_csv(
    OUT_TABLES / "adi_qc_cell_level_flags.csv",
    index=False
)

cell_output.loc[
    cell_output["flagged_by_any_scenario"]
].to_csv(
    OUT_TABLES / "adi_qc_flagged_cells_only.csv",
    index=False
)

# --------------------------------------------------
# 4. Overall scenario summary
# --------------------------------------------------

overall_rows = []

for scenario in scenario_names:
    excluded = int(flags[scenario].sum())
    retained = len(adi) - excluded

    overall_rows.append({
        "scenario": scenario,
        "total_ADI_cells": len(adi),
        "flagged_cells": excluded,
        "retained_cells": retained,
        "flagged_percent": excluded / len(adi) * 100,
        "retained_percent": retained / len(adi) * 100,
    })

overall = pd.DataFrame(overall_rows)

overall.to_csv(
    OUT_TABLES / "adi_qc_scenario_overall.csv",
    index=False
)

# --------------------------------------------------
# 5. Sample-level scenario summary
# --------------------------------------------------

sample_rows = []

for sample_id, idx in adi.groupby("sample_id", observed=True).groups.items():
    positions = list(idx)
    sample_data = adi.loc[positions]
    sample_flags = flags.loc[positions]

    for scenario in scenario_names:
        total = len(sample_data)
        excluded = int(sample_flags[scenario].sum())

        sample_rows.append({
            "sample_id": sample_id,
            "time_point": sample_data["time_point"].iloc[0],
            "scenario": scenario,
            "total_ADI_cells": total,
            "flagged_cells": excluded,
            "retained_cells": total - excluded,
            "flagged_percent": (
                excluded / total * 100 if total else np.nan
            ),
        })

sample_summary = pd.DataFrame(sample_rows)

sample_summary.to_csv(
    OUT_TABLES / "adi_qc_scenario_by_sample.csv",
    index=False
)

# --------------------------------------------------
# 6. Time-point summary
# --------------------------------------------------

time_rows = []

for time_point, idx in adi.groupby("time_point", observed=True).groups.items():
    positions = list(idx)
    time_data = adi.loc[positions]
    time_flags = flags.loc[positions]

    for scenario in scenario_names:
        total = len(time_data)
        excluded = int(time_flags[scenario].sum())

        time_rows.append({
            "time_point": time_point,
            "scenario": scenario,
            "total_ADI_cells": total,
            "flagged_cells": excluded,
            "retained_cells": total - excluded,
            "flagged_percent": (
                excluded / total * 100 if total else np.nan
            ),
        })

time_summary = pd.DataFrame(time_rows)

time_summary.to_csv(
    OUT_TABLES / "adi_qc_scenario_by_timepoint.csv",
    index=False
)

# --------------------------------------------------
# 7. Baseline ADI QC summaries
# --------------------------------------------------

baseline = (
    adi.groupby(["sample_id", "time_point"], observed=True)
    .agg(
        n_ADI=("cell_barcode", "size"),
        median_counts=("raw_total_counts", "median"),
        median_genes=("raw_n_genes_by_counts", "median"),
        median_pct_mt=("raw_pct_counts_mt", "median"),
        min_counts=("raw_total_counts", "min"),
        min_genes=("raw_n_genes_by_counts", "min"),
        max_pct_mt=("raw_pct_counts_mt", "max"),
    )
    .reset_index()
)

baseline.to_csv(
    OUT_TABLES / "adi_qc_baseline_by_sample.csv",
    index=False
)

# --------------------------------------------------
# 8. Generate report
# --------------------------------------------------

lines = []

lines.append("ADI-FOCUSED QC SENSITIVITY ANALYSIS")
lines.append("=" * 42)
lines.append(f"Input: {INPUT}")
lines.append(f"Primary ADI cells: {len(adi)}")
lines.append(f"Samples containing primary ADI: {adi['sample_id'].nunique()}")
lines.append("")

lines.append("BASELINE ADI QC")
lines.append("-" * 42)

for metric in metrics:
    s = adi[metric].describe(
        percentiles=[0.01, 0.05, 0.25, 0.50, 0.75, 0.95, 0.99]
    )
    lines.append(f"\n{metric}")
    lines.append(s.to_string())

lines.append("\n\nOVERALL SCENARIO COMPARISON")
lines.append("-" * 42)
lines.append(overall.to_string(index=False))

lines.append("\n\nSAMPLE-LEVEL SCENARIO COMPARISON")
lines.append("-" * 42)

for scenario in scenario_names:
    subset = sample_summary[
        sample_summary["scenario"] == scenario
    ]
    lines.append(f"\n{scenario}")
    lines.append(
        subset[
            [
                "sample_id",
                "total_ADI_cells",
                "flagged_cells",
                "retained_cells",
                "flagged_percent",
            ]
        ].to_string(index=False)
    )

lines.append("\n\nINTERPRETATION LIMITATIONS")
lines.append("-" * 42)
lines.append(
    "All thresholds are exploratory sensitivity scenarios only."
)
lines.append(
    "No cells were removed from the source AnnData object."
)
lines.append(
    "No normalization or transformation was performed."
)
lines.append(
    "Flagged cells are not automatically low-quality cells."
)
lines.append(
    "Cell counts do not represent independent biological replicates."
)
lines.append(
    "No final QC threshold has been selected."
)

OUT_REPORT.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8"
)

print("\nOVERALL SCENARIO SUMMARY")
print(overall.to_string(index=False))

print("\nADI cells:", len(adi))
print("Samples:", adi["sample_id"].nunique())

print("\nQC SENSITIVITY ANALYSIS COMPLETED")
print("Tables:", OUT_TABLES)
print("Report:", OUT_REPORT)
print("Source AnnData was not modified.")
print("No cells were filtered.")

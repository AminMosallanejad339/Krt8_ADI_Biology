
from pathlib import Path
import warnings

import numpy as np
import pandas as pd
import scanpy as sc
import matplotlib.pyplot as plt
import seaborn as sns

warnings.filterwarnings("ignore", category=FutureWarning)

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/processed/GSE141259_primary_raw.h5ad"

TABLE_DIR = ROOT / "results/tables/qc_audit"
FIG_DIR = ROOT / "results/figures/qc_audit"
REPORT_DIR = ROOT / "results/reports"

for folder in [TABLE_DIR, FIG_DIR, REPORT_DIR]:
    folder.mkdir(parents=True, exist_ok=True)

METRICS = [
    "raw_total_counts",
    "raw_n_genes_by_counts",
    "raw_pct_counts_mt",
]

print("=== QC DISTRIBUTION AUDIT ===")
print("Input:", INPUT)

if not INPUT.exists():
    raise FileNotFoundError(INPUT)

adata = sc.read_h5ad(INPUT)

required = ["sample_id", "time_point", "cell_type"] + METRICS
missing = [x for x in required if x not in adata.obs.columns]

if missing:
    raise ValueError(f"Missing required columns: {missing}")

obs = adata.obs[required].copy()

for col in METRICS:
    obs[col] = pd.to_numeric(obs[col], errors="coerce")

if obs[METRICS].isna().any().any():
    raise ValueError("Missing or non-numeric QC metric values detected.")

if (obs[METRICS] < 0).any().any():
    raise ValueError("Negative QC metric values detected.")

print("Cells:", len(obs))
print("Samples:", obs["sample_id"].nunique())
print("Cell types:", obs["cell_type"].nunique())

# --------------------------------------------------
# 1. Overall summary
# --------------------------------------------------

overall = obs[METRICS].describe(
    percentiles=[0.01, 0.05, 0.25, 0.50, 0.75, 0.95, 0.99]
).T

overall.to_csv(TABLE_DIR / "qc_overall_summary.csv")

# --------------------------------------------------
# 2. Per-sample summary
# --------------------------------------------------

sample_summary = (
    obs.groupby(["sample_id", "time_point"], observed=True)
    .agg(
        n_cells=("raw_total_counts", "size"),
        median_counts=("raw_total_counts", "median"),
        q1_counts=("raw_total_counts", lambda x: x.quantile(0.25)),
        q3_counts=("raw_total_counts", lambda x: x.quantile(0.75)),
        median_genes=("raw_n_genes_by_counts", "median"),
        q1_genes=("raw_n_genes_by_counts", lambda x: x.quantile(0.25)),
        q3_genes=("raw_n_genes_by_counts", lambda x: x.quantile(0.75)),
        median_pct_mt=("raw_pct_counts_mt", "median"),
        q1_pct_mt=("raw_pct_counts_mt", lambda x: x.quantile(0.25)),
        q3_pct_mt=("raw_pct_counts_mt", lambda x: x.quantile(0.75)),
    )
    .reset_index()
)

sample_summary.to_csv(
    TABLE_DIR / "qc_by_sample.csv", index=False
)

# --------------------------------------------------
# 3. Per-cell-type summary
# --------------------------------------------------

celltype_summary = (
    obs.groupby("cell_type", observed=True)
    .agg(
        n_cells=("raw_total_counts", "size"),
        median_counts=("raw_total_counts", "median"),
        median_genes=("raw_n_genes_by_counts", "median"),
        median_pct_mt=("raw_pct_counts_mt", "median"),
    )
    .reset_index()
    .sort_values("n_cells", ascending=False)
)

celltype_summary.to_csv(
    TABLE_DIR / "qc_by_cell_type.csv", index=False
)

# --------------------------------------------------
# 4. Per-sample and cell-type detailed summary
# --------------------------------------------------

sample_celltype = (
    obs.groupby(
        ["sample_id", "time_point", "cell_type"],
        observed=True
    )
    .agg(
        n_cells=("raw_total_counts", "size"),
        median_counts=("raw_total_counts", "median"),
        median_genes=("raw_n_genes_by_counts", "median"),
        median_pct_mt=("raw_pct_counts_mt", "median"),
    )
    .reset_index()
)

sample_celltype.to_csv(
    TABLE_DIR / "qc_by_sample_and_cell_type.csv",
    index=False
)

# --------------------------------------------------
# 5. Descriptive extreme-value flags
# These are NOT filtering thresholds.
# --------------------------------------------------

flags = pd.DataFrame(index=obs.index)

for metric in METRICS:
    lower = obs[metric].quantile(0.01)
    upper = obs[metric].quantile(0.99)

    flags[f"{metric}_below_global_p01"] = obs[metric] < lower
    flags[f"{metric}_above_global_p99"] = obs[metric] > upper

flags["sample_id"] = obs["sample_id"]
flags["time_point"] = obs["time_point"]
flags["cell_type"] = obs["cell_type"]

flags.to_csv(TABLE_DIR / "descriptive_extreme_cells.csv")

extreme_summary = (
    flags.groupby(["sample_id", "time_point"], observed=True)
    .agg(
        n_cells=("cell_type", "size"),
        **{
            f"{metric}_low": (f"{metric}_below_global_p01", "sum")
            for metric in METRICS
        },
        **{
            f"{metric}_high": (f"{metric}_above_global_p99", "sum")
            for metric in METRICS
        },
    )
    .reset_index()
)

extreme_summary.to_csv(
    TABLE_DIR / "descriptive_extremes_by_sample.csv",
    index=False
)

# --------------------------------------------------
# 6. Figures
# --------------------------------------------------

sns.set_theme(style="whitegrid")

# Overall distributions
fig, axes = plt.subplots(1, 3, figsize=(16, 4))

for ax, metric in zip(axes, METRICS):
    sns.histplot(
        obs[metric],
        bins=50,
        kde=True,
        ax=ax
    )
    ax.set_title(metric)
    ax.set_ylabel("Number of cells")

fig.tight_layout()
fig.savefig(
    FIG_DIR / "qc_overall_distributions.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close(fig)

# Per-sample boxplots
for metric in METRICS:
    fig, ax = plt.subplots(figsize=(16, 6))

    order = (
        obs.groupby("sample_id", observed=True)[metric]
        .median()
        .sort_values()
        .index
    )

    sns.boxplot(
        data=obs,
        x="sample_id",
        y=metric,
        order=order,
        showfliers=False,
        ax=ax
    )

    ax.set_title(f"{metric} by sample")
    ax.set_xlabel("Sample")
    ax.tick_params(axis="x", rotation=90)

    fig.tight_layout()
    fig.savefig(
        FIG_DIR / f"{metric}_by_sample.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close(fig)

# Relationship between counts and detected genes
fig, ax = plt.subplots(figsize=(7, 6))

sns.scatterplot(
    data=obs,
    x="raw_total_counts",
    y="raw_n_genes_by_counts",
    hue="cell_type",
    alpha=0.35,
    s=12,
    linewidth=0,
    ax=ax,
    legend=False
)

ax.set_title("Raw counts vs detected genes")
fig.tight_layout()
fig.savefig(
    FIG_DIR / "counts_vs_detected_genes.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close(fig)

# Mitochondrial percentage vs counts
fig, ax = plt.subplots(figsize=(7, 6))

sns.scatterplot(
    data=obs,
    x="raw_total_counts",
    y="raw_pct_counts_mt",
    hue="cell_type",
    alpha=0.35,
    s=12,
    linewidth=0,
    ax=ax,
    legend=False
)

ax.set_title("Mitochondrial percentage vs raw counts")
fig.tight_layout()
fig.savefig(
    FIG_DIR / "mitochondrial_vs_counts.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close(fig)

# --------------------------------------------------
# 7. Text report
# --------------------------------------------------

lines = [
    "QC DISTRIBUTION AUDIT",
    "=====================",
    "",
    f"Cells: {adata.n_obs}",
    f"Genes: {adata.n_vars}",
    f"Samples: {obs['sample_id'].nunique()}",
    f"Cell types: {obs['cell_type'].nunique()}",
    "",
    "Overall QC summary:",
    overall.to_string(),
    "",
    "Samples with the fewest cells:",
    sample_summary.nsmallest(10, "n_cells").to_string(index=False),
    "",
    "Samples with the most cells:",
    sample_summary.nlargest(10, "n_cells").to_string(index=False),
    "",
    "Cell types with the fewest cells:",
    celltype_summary.nsmallest(10, "n_cells").to_string(index=False),
    "",
    "IMPORTANT:",
    "No cells were filtered.",
    "No QC thresholds were applied.",
    "P01/P99 flags are descriptive only.",
    "The source AnnData file was not modified.",
]

report_path = REPORT_DIR / "qc_distribution_audit.txt"
report_path.write_text("\n".join(lines), encoding="utf-8")

print("\nQC AUDIT COMPLETED")
print("Tables:", TABLE_DIR)
print("Figures:", FIG_DIR)
print("Report:", report_path)
print("\nNo filtering or normalization was performed.")

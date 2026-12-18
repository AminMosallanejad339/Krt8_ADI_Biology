from pathlib import Path
import re

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import spearmanr


ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "results/tables/gene_program_scores/adi_program_scores_by_sample.csv"

OUT_TABLES = ROOT / "results/tables/temporal_pattern_analysis"
OUT_FIGURES = ROOT / "results/figures/temporal_pattern_analysis"
OUT_REPORT = ROOT / "results/reports/temporal_pattern_analysis_report.txt"

MIN_CELLS = 20

PROGRAMS = {
    "AT1": "AT1_differentiation_associated",
    "IFN": "IFN_associated",
    "Remodeling": "Maladaptive_remodeling_associated",
}

TIERS = ["core", "full"]


def parse_day(value):
    match = re.fullmatch(r"\s*day\s*(\d+)\s*", str(value), re.I)
    return int(match.group(1)) if match else np.nan


def score_columns():
    return [
        f"{program}_{tier}_score"
        for program in PROGRAMS.values()
        for tier in TIERS
    ]


def validate(df):
    required = [
        "sample_id",
        "time_point",
        "n_adi_cells",
    ] + [
        f"{program}_{tier}_score_{stat}"
        for program in PROGRAMS.values()
        for tier in TIERS
        for stat in ["median", "mean"]
    ]

    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if df["sample_id"].duplicated().any():
        raise ValueError("Duplicate sample_id values.")

    if (df["n_adi_cells"] < 0).any():
        raise ValueError("Negative n_adi_cells values.")

    for col in required[3:]:
        if not np.isfinite(df[col].to_numpy(dtype=float)).all():
            raise ValueError(f"Non-finite values in {col}")


def prepare_data(df):
    result = df.copy()
    result["day"] = result["time_point"].map(parse_day)
    result["is_pbs"] = result["time_point"].astype(str).str.contains(
        "PBS", case=False, na=False
    )
    result["low_cell_count"] = result["n_adi_cells"] < MIN_CELLS

    numeric = result[result["day"].notna()].copy()
    pbs = result[result["is_pbs"]].copy()

    numeric["day"] = numeric["day"].astype(int)

    return result, numeric, pbs


def make_timepoint_summary(numeric):
    rows = []

    for day, group in numeric.groupby("day"):
        row = {
            "day": int(day),
            "n_samples": len(group),
            "total_adi_cells": int(group["n_adi_cells"].sum()),
            "sample_adi_cells_median": float(group["n_adi_cells"].median()),
        }

        for program in PROGRAMS.values():
            for tier in TIERS:
                col = f"{program}_{tier}_score_median"
                values = group[col]

                row[f"{program}_{tier}_between_sample_median"] = values.median()
                row[f"{program}_{tier}_between_sample_min"] = values.min()
                row[f"{program}_{tier}_between_sample_max"] = values.max()
                row[f"{program}_{tier}_between_sample_range"] = (
                    values.max() - values.min()
                )

        rows.append(row)

    return pd.DataFrame(rows).sort_values("day")


def make_replicate_consistency(numeric):
    rows = []

    for day, group in numeric.groupby("day"):
        if len(group) < 2:
            continue

        for program_name, program in PROGRAMS.items():
            for tier in TIERS:
                col = f"{program}_{tier}_score_median"
                values = group[col].to_numpy(dtype=float)

                rows.append({
                    "day": int(day),
                    "program": program_name,
                    "tier": tier,
                    "n_samples": len(group),
                    "sample_ids": ";".join(group["sample_id"].astype(str)),
                    "score_min": values.min(),
                    "score_max": values.max(),
                    "score_range": values.max() - values.min(),
                    "all_same_direction_from_zero": bool(
                        np.all(values >= 0) or np.all(values <= 0)
                    ),
                })

    return pd.DataFrame(rows)


def make_time_associations(numeric, label):
    rows = []

    for program_name, program in PROGRAMS.items():
        for tier in TIERS:
            col = f"{program}_{tier}_score_median"

            for stat in ["all_samples", "at_least_20_cells"]:
                subset = numeric.copy()

                if stat == "at_least_20_cells":
                    subset = subset[subset["n_adi_cells"] >= MIN_CELLS]

                if len(subset) < 3 or subset["day"].nunique() < 3:
                    rho = np.nan
                else:
                    rho = spearmanr(
                        subset["day"],
                        subset[col],
                    ).statistic

                rows.append({
                    "score": col,
                    "program": program_name,
                    "tier": tier,
                    "sample_subset": stat,
                    "n_samples": len(subset),
                    "n_distinct_days": subset["day"].nunique(),
                    "spearman_rho_time_vs_sample_median": rho,
                })

    return pd.DataFrame(rows)


def plot_sample_timecourse(numeric):
    fig, axes = plt.subplots(3, 1, figsize=(14, 14), sharex=True)

    for ax, (name, program) in zip(axes, PROGRAMS.items()):
        for tier, marker in [("core", "o"), ("full", "^")]:
            col = f"{program}_{tier}_score_median"

            regular = numeric[numeric["n_adi_cells"] >= MIN_CELLS]
            small = numeric[numeric["n_adi_cells"] < MIN_CELLS]

            ax.scatter(
                regular["day"],
                regular[col],
                marker=marker,
                s=55,
                alpha=0.8,
                label=f"{tier.capitalize()} (n ADI ≥ {MIN_CELLS})",
            )

            ax.scatter(
                small["day"],
                small[col],
                marker=marker,
                s=65,
                facecolors="none",
                edgecolors="black",
                label=f"{tier.capitalize()} (<{MIN_CELLS} ADI)",
            )

            for _, row in small.iterrows():
                ax.annotate(
                    row["sample_id"],
                    (row["day"], row[col]),
                    xytext=(3, 4),
                    textcoords="offset points",
                    fontsize=7,
                )

        ax.axhline(0, linestyle="--", linewidth=0.8)
        ax.set_ylabel("Sample median score")
        ax.set_title(name)
        ax.grid(alpha=0.2)
        ax.legend(fontsize=8, ncol=2)

    axes[-1].set_xlabel("Injury time (days)")
    axes[-1].set_xticks(sorted(numeric["day"].unique()))

    fig.suptitle(
        "Descriptive temporal patterns in ADI gene-program scores",
        fontsize=14,
    )
    fig.tight_layout()

    fig.savefig(OUT_FIGURES / "01_sample_temporal_patterns.png", dpi=300)
    fig.savefig(OUT_FIGURES / "01_sample_temporal_patterns.pdf")
    plt.close(fig)


def plot_mean_median_comparison(numeric):
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    for ax, (name, program) in zip(axes, PROGRAMS.items()):
        for tier, marker in [("core", "o"), ("full", "^")]:
            med = f"{program}_{tier}_score_median"
            mean = f"{program}_{tier}_score_mean"

            ax.scatter(
                numeric[med],
                numeric[mean],
                marker=marker,
                alpha=0.8,
                label=tier.capitalize(),
            )

        ax.axhline(0, linestyle="--", linewidth=0.7)
        ax.axvline(0, linestyle="--", linewidth=0.7)
        ax.set_xlabel("Sample median of cell scores")
        ax.set_ylabel("Sample mean of cell scores")
        ax.set_title(name)
        ax.legend()
        ax.grid(alpha=0.2)

    fig.suptitle("Mean–median sensitivity across samples", fontsize=14)
    fig.tight_layout()

    fig.savefig(OUT_FIGURES / "02_mean_median_comparison.png", dpi=300)
    fig.savefig(OUT_FIGURES / "02_mean_median_comparison.pdf")
    plt.close(fig)


def main():
    OUT_TABLES.mkdir(parents=True, exist_ok=True)
    OUT_FIGURES.mkdir(parents=True, exist_ok=True)
    OUT_REPORT.parent.mkdir(parents=True, exist_ok=True)

    if not INPUT.exists():
        raise FileNotFoundError(INPUT)

    df = pd.read_csv(INPUT)
    validate(df)

    all_data, numeric, pbs = prepare_data(df)

    time_summary = make_timepoint_summary(numeric)
    replicate = make_replicate_consistency(numeric)
    associations = make_time_associations(numeric, "all")

    sensitivity = numeric[numeric["n_adi_cells"] >= MIN_CELLS].copy()
    small = numeric[numeric["n_adi_cells"] < MIN_CELLS].copy()

    time_summary.to_csv(
        OUT_TABLES / "timepoint_sample_summary.csv", index=False
    )
    replicate.to_csv(
        OUT_TABLES / "within_timepoint_sample_consistency.csv", index=False
    )
    associations.to_csv(
        OUT_TABLES / "exploratory_time_associations.csv", index=False
    )
    all_data.to_csv(
        OUT_TABLES / "sample_level_data_with_flags.csv", index=False
    )

    plot_sample_timecourse(numeric)
    plot_mean_median_comparison(numeric)

    report = [
        "D19 TEMPORAL PATTERN ANALYSIS",
        "=" * 65,
        f"Total samples: {len(all_data)}",
        f"Numeric injury-time samples: {len(numeric)}",
        f"PBS samples: {len(pbs)}",
        f"Samples with >= {MIN_CELLS} ADI cells: {len(sensitivity)}",
        f"Numeric-time samples with < {MIN_CELLS} ADI cells: {len(small)}",
        f"Distinct numeric days: {numeric['day'].nunique()}",
        "",
        "Small numeric-time samples:",
        small[["sample_id", "time_point", "n_adi_cells"]].to_string(index=False),
        "",
        "PBS samples:",
        pbs[["sample_id", "time_point", "n_adi_cells"]].to_string(index=False),
        "",
        "Timepoint summary:",
        time_summary.to_string(index=False),
        "",
        "Exploratory Spearman associations:",
        associations.to_string(index=False),
        "",
        "Interpretation limitations:",
        "- Associations are descriptive and not confirmatory.",
        "- Time and sample effects cannot be separated reliably here.",
        "- Biological independence of samples remains unresolved.",
        "- Samples with few ADI cells are retained and flagged.",
        "- PBS is not treated as an injury day.",
        "- No cells were filtered and no scores were recalculated.",
    ]

    OUT_REPORT.write_text("\n".join(report), encoding="utf-8")

    print("=== D19 TEMPORAL ANALYSIS COMPLETED ===")
    print(f"Samples: {len(all_data)}")
    print(f"Numeric-time samples: {len(numeric)}")
    print(f"PBS samples: {len(pbs)}")
    print(f"Samples >= {MIN_CELLS} ADI cells: {len(sensitivity)}")
    print(f"Tables: {OUT_TABLES}")
    print(f"Figures: {OUT_FIGURES}")
    print(f"Report: {OUT_REPORT}")


if __name__ == "__main__":
    main()

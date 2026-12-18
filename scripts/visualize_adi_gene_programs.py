from pathlib import Path
import re

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[1]

CELL_FILE = ROOT / "results/tables/gene_program_scores/adi_cell_program_scores.csv"
SAMPLE_FILE = ROOT / "results/tables/gene_program_scores/adi_program_scores_by_sample.csv"

OUT = ROOT / "results/figures/gene_program_analysis"
REPORT = ROOT / "results/reports/gene_program_visualization_report.txt"

PROGRAMS = {
    "AT1": "AT1_differentiation_associated",
    "IFN": "IFN_associated",
    "Remodeling": "Maladaptive_remodeling_associated",
}

TIERS = ["core", "full"]
MIN_CELLS_FLAG = 20


def time_order(value):
    value = str(value).strip()

    if "PBS" in value.upper():
        return 0

    match = re.search(r"day\s*(\d+)", value, flags=re.IGNORECASE)

    if match:
        return int(match.group(1))

    return 999


def validate_data(cells, samples):
    if cells.empty or samples.empty:
        raise ValueError("Input score table is empty.")

    if cells["sample_id"].isna().any():
        raise ValueError("Missing sample_id in cell-level table.")

    if samples["sample_id"].isna().any():
        raise ValueError("Missing sample_id in sample-level table.")

    if cells["sample_id"].nunique() != samples["sample_id"].nunique():
        raise ValueError("Cell and sample tables have different sample counts.")

    score_columns = [
        f"{program}_{tier}_score"
        for program in PROGRAMS.values()
        for tier in TIERS
    ]

    for col in score_columns:
        if col not in cells.columns:
            raise ValueError(f"Missing cell score column: {col}")

        if not np.isfinite(cells[col].to_numpy(dtype=float)).all():
            raise ValueError(f"Non-finite values in {col}")

    return score_columns


def plot_cell_distributions(cells, score_columns):
    fig, axes = plt.subplots(2, 3, figsize=(15, 9))
    axes = axes.flatten()

    for ax, program_name, program in zip(
        axes, PROGRAMS.keys(), PROGRAMS.values()
    ):
        core = cells[f"{program}_core_score"].to_numpy()
        full = cells[f"{program}_full_score"].to_numpy()

        ax.boxplot(
            [core, full],
            tick_labels=["Core", "Full"],
            showfliers=False,
            widths=0.5,
        )

        ax.set_title(program_name)
        ax.set_ylabel("Module score")
        ax.axhline(0, linestyle="--", linewidth=0.8)
        ax.grid(axis="y", alpha=0.2)

    fig.suptitle(
        "ADI gene-program score distributions",
        fontsize=15,
    )
    fig.tight_layout()

    fig.savefig(OUT / "01_cell_score_distributions.png", dpi=300)
    fig.savefig(OUT / "01_cell_score_distributions.pdf")
    plt.close(fig)


def plot_cell_correlations(cells):
    pairs = [
        ("AT1", "IFN"),
        ("AT1", "Remodeling"),
        ("IFN", "Remodeling"),
    ]

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    for ax, (a, b) in zip(axes, pairs):
        x = cells[f"{PROGRAMS[a]}_core_score"].to_numpy()
        y = cells[f"{PROGRAMS[b]}_core_score"].to_numpy()

        hb = ax.hexbin(
            x, y,
            gridsize=35,
            mincnt=1,
            bins="log",
        )

        ax.set_xlabel(f"{a} Core score")
        ax.set_ylabel(f"{b} Core score")
        ax.set_title(f"{a} vs {b}")
        ax.axhline(0, linestyle="--", linewidth=0.6)
        ax.axvline(0, linestyle="--", linewidth=0.6)

    fig.colorbar(hb, ax=axes, label="Cell density (log scale)")
    fig.suptitle("Cell-level co-organization of Core programs", fontsize=14)
    fig.tight_layout()

    fig.savefig(OUT / "02_cell_program_correlations.png", dpi=300)
    fig.savefig(OUT / "02_cell_program_correlations.pdf")
    plt.close(fig)


def plot_correlation_heatmaps():
    files = {
        "Pooled cells": ROOT / "results/tables/gene_program_score_robustness/cell_score_correlations_pooled.csv",
        "Within-sample centered cells": ROOT / "results/tables/gene_program_score_robustness/cell_score_correlations_within_sample.csv",
    }

    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    program_labels = ["AT1 Core", "IFN Core", "Remodeling Core"]

    for ax, (title, path) in zip(axes, files.items()):
        df = pd.read_csv(path)

        matrix = np.eye(3)

        for i, a in enumerate(PROGRAMS.values()):
            for j, b in enumerate(PROGRAMS.values()):
                if i >= j:
                    continue

                col_a = f"{a}_core_score"
                col_b = f"{b}_core_score"

                row = df[
                    ((df["score_1"] == col_a) & (df["score_2"] == col_b))
                    | ((df["score_1"] == col_b) & (df["score_2"] == col_a))
                ]

                if len(row) != 1:
                    raise ValueError(f"Could not identify correlation: {a}, {b}")

                rho = float(row.iloc[0]["spearman_rho"])
                matrix[i, j] = rho
                matrix[j, i] = rho

        image = ax.imshow(matrix, vmin=-1, vmax=1, aspect="auto")
        ax.set_xticks(range(3), program_labels, rotation=35, ha="right")
        ax.set_yticks(range(3), program_labels)
        ax.set_title(title)

        for i in range(3):
            for j in range(3):
                ax.text(
                    j, i, f"{matrix[i, j]:.2f}",
                    ha="center", va="center",
                )

    fig.colorbar(image, ax=axes, label="Spearman correlation")
    fig.suptitle("Core program correlation comparison", fontsize=14)
    fig.tight_layout()

    fig.savefig(OUT / "03_program_correlation_heatmaps.png", dpi=300)
    fig.savefig(OUT / "03_program_correlation_heatmaps.pdf")
    plt.close(fig)


def plot_temporal_sample_scores(samples):
    fig, axes = plt.subplots(3, 1, figsize=(14, 15), sharex=True)

    plot_data = samples.copy()
    plot_data["time_order"] = plot_data["time_point"].map(time_order)

    # PBS is plotted separately at the left of the time course.
    plot_data["plot_x"] = plot_data["time_order"].astype(float)

    for ax, (label, program) in zip(axes, PROGRAMS.items()):
        for tier, marker, offset in [
            ("core", "o", -0.12),
            ("full", "^", 0.12),
        ]:
            score = f"{program}_{tier}_score_median"

            x = plot_data["plot_x"].to_numpy() + offset
            y = plot_data[score].to_numpy()

            ax.scatter(
                x,
                y,
                marker=marker,
                s=45,
                alpha=0.8,
                label=tier.capitalize(),
            )

            # Label samples with fewer than 20 ADI cells.
            for _, row in plot_data.iterrows():
                if row["n_adi_cells"] < MIN_CELLS_FLAG:
                    ax.annotate(
                        f"{row['sample_id']} (n={row['n_adi_cells']})",
                        (
                            row["plot_x"] + offset,
                            row[score],
                        ),
                        fontsize=7,
                        xytext=(3, 4),
                        textcoords="offset points",
                    )

        ax.axhline(0, linestyle="--", linewidth=0.8)
        ax.set_ylabel("Median module score")
        ax.set_title(label)
        ax.legend()
        ax.grid(axis="y", alpha=0.2)

    days = sorted(
        x for x in plot_data["time_order"].unique()
        if x not in [0, 999]
    )

    ticks = [0] + days
    labels = ["PBS"] + [f"Day {int(x)}" for x in days]

    axes[-1].set_xticks(ticks, labels, rotation=45, ha="right")
    axes[-1].set_xlabel("Time point (PBS shown separately)")

    fig.suptitle(
        "Sample-level temporal distribution of ADI gene-program scores",
        fontsize=15,
    )
    fig.tight_layout()

    fig.savefig(OUT / "04_temporal_sample_score_patterns.png", dpi=300)
    fig.savefig(OUT / "04_temporal_sample_score_patterns.pdf")
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)

    if not CELL_FILE.exists():
        raise FileNotFoundError(CELL_FILE)

    if not SAMPLE_FILE.exists():
        raise FileNotFoundError(SAMPLE_FILE)

    cells = pd.read_csv(CELL_FILE)
    samples = pd.read_csv(SAMPLE_FILE)

    score_columns = validate_data(cells, samples)

    print("=== D18 VISUALIZATION ===")
    print(f"Cells: {len(cells)}")
    print(f"Samples: {len(samples)}")

    plot_cell_distributions(cells, score_columns)
    plot_cell_correlations(cells)
    plot_correlation_heatmaps()
    plot_temporal_sample_scores(samples)

    small = samples[samples["n_adi_cells"] < MIN_CELLS_FLAG]

    report = [
        "D18 GENE PROGRAM VISUALIZATION REPORT",
        "=" * 60,
        f"Cells: {len(cells)}",
        f"Samples: {len(samples)}",
        f"Samples with fewer than {MIN_CELLS_FLAG} ADI cells: {len(small)}",
        "",
        "Small ADI samples:",
        small[["sample_id", "time_point", "n_adi_cells"]].to_string(index=False),
        "",
        "Figures generated:",
        "01_cell_score_distributions.png/.pdf",
        "02_cell_program_correlations.png/.pdf",
        "03_program_correlation_heatmaps.png/.pdf",
        "04_temporal_sample_score_patterns.png/.pdf",
        "",
        "No filtering, normalization, or scoring was performed in this step.",
        "All temporal plots are descriptive.",
        "PBS controls are displayed separately from injury time points.",
        "Samples with fewer than 20 ADI cells are explicitly annotated.",
    ]

    REPORT.write_text("\n".join(report), encoding="utf-8")

    print(f"Figures: {OUT}")
    print(f"Report: {REPORT}")
    print("D18 VISUALIZATION COMPLETED.")


if __name__ == "__main__":
    main()

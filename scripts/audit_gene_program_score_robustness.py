from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr


ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "results/tables/gene_program_scores/adi_cell_program_scores.csv"
SAMPLE_INPUT = ROOT / "results/tables/gene_program_scores/adi_program_scores_by_sample.csv"

OUT = ROOT / "results/tables/gene_program_score_robustness"
REPORT = ROOT / "results/reports/gene_program_score_robustness_report.txt"

PROGRAMS = [
    "AT1_differentiation_associated",
    "IFN_associated",
    "Maladaptive_remodeling_associated",
]

TIERS = ["core", "full"]
MIN_CELLS_SENSITIVITY = 20


def safe_spearman(x, y):
    valid = np.isfinite(x) & np.isfinite(y)
    x = np.asarray(x)[valid]
    y = np.asarray(y)[valid]

    if len(x) < 3 or np.unique(x).size < 2 or np.unique(y).size < 2:
        return np.nan, np.nan, len(x)

    result = spearmanr(x, y)
    return float(result.statistic), float(result.pvalue), len(x)


def correlation_table(df, columns, level):
    rows = []

    for i, col1 in enumerate(columns):
        for col2 in columns[i + 1:]:
            rho, p, n = safe_spearman(
                df[col1].to_numpy(dtype=float),
                df[col2].to_numpy(dtype=float),
            )

            rows.append({
                "level": level,
                "score_1": col1,
                "score_2": col2,
                "spearman_rho": rho,
                "p_value_descriptive_only": p,
                "n": n,
            })

    return pd.DataFrame(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)

    if not INPUT.exists():
        raise FileNotFoundError(INPUT)

    if not SAMPLE_INPUT.exists():
        raise FileNotFoundError(SAMPLE_INPUT)

    cells = pd.read_csv(INPUT)
    samples = pd.read_csv(SAMPLE_INPUT)

    score_columns = [
        f"{program}_{tier}_score"
        for program in PROGRAMS
        for tier in TIERS
    ]

    required = ["sample_id", "time_point", "cell_type"] + score_columns
    missing = sorted(set(required) - set(cells.columns))

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if cells["sample_id"].isna().any():
        raise ValueError("Missing sample IDs.")

    if cells[score_columns].isna().any().any():
        raise ValueError("Missing score values.")

    if not np.isfinite(cells[score_columns].to_numpy()).all():
        raise ValueError("Non-finite score values.")

    print("=== GENE PROGRAM SCORE ROBUSTNESS AUDIT ===")
    print(f"ADI cells: {len(cells)}")
    print(f"Samples: {cells['sample_id'].nunique()}")

    # 1. Core vs full agreement within each program.
    core_full_rows = []

    for program in PROGRAMS:
        core = f"{program}_core_score"
        full = f"{program}_full_score"

        rho, p, n = safe_spearman(
            cells[core].to_numpy(dtype=float),
            cells[full].to_numpy(dtype=float),
        )

        core_full_rows.append({
            "program": program,
            "spearman_core_vs_full": rho,
            "p_value_descriptive_only": p,
            "n_cells": n,
        })

    core_full = pd.DataFrame(core_full_rows)
    core_full.to_csv(OUT / "core_full_agreement.csv", index=False)

    # 2. Pooled cell-level correlations.
    pooled = correlation_table(cells, score_columns, "pooled_cells")
    pooled.to_csv(OUT / "cell_score_correlations_pooled.csv", index=False)

    # 3. Within-sample centered correlations.
    centered = cells.copy()

    for col in score_columns:
        centered[col] = (
            centered[col]
            - centered.groupby("sample_id", observed=True)[col].transform("mean")
        )

    within = correlation_table(
        centered,
        score_columns,
        "within_sample_centered_cells",
    )
    within.to_csv(
        OUT / "cell_score_correlations_within_sample.csv",
        index=False,
    )

    # 4. Sample-level correlations, all samples.
    sample_score_columns = [
        f"{col}_median" for col in score_columns
    ]

    missing_sample = sorted(set(
        ["sample_id", "n_adi_cells"] + sample_score_columns
    ) - set(samples.columns))

    if missing_sample:
        raise ValueError(
            f"Missing sample summary columns: {missing_sample}"
        )

    all_sample_corr = correlation_table(
        samples,
        sample_score_columns,
        "sample_medians_all_samples",
    )
    all_sample_corr.to_csv(
        OUT / "sample_score_correlations_all.csv",
        index=False,
    )

    # 5. Sensitivity summary excluding samples with fewer than 20 ADI cells.
    # This is a descriptive stability check, not a biological exclusion.
    adequate = samples.loc[
        samples["n_adi_cells"] >= MIN_CELLS_SENSITIVITY
    ].copy()

    adequate_corr = correlation_table(
        adequate,
        sample_score_columns,
        "sample_medians_at_least_20_cells",
    )
    adequate_corr.to_csv(
        OUT / "sample_score_correlations_sensitivity.csv",
        index=False,
    )

    # 6. Per-sample score summaries and sample-size flags.
    sample_flags = samples[
        ["sample_id", "time_point", "n_adi_cells"]
    ].copy()

    sample_flags["small_ADI_sample_lt20"] = (
        sample_flags["n_adi_cells"] < MIN_CELLS_SENSITIVITY
    )

    sample_flags.to_csv(
        OUT / "sample_size_reliability_flags.csv",
        index=False,
    )

    report = [
        "GENE PROGRAM SCORE ROBUSTNESS AUDIT",
        "=" * 65,
        f"Cells: {len(cells)}",
        f"Samples: {cells['sample_id'].nunique()}",
        "",
        "CORE VS FULL AGREEMENT",
        "-" * 65,
        core_full.to_string(index=False),
        "",
        "POOLED CELL-LEVEL CORRELATIONS",
        "-" * 65,
        pooled.to_string(index=False),
        "",
        "WITHIN-SAMPLE CENTERED CELL-LEVEL CORRELATIONS",
        "-" * 65,
        within.to_string(index=False),
        "",
        "SAMPLE-LEVEL CORRELATIONS: ALL SAMPLES",
        "-" * 65,
        all_sample_corr.to_string(index=False),
        "",
        f"SAMPLE-LEVEL SENSITIVITY: n_ADI >= {MIN_CELLS_SENSITIVITY}",
        "-" * 65,
        f"Samples retained descriptively: {len(adequate)}",
        adequate_corr.to_string(index=False),
        "",
        "INTERPRETATION LIMITATIONS",
        "-" * 65,
        "Correlations are descriptive, not causal.",
        "P-values are exploratory and are not used for confirmatory inference.",
        "Cell-level correlations do not represent independent biological replicates.",
        "Within-sample centering reduces between-sample mean differences.",
        "The >=20-cell subset is a sensitivity analysis, not a filtering decision.",
        "No cells were removed from the source or analysis AnnData.",
    ]

    REPORT.write_text("\n".join(report), encoding="utf-8")

    print(f"Tables: {OUT}")
    print(f"Report: {REPORT}")
    print(f"Samples in >=20-cell sensitivity analysis: {len(adequate)}")
    print("No filtering or inferential biological testing performed.")
    print("ROBUSTNESS AUDIT COMPLETED.")


if __name__ == "__main__":
    main()

from pathlib import Path
import warnings

import numpy as np
import pandas as pd
import scanpy as sc


ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "data/processed/GSE141259_primary_raw.h5ad"
OUTPUT_DIR = ROOT / "data/processed"
TABLE_DIR = ROOT / "results/tables/gene_program_scores"
REPORT_DIR = ROOT / "results/reports"

OUTPUT_H5AD = OUTPUT_DIR / "GSE141259_ADI_normalized_scored.h5ad"

SEED = 42
TARGET_SUM = 10_000

PROGRAMS = {
    "AT1_differentiation_associated": {
        "core": [
            "Ager", "Pdpn", "Hopx", "Aqp5", "Cav1"
        ],
        "extended": [
            "Clic5", "Emp2", "Igfbp2", "Rtkn2", "Gata6"
        ],
    },
    "IFN_associated": {
        "core": [
            "Isg15", "Ifit1", "Ifit3", "Mx2", "Stat1", "Irf7"
        ],
        "extended": [
            "Ifit2", "Mx1", "Oas1a", "Oas1g", "Rsad2",
            "Usp18", "Stat2", "Ifitm3", "Bst2", "Gbp2", "Gbp3"
        ],
    },
    "Maladaptive_remodeling_associated": {
        "core": [
            "Ctgf", "Itgb6", "Areg", "Hbegf", "Edn1", "Lgals3"
        ],
        "extended": [
            "Mmp7", "Serpine1", "Timp1", "Fn1",
            "Cthrc1", "Il11", "Il11ra1"
        ],
    },
}


def main():
    for directory in [OUTPUT_DIR, TABLE_DIR, REPORT_DIR]:
        directory.mkdir(parents=True, exist_ok=True)

    if not INPUT.exists():
        raise FileNotFoundError(f"Input not found: {INPUT}")

    print("=== ADI GENE PROGRAM SCORING ===")
    print(f"Input: {INPUT}")

    # Read source AnnData; do not modify or overwrite it.
    source = sc.read_h5ad(INPUT)

    if "counts" not in source.layers:
        raise KeyError("Required raw counts layer is missing.")

    if "cell_type" not in source.obs:
        raise KeyError("cell_type annotation is missing.")

    if "sample_id" not in source.obs or "time_point" not in source.obs:
        raise KeyError("Sample/time metadata is incomplete.")

    # Verify raw count layer before creating analysis copy.
    counts = source.layers["counts"]

    if not np.isfinite(counts.data).all():
        raise ValueError("Counts contain non-finite values.")

    if (counts.data < 0).any():
        raise ValueError("Counts contain negative values.")

    if not np.allclose(counts.data, np.round(counts.data)):
        raise ValueError("Counts layer is not integer-valued.")

    # Primary ADI annotation only.
    adi_mask = (
        source.obs["cell_type"].astype(str).to_numpy()
        == "Krt8+ ADI"
    )

    if not adi_mask.any():
        raise ValueError("No primary ADI cells found.")

    adata = source[adi_mask].copy()

    if adata.n_obs != 2388:
        warnings.warn(
            f"Expected 2388 primary ADI cells; found {adata.n_obs}."
        )

    print(f"ADI cells: {adata.n_obs}")
    print(f"Genes: {adata.n_vars}")
    print(f"Samples: {adata.obs['sample_id'].nunique()}")

    # Preserve raw counts in the counts layer.
    # X is replaced only in this independent analysis object.
    adata.X = adata.layers["counts"].copy()

    # Normalize and log-transform the analysis copy.
    sc.pp.normalize_total(
        adata,
        target_sum=TARGET_SUM
    )
    sc.pp.log1p(adata)

    # Score core and full candidate programs separately.
    score_report = []

    for program, tiers in PROGRAMS.items():
        core = tiers["core"]
        full = core + tiers["extended"]

        for tier_name, genes in [
            ("core", core),
            ("full", full),
        ]:
            missing = sorted(set(genes) - set(adata.var_names))

            if missing:
                raise ValueError(
                    f"{program} ({tier_name}) missing genes: {missing}"
                )

            score_name = f"{program}_{tier_name}_score"

            sc.tl.score_genes(
                adata,
                gene_list=genes,
                score_name=score_name,
                ctrl_size=50,
                n_bins=25,
                random_state=SEED,
                use_raw=False,
            )

            values = adata.obs[score_name].to_numpy(dtype=float)

            if not np.isfinite(values).all():
                raise ValueError(
                    f"Non-finite values in {score_name}"
                )

            score_report.append({
                "program": program,
                "tier": tier_name,
                "score_name": score_name,
                "n_genes": len(genes),
                "genes": ";".join(genes),
                "mean_score": float(np.mean(values)),
                "median_score": float(np.median(values)),
                "sd_score": float(np.std(values, ddof=1)),
            })

            print(
                f"{score_name}: "
                f"genes={len(genes)}, "
                f"median={np.median(values):.4f}"
            )

    # Cell-level output.
    score_columns = [
        c for c in adata.obs.columns
        if c.endswith("_score")
    ]

    cell_table = adata.obs[
        ["sample_id", "time_point", "cell_type"] + score_columns
    ].copy()

    cell_table.insert(
        0,
        "cell_barcode",
        adata.obs_names.astype(str)
    )

    cell_table.to_csv(
        TABLE_DIR / "adi_cell_program_scores.csv",
        index=False
    )

    # Sample-level descriptive summary.
    sample_table = (
        adata.obs
        .groupby("sample_id", observed=True)
        .agg(
            time_point=("time_point", "first"),
            n_adi_cells=("cell_type", "size"),
            **{
                f"{score}_median": (score, "median")
                for score in score_columns
            },
            **{
                f"{score}_mean": (score, "mean")
                for score in score_columns
            },
        )
        .reset_index()
    )

    sample_table.to_csv(
        TABLE_DIR / "adi_program_scores_by_sample.csv",
        index=False
    )

    # Time-point summary is descriptive only.
    time_table = (
        adata.obs
        .groupby("time_point", observed=True)
        .agg(
            n_samples=("sample_id", "nunique"),
            n_adi_cells=("cell_type", "size"),
            **{
                f"{score}_median": (score, "median")
                for score in score_columns
            },
        )
        .reset_index()
    )

    time_table.to_csv(
        TABLE_DIR / "adi_program_scores_by_timepoint.csv",
        index=False
    )

    pd.DataFrame(score_report).to_csv(
        TABLE_DIR / "score_method_summary.csv",
        index=False
    )

    # Save normalized/scored analysis object.
    # The original raw counts remain in layers['counts'].
    adata.write_h5ad(OUTPUT_H5AD, compression="gzip")

    # Independent output validation.
    check = sc.read_h5ad(OUTPUT_H5AD)

    if check.shape != adata.shape:
        raise RuntimeError("Saved AnnData shape mismatch.")

    if "counts" not in check.layers:
        raise RuntimeError("Raw counts layer was not preserved.")

    if not np.allclose(
        check.layers["counts"].data,
        source[adi_mask].layers["counts"].data
    ):
        raise RuntimeError("Saved raw counts do not match source.")

    if not all(c in check.obs.columns for c in score_columns):
        raise RuntimeError("One or more score columns are missing.")

    report = [
        "ADI GENE PROGRAM SCORING REPORT",
        "=" * 60,
        f"Input: {INPUT}",
        f"Output: {OUTPUT_H5AD}",
        f"ADI cells: {adata.n_obs}",
        f"Genes: {adata.n_vars}",
        f"Samples represented: {adata.obs['sample_id'].nunique()}",
        f"Normalization: normalize_total(target_sum={TARGET_SUM})",
        "Transformation: log1p",
        "Scoring: scanpy.tl.score_genes",
        f"Control genes per score: 50",
        f"Expression bins: 25",
        f"Random seed: {SEED}",
        "",
        "Raw counts preserved in layers['counts'].",
        "Original source AnnData was not modified.",
        "No cell filtering was performed.",
        "No inferential statistical tests were performed.",
        "Sample and time-point summaries are descriptive.",
        "",
        "SCORE SUMMARY",
        "-" * 60,
        pd.DataFrame(score_report).to_string(index=False),
        "",
        "OUTPUT VALIDATION: PASSED",
    ]

    report_path = REPORT_DIR / "adi_gene_program_scoring_report.txt"
    report_path.write_text("\n".join(report), encoding="utf-8")

    print("\nOUTPUT FILES")
    print(f"AnnData: {OUTPUT_H5AD}")
    print(f"Tables: {TABLE_DIR}")
    print(f"Report: {report_path}")
    print("\nVALIDATION: PASSED")
    print("ADI GENE PROGRAM SCORING COMPLETED.")


if __name__ == "__main__":
    main()

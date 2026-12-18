from pathlib import Path
import pandas as pd
import scanpy as sc
import anndata as ad
import numpy as np
import sys

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/processed/GSE135893_annotated_raw_counts.h5ad"
OUT = ROOT / "results/D21K_human_epithelial_scoring/preprocessing_sensitivity"
OUT.mkdir(parents=True, exist_ok=True)

SEED = 42026
TARGET_SUM = 10000
CTRL_SIZE = 50
N_BINS = 25

PROGRAMS = {
    "AT1_core": ["AGER", "PDPN", "HOPX", "AQP5", "CAV1"],
    "IFN_core": ["ISG15", "IFIT1", "IFIT3", "MX2", "STAT1", "IRF7"],
    "Remodeling_core": ["CTGF", "ITGB6", "AREG", "HBEGF", "EDN1", "LGALS3"],
}

SCENARIOS = {
    "Baseline": [],
    "Exclude_VUILD59": ["VUILD59"],
    "Exclude_VUHD69": ["VUHD69"],
    "Exclude_both": ["VUILD59", "VUHD69"],
}


def main():
    print("Reading annotated raw-count AnnData...")
    adata = sc.read_h5ad(INPUT)

    required_obs = {
        "Diagnosis", "Sample_Source", "population",
        "Sample_Name", "orig.ident"
    }
    missing = required_obs - set(adata.obs.columns)
    if missing:
        raise ValueError(f"Missing metadata columns: {sorted(missing)}")

    # Primary human comparison: Vanderbilt epithelial cells, IPF vs Control.
    mask = (
        adata.obs["Sample_Source"].astype(str).eq("Vanderbilt")
        & adata.obs["Diagnosis"].astype(str).isin(["IPF", "Control"])
        & adata.obs["population"].astype(str).eq("Epithelial")
    )

    base = adata[mask].copy()
    del adata

    base.obs["Sample_Name"] = base.obs["Sample_Name"].astype(str)
    base.obs["Diagnosis"] = base.obs["Diagnosis"].astype(str)

    print(f"Baseline selected cells: {base.n_obs}")
    print("Baseline sample counts:")
    print(
        base.obs[["Sample_Name", "Diagnosis"]]
        .drop_duplicates()
        .groupby("Diagnosis", observed=True)
        .size()
        .to_string()
    )

    if base.n_obs != 28120:
        raise ValueError(
            f"Expected 28120 baseline epithelial cells, found {base.n_obs}. "
            "Stop and verify the selection criteria."
        )

    sample_map = base.obs[
        ["Sample_Name", "Diagnosis", "Sample_Source"]
    ].drop_duplicates()

    if sample_map["Sample_Name"].duplicated().any():
        raise ValueError(
            "A Sample_Name maps to multiple diagnosis/source combinations."
        )

    sample_counts = sample_map["Diagnosis"].value_counts().to_dict()
    if sample_counts != {"IPF": 7, "Control": 7}:
        raise ValueError(
            f"Expected 7 IPF and 7 Control samples; found {sample_counts}"
        )

    available = set(base.var_names.astype(str))
    for program, genes in PROGRAMS.items():
        missing_genes = sorted(set(genes) - available)
        if missing_genes:
            raise ValueError(
                f"{program}: genes missing from matrix: {missing_genes}"
            )

    all_cell_outputs = []
    all_sample_outputs = []
    all_group_outputs = []

    for scenario, excluded in SCENARIOS.items():
        print(f"\n===== {scenario} =====")
        keep = ~base.obs["Sample_Name"].isin(excluded)
        work = base[keep].copy()

        if work.n_obs == 0:
            raise ValueError(f"No cells remain in scenario {scenario}")

        print(f"Cells retained: {work.n_obs}")
        print(f"Excluded samples: {excluded}")

        # Re-normalize from raw counts independently in each scenario.
        sc.pp.normalize_total(work, target_sum=TARGET_SUM)
        sc.pp.log1p(work)

        for program, genes in PROGRAMS.items():
            sc.tl.score_genes(
                work,
                gene_list=genes,
                score_name=f"{program}_score",
                ctrl_size=CTRL_SIZE,
                n_bins=N_BINS,
                random_state=SEED,
                use_raw=False,
            )

        score_columns = [f"{p}_score" for p in PROGRAMS]

        cell_out = work.obs[
            [
                "Sample_Name", "orig.ident", "Diagnosis",
                "Sample_Source", "celltype"
            ] + score_columns
        ].copy()
        cell_out["scenario"] = scenario
        all_cell_outputs.append(cell_out.reset_index(names="cell_id"))

        sample_out = (
            work.obs.groupby(
                ["Sample_Name", "Diagnosis", "Sample_Source"],
                observed=True
            )
            .agg(
                n_epithelial_cells=("Sample_Name", "size"),
                n_libraries=("orig.ident", "nunique"),
                **{
                    f"{p}_median": (f"{p}_score", "median")
                    for p in PROGRAMS
                },
                **{
                    f"{p}_mean": (f"{p}_score", "mean")
                    for p in PROGRAMS
                },
            )
            .reset_index()
        )
        sample_out["scenario"] = scenario
        all_sample_outputs.append(sample_out)

        for program in PROGRAMS:
            col = f"{program}_median"
            for diagnosis in ["Control", "IPF"]:
                vals = sample_out.loc[
                    sample_out["Diagnosis"] == diagnosis, col
                ].dropna()

                all_group_outputs.append({
                    "scenario": scenario,
                    "program": program,
                    "Diagnosis": diagnosis,
                    "n_samples": len(vals),
                    "median_of_sample_medians": vals.median(),
                    "mean_of_sample_medians": vals.mean(),
                    "min_sample_median": vals.min(),
                    "max_sample_median": vals.max(),
                })

        print(
            sample_out[
                ["Sample_Name", "Diagnosis", "n_epithelial_cells"]
            ].to_string(index=False)
        )

        del work

    cell_df = pd.concat(all_cell_outputs, ignore_index=True)
    sample_df = pd.concat(all_sample_outputs, ignore_index=True)
    group_df = pd.DataFrame(all_group_outputs)

    cell_df.to_csv(OUT / "cell_level_scores_by_scenario.csv", index=False)
    sample_df.to_csv(OUT / "sample_level_scores_by_scenario.csv", index=False)
    group_df.to_csv(OUT / "group_summary_by_scenario.csv", index=False)

    report = [
        "GSE135893 D21-K preprocessing sensitivity analysis",
        "=" * 58,
        f"Input: {INPUT.relative_to(ROOT)}",
        f"Baseline selected cells: {base.n_obs}",
        "Selection: Vanderbilt epithelial cells; IPF versus Control.",
        "Sample_Name treated as provisional sample-level unit.",
        "",
        "Each scenario independently starts from raw counts,",
        "then applies normalize_total(target_sum=10000), log1p,",
        "and Scanpy score_genes.",
        f"Scoring parameters: ctrl_size={CTRL_SIZE}, n_bins={N_BINS}, seed={SEED}.",
        "No cell-level inferential testing was performed.",
        "Scores are transcriptional summaries, not direct measures",
        "of cell fate or pathway activity.",
        "",
        "[Group summary]",
        group_df.to_string(index=False),
        "",
        "[Output files]",
        "cell_level_scores_by_scenario.csv",
        "sample_level_scores_by_scenario.csv",
        "group_summary_by_scenario.csv",
    ]

    report_path = OUT / "preprocessing_sensitivity_report.txt"
    report_path.write_text("\n".join(report) + "\n", encoding="utf-8")

    print("\n".join(report))
    print(f"\nReport: {report_path}")
    print(f"Outputs: {OUT}")


if __name__ == "__main__":
    main()

from pathlib import Path
import numpy as np
import pandas as pd
import scanpy as sc
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/processed/GSE135893_annotated_raw_counts.h5ad"
OUT = ROOT / "results/D21K_human_epithelial_scoring"
REPORT = ROOT / "results/reports/GSE135893_D21K_scoring.txt"

PROGRAMS = {
    "AT1_core": ["AGER", "PDPN", "HOPX", "AQP5", "CAV1"],
    "IFN_core": ["ISG15", "IFIT1", "IFIT3", "MX2", "STAT1", "IRF7"],
    "Remodeling_core": ["CTGF", "ITGB6", "AREG", "HBEGF", "EDN1", "LGALS3"],
}

def main():
    if not INPUT.exists():
        raise FileNotFoundError(INPUT)

    OUT.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)

    adata = sc.read_h5ad(INPUT)

    required = [
        "Sample_Name", "orig.ident", "Diagnosis",
        "Sample_Source", "population", "celltype"
    ]
    missing = [x for x in required if x not in adata.obs.columns]
    if missing:
        raise RuntimeError(f"Missing metadata columns: {missing}")

    # Primary analysis: Vanderbilt epithelial cells, IPF versus Control.
    obs = adata.obs
    mask = (
        obs["population"].astype(str).eq("Epithelial")
        & obs["Sample_Source"].astype(str).eq("Vanderbilt")
        & obs["Diagnosis"].astype(str).isin(["IPF", "Control"])
    )
    work = adata[mask.to_numpy()].copy()

    if work.n_obs == 0:
        raise RuntimeError("No cells passed the predefined metadata selection.")

    # Confirm the expected sample-level design.
    sample_meta = (
        work.obs[["Sample_Name", "Diagnosis", "Sample_Source"]]
        .astype(str)
        .drop_duplicates()
    )
    if sample_meta["Sample_Name"].duplicated().any():
        raise RuntimeError("A Sample_Name has inconsistent diagnosis/source metadata.")

    counts = sample_meta.groupby("Diagnosis")["Sample_Name"].nunique().to_dict()
    if counts.get("IPF", 0) != 7 or counts.get("Control", 0) != 7:
        raise RuntimeError(f"Unexpected sample counts: {counts}")

    # Verify all signature genes before normalization/scoring.
    available = set(work.var_names.astype(str))
    for name, genes in PROGRAMS.items():
        missing_genes = sorted(set(genes) - available)
        if missing_genes:
            raise RuntimeError(f"{name} missing genes: {missing_genes}")

    # Preserve raw-count input; normalize only this in-memory working copy.
    sc.pp.normalize_total(work, target_sum=10000)
    sc.pp.log1p(work)

    score_names = {}
    for program, genes in PROGRAMS.items():
        score_name = f"{program}_score"
        sc.tl.score_genes(
            work,
            gene_list=genes,
            score_name=score_name,
            ctrl_size=50,
            n_bins=25,
            random_state=42026,
            use_raw=False,
        )
        score_names[program] = score_name

    # Cell-level scores with identifiers retained for auditability.
    score_columns = list(score_names.values())
    cell_scores = work.obs[
        ["Sample_Name", "orig.ident", "Diagnosis", "Sample_Source", "celltype"]
    ].copy()
    cell_scores[score_columns] = work.obs[score_columns].astype(float)
    cell_scores.to_csv(OUT / "cell_level_program_scores.csv", index=False)

    # Sample-level summaries: the provisional biological unit is Sample_Name.
    grouped = cell_scores.groupby(
        ["Sample_Name", "Diagnosis", "Sample_Source"],
        observed=True
    )

    summary = grouped.agg(
        n_epithelial_cells=("celltype", "size"),
        n_libraries=("orig.ident", "nunique"),
        AT1_core_median=("AT1_core_score", "median"),
        AT1_core_mean=("AT1_core_score", "mean"),
        IFN_core_median=("IFN_core_score", "median"),
        IFN_core_mean=("IFN_core_score", "mean"),
        Remodeling_core_median=("Remodeling_core_score", "median"),
        Remodeling_core_mean=("Remodeling_core_score", "mean"),
    ).reset_index()

    summary.to_csv(OUT / "sample_level_program_scores.csv", index=False)

    # Descriptive group summaries of sample-level medians.
    group_rows = []
    for diagnosis, sub in summary.groupby("Diagnosis", observed=True):
        for program in PROGRAMS:
            col = f"{program}_median"
            vals = sub[col].astype(float)
            group_rows.append({
                "Diagnosis": diagnosis,
                "program": program,
                "n_samples": int(vals.notna().sum()),
                "median_of_sample_medians": float(vals.median()),
                "mean_of_sample_medians": float(vals.mean()),
                "min_sample_median": float(vals.min()),
                "max_sample_median": float(vals.max()),
            })

    group_summary = pd.DataFrame(group_rows)
    group_summary.to_csv(OUT / "group_descriptive_summary.csv", index=False)

    # Plot sample-level medians; each dot represents one Sample_Name.
    for program in PROGRAMS:
        col = f"{program}_median"
        fig, ax = plt.subplots(figsize=(6.5, 4.5))

        groups = [
            summary.loc[summary.Diagnosis == "Control", col].dropna().to_numpy(),
            summary.loc[summary.Diagnosis == "IPF", col].dropna().to_numpy(),
        ]

        ax.boxplot(groups, tick_labels=["Control", "IPF"], showfliers=False)
        for x, values in enumerate(groups, start=1):
            jitter = np.linspace(-0.07, 0.07, len(values)) if len(values) > 1 else [0]
            ax.scatter(np.asarray([x] * len(values)) + jitter, values, zorder=3)

        ax.set_title(f"{program}: sample-level median scores")
        ax.set_ylabel("Median per-cell module score")
        ax.set_xlabel("Diagnosis")
        fig.tight_layout()
        fig.savefig(OUT / f"{program}_sample_medians.png", dpi=180)
        plt.close(fig)

    report = [
        "GSE135893 D21-K human epithelial program scoring",
        "=" * 58,
        f"Input: {INPUT.relative_to(ROOT)}",
        f"Selected epithelial cells: {work.n_obs}",
        f"Selected genes: {sum(map(len, PROGRAMS.values()))}",
        f"Sample counts: {counts}",
        "",
        "Normalization: total-count normalization to 10,000, followed by log1p.",
        "Scoring: Scanpy score_genes; ctrl_size=50, n_bins=25, random_state=42026.",
        "Primary comparison: Vanderbilt IPF versus Vanderbilt Control.",
        "Sample_Name is a provisional sample-level unit.",
        "No cell-level inferential testing was performed.",
        "Scores are transcriptional summaries, not direct measures of cell fate or pathway activity.",
        "",
        "[Sample-level scores]",
        summary.to_string(index=False),
        "",
        "[Descriptive group summary]",
        group_summary.to_string(index=False),
    ]
    REPORT.write_text("\n".join(report) + "\n", encoding="utf-8")

    print("\n".join(report[:12]))
    print("\nOutputs:")
    print(OUT)
    print(REPORT)

if __name__ == "__main__":
    main()

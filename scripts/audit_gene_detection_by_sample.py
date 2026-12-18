
from pathlib import Path
import pandas as pd
import numpy as np
import scanpy as sc
from scipy import sparse

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/processed/GSE141259_primary_raw.h5ad"
OUT = ROOT / "results/tables/gene_program_audit"

OUT.mkdir(parents=True, exist_ok=True)

PROGRAMS = {
    "AT1": [
        "Ager", "Pdpn", "Hopx", "Aqp5", "Cav1",
        "Clic5", "Emp2", "Igfbp2", "Rtkn2", "Gata6"
    ],
    "IFN": [
        "Isg15", "Ifit1", "Ifit3", "Mx2", "Stat1", "Irf7",
        "Ifit2", "Mx1", "Oas1a", "Oas1g", "Rsad2",
        "Usp18", "Stat2", "Ifitm3", "Bst2", "Gbp2", "Gbp3"
    ],
    "Maladaptive": [
        "Ctgf", "Itgb6", "Areg", "Hbegf", "Edn1", "Lgals3",
        "Mmp7", "Serpine1", "Timp1", "Fn1",
        "Cthrc1", "Il11", "Il11ra1"
    ],
}


def main():
    print("=== SAMPLE-LEVEL GENE DETECTION AUDIT ===")

    adata = sc.read_h5ad(INPUT)

    if "counts" not in adata.layers:
        raise RuntimeError("Raw counts layer is missing.")

    required = ["sample_id", "time_point", "cell_type", "meta_celltype"]
    missing = [x for x in required if x not in adata.obs.columns]

    if missing:
        raise RuntimeError(f"Missing observation columns: {missing}")

    # Use the shared ADI definition, consistent with D15.
    primary = adata.obs["cell_type"].astype(str).to_numpy() == "Krt8+ ADI"
    alternative = adata.obs["meta_celltype"].astype(str).to_numpy() == "Krt8 ADI"
    mask = primary & alternative

    obs = adata.obs.loc[mask, ["sample_id", "time_point"]].copy()
    X = adata.layers["counts"][mask]

    gene_index = {str(g): i for i, g in enumerate(adata.var_names)}

    records = []

    for sample_id, idx in obs.groupby("sample_id", sort=True, observed=True).groups.items():
        positions = obs.index.get_indexer(idx)
        sample_obs = obs.loc[idx]
        sample_X = X[positions]

        n_cells = len(positions)
        time_point = str(sample_obs["time_point"].iloc[0])

        for program, genes in PROGRAMS.items():
            for gene in genes:
                if gene not in gene_index:
                    continue

                values = sample_X[:, gene_index[gene]]

                if sparse.issparse(values):
                    detected = int((values > 0).sum())
                else:
                    detected = int(np.sum(np.asarray(values) > 0))

                records.append({
                    "program": program,
                    "gene": gene,
                    "sample_id": sample_id,
                    "time_point": time_point,
                    "n_ADI_cells": n_cells,
                    "detected_ADI_cells": detected,
                    "pct_detected": detected / n_cells * 100,
                })

    detail = pd.DataFrame(records)

    detail_path = OUT / "gene_detection_by_sample.csv"
    detail.to_csv(detail_path, index=False)

    summary = (
        detail.groupby(["program", "gene"], as_index=False)
        .agg(
            n_samples=("sample_id", "nunique"),
            samples_with_detection=(
                "detected_ADI_cells",
                lambda x: int((x > 0).sum())
            ),
            median_pct_detected=("pct_detected", "median"),
            min_pct_detected=("pct_detected", "min"),
            max_pct_detected=("pct_detected", "max"),
            total_ADI_cells=("n_ADI_cells", "sum"),
            total_detected_cells=("detected_ADI_cells", "sum"),
        )
    )

    summary["overall_pct_detected"] = (
        summary["total_detected_cells"] /
        summary["total_ADI_cells"] * 100
    )

    summary_path = OUT / "gene_detection_sample_summary.csv"
    summary.to_csv(summary_path, index=False)

    # Timepoint-level summary; keep sample counts visible.
    time_summary = (
        detail.groupby(["program", "gene", "time_point"], as_index=False)
        .agg(
            n_samples=("sample_id", "nunique"),
            n_ADI_cells=("n_ADI_cells", "sum"),
            detected_cells=("detected_ADI_cells", "sum"),
        )
    )

    time_summary["pct_detected"] = (
        time_summary["detected_cells"] /
        time_summary["n_ADI_cells"] * 100
    )

    time_path = OUT / "gene_detection_by_timepoint.csv"
    time_summary.to_csv(time_path, index=False)

    print(f"ADI cells analyzed: {int(mask.sum())}")
    print(f"Samples represented: {obs['sample_id'].nunique()}")
    print(f"Sample-level table: {detail_path}")
    print(f"Gene summary: {summary_path}")
    print(f"Timepoint summary: {time_path}")
    print("No filtering, normalization, or scoring performed.")
    print("SAMPLE-LEVEL AUDIT COMPLETED.")


if __name__ == "__main__":
    main()

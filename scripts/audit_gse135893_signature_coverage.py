from pathlib import Path
import pandas as pd
import numpy as np
import scanpy as sc

ROOT = Path(__file__).resolve().parents[1]
H5AD = ROOT / "data/processed/GSE135893_annotated_raw_counts.h5ad"
OUT = ROOT / "results/tables/GSE135893_signature_coverage"
REPORT = ROOT / "results/reports/GSE135893_signature_coverage.txt"

OUT.mkdir(parents=True, exist_ok=True)
REPORT.parent.mkdir(parents=True, exist_ok=True)

# Mouse-derived program definitions, expressed as human gene symbols.
PROGRAMS = {
    "AT1_core": [
        "AGER", "PDPN", "HOPX", "AQP5", "CAV1"
    ],
    "AT1_extended": [
        "CLIC5", "EMP2", "IGFBP2", "RTKN2", "GATA6"
    ],
    "IFN_core": [
        "ISG15", "IFIT1", "IFIT3", "MX2", "STAT1", "IRF7"
    ],
    "IFN_extended": [
        "IFIT2", "MX1", "OAS1A", "OAS1G", "RSAD2",
        "USP18", "STAT2", "IFITM3", "BST2", "GBP2", "GBP3"
    ],
    "Remodeling_core": [
        "CTGF", "ITGB6", "AREG", "HBEGF", "EDN1", "LGALS3"
    ],
    "Remodeling_extended": [
        "MMP7", "SERPINE1", "TIMP1", "FN1",
        "CTHRC1", "IL11", "IL11RA1"
    ],
}

# Explicit symbol/orthology caveats; these are not automatic equivalence claims.
CANDIDATES = {
    "CTGF": ["CTGF", "CCN2"],
    "IL11RA1": ["IL11RA1", "IL11RA"],
}

NOTES = {
    "OAS1A": "Mouse-associated symbol; do not assume one-to-one human orthology.",
    "OAS1G": "Mouse-associated symbol; do not assume one-to-one human orthology.",
    "CTGF": "Human CTGF may be represented by the approved symbol CCN2.",
}

def main():
    if not H5AD.exists():
        raise FileNotFoundError(H5AD)

    adata = sc.read_h5ad(H5AD, backed="r")

    required_obs = [
        "Sample_Name", "Diagnosis", "Sample_Source",
        "population", "celltype"
    ]
    missing = [c for c in required_obs if c not in adata.obs.columns]
    if missing:
        raise RuntimeError(f"Missing required obs columns: {missing}")

    # Normalize identifiers for matching only; original AnnData is not changed.
    var_names = pd.Index(adata.var_names.astype(str))
    upper_to_original = {}
    for name in var_names:
        upper_to_original.setdefault(name.upper(), name)

    gene_rows = []
    for program, genes in PROGRAMS.items():
        for requested in genes:
            candidates = CANDIDATES.get(requested, [requested])
            matched = next(
                (upper_to_original[x.upper()] for x in candidates
                 if x.upper() in upper_to_original),
                None
            )
            gene_rows.append({
                "program": program,
                "requested_gene": requested,
                "candidate_symbols": ";".join(candidates),
                "matched_var_name": matched if matched is not None else "",
                "present": matched is not None,
                "mapping_note": NOTES.get(requested, "")
            })

    coverage = pd.DataFrame(gene_rows)
    coverage.to_csv(OUT / "gene_symbol_coverage.csv", index=False)

    # Work only on annotated epithelial cells from Vanderbilt IPF/Control.
    obs = adata.obs[required_obs].copy()
    mask = (
        obs["population"].astype(str).eq("Epithelial")
        & obs["Sample_Source"].astype(str).eq("Vanderbilt")
        & obs["Diagnosis"].astype(str).isin(["IPF", "Control"])
    )
    selected_positions = np.flatnonzero(mask.to_numpy())
    selected_obs = obs.iloc[selected_positions].copy()

    if len(selected_positions) == 0:
        raise RuntimeError("No Vanderbilt IPF/Control epithelial cells found.")

    # Separate Transitional AT2 subset for a coverage audit only.
    trans_mask = selected_obs["celltype"].astype(str).eq("Transitional AT2")
    trans_positions = np.flatnonzero(trans_mask.to_numpy())

    # Backed AnnData may expose X as an on-disk CSRDataset.
    # Materialize it in memory before sparse slicing.
    matrix = adata.X
    if hasattr(matrix, "to_memory"):
        matrix = matrix.to_memory()

    if not hasattr(matrix, "tocsr"):
        raise RuntimeError(
            f"Expected a SciPy-compatible sparse matrix; got {type(matrix)}"
        )

    matrix = matrix.tocsr()

    # Build per-gene cell detection and sample coverage.
    detection_rows = []
    sample_rows = []

    for row in coverage.itertuples(index=False):
        if not row.present:
            continue

        gene_idx = var_names.get_loc(row.matched_var_name)
        selected_counts = matrix[selected_positions, gene_idx]
        detected = np.asarray(selected_counts.toarray()).ravel() > 0

        for diagnosis in ["IPF", "Control"]:
            dmask = selected_obs["Diagnosis"].astype(str).to_numpy() == diagnosis
            n_cells = int(dmask.sum())
            n_detected = int(detected[dmask].sum())

            detection_rows.append({
                "program": row.program,
                "requested_gene": row.requested_gene,
                "matched_var_name": row.matched_var_name,
                "diagnosis": diagnosis,
                "cell_group": "all_epithelial_Vanderbilt",
                "cells_total": n_cells,
                "cells_detected": n_detected,
                "fraction_cells_detected": (
                    n_detected / n_cells if n_cells else np.nan
                )
            })

            # Sample-level detection: number of samples with >=1 detected cell.
            sample_ids = selected_obs.loc[dmask, "Sample_Name"].astype(str)
            per_sample = (
                pd.DataFrame({
                    "Sample_Name": sample_ids.to_numpy(),
                    "detected": detected[dmask]
                })
                .groupby("Sample_Name", observed=True)["detected"]
                .agg(["sum", "count"])
                .reset_index()
            )
            for s in per_sample.itertuples(index=False):
                sample_rows.append({
                    "program": row.program,
                    "requested_gene": row.requested_gene,
                    "diagnosis": diagnosis,
                    "Sample_Name": s.Sample_Name,
                    "cells_total": int(s.count),
                    "cells_detected": int(s.sum),
                    "gene_detected_in_sample": bool(s.sum > 0)
                })

        # Transitional AT2: report descriptive detection only.
        if len(trans_positions):
            trans_global_positions = selected_positions[trans_positions]
            trans_obs = selected_obs.iloc[trans_positions]
            trans_counts = matrix[trans_global_positions, gene_idx]
            trans_detected = np.asarray(trans_counts.toarray()).ravel() > 0

            for diagnosis in ["IPF", "Control"]:
                dmask = trans_obs["Diagnosis"].astype(str).to_numpy() == diagnosis
                n_cells = int(dmask.sum())
                n_detected = int(trans_detected[dmask].sum())
                detection_rows.append({
                    "program": row.program,
                    "requested_gene": row.requested_gene,
                    "matched_var_name": row.matched_var_name,
                    "diagnosis": diagnosis,
                    "cell_group": "Transitional_AT2",
                    "cells_total": n_cells,
                    "cells_detected": n_detected,
                    "fraction_cells_detected": (
                        n_detected / n_cells if n_cells else np.nan
                    )
                })

    detection = pd.DataFrame(detection_rows)
    samples = pd.DataFrame(sample_rows)

    detection.to_csv(OUT / "gene_detection_by_group.csv", index=False)
    samples.to_csv(OUT / "gene_detection_by_sample.csv", index=False)

    # Summarize gene detection across provisional sample-level units.
    if not samples.empty:
        samples["fraction_cells_detected"] = (
            samples["cells_detected"] / samples["cells_total"]
        )

        sample_summary = (
            samples.groupby(
                ["program", "requested_gene", "diagnosis"],
                observed=True
            )
            .agg(
                samples_total=("Sample_Name", "nunique"),
                samples_with_detection=("gene_detected_in_sample", "sum"),
                median_sample_detection_fraction=(
                    "fraction_cells_detected", "median"
                ),
                min_sample_detection_fraction=(
                    "fraction_cells_detected", "min"
                ),
                max_sample_detection_fraction=(
                    "fraction_cells_detected", "max"
                ),
            )
            .reset_index()
        )
        sample_summary.to_csv(
            OUT / "gene_detection_sample_summary.csv", index=False
        )

    # Program-level summary: genes present in the matrix and detectable
    # in at least one cell in each diagnosis/group.
    summaries = []
    for (program, diagnosis, cell_group), group in detection.groupby(
        ["program", "diagnosis", "cell_group"], observed=True
    ):
        summaries.append({
            "program": program,
            "diagnosis": diagnosis,
            "cell_group": cell_group,
            "genes_in_signature": int(
                coverage.loc[coverage.program.eq(program), "requested_gene"].nunique()
            ),
            "genes_present_in_matrix": int(
                coverage.loc[
                    coverage.program.eq(program) & coverage.present,
                    "requested_gene"
                ].nunique()
            ),
            "genes_detected_in_cells": int(
                group.loc[group.cells_detected > 0, "requested_gene"].nunique()
            ),
        })

    summary = pd.DataFrame(summaries)
    summary.to_csv(OUT / "program_coverage_summary.csv", index=False)

    lines = [
        "GSE135893 signature coverage audit",
        "=" * 48,
        f"AnnData shape: {adata.shape}",
        f"Vanderbilt IPF/Control epithelial cells: {len(selected_positions)}",
        f"Transitional AT2 cells in selected subset: {len(trans_positions)}",
        "",
        "[Gene symbol coverage]",
        coverage.to_string(index=False),
        "",
        "[Program coverage summary]",
        summary.to_string(index=False),
        "",
        "Raw counts were used for detection (count > 0).",
        "No normalization, scoring, filtering, or statistical testing was performed.",
        "Symbol matching is not proof of orthology or functional equivalence.",
        "OAS1A/OAS1G were not automatically mapped to human OAS1.",
        "Transitional AT2 results are descriptive and subject to sample imbalance.",
    ]
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("\n".join(lines[:7]))
    print("\nOutputs:")
    print(OUT)
    print(REPORT)

    adata.file.close()

if __name__ == "__main__":
    main()

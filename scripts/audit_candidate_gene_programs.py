
from pathlib import Path
import csv
import numpy as np
import scanpy as sc
from scipy import sparse

ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "data/processed/GSE141259_primary_raw.h5ad"
OUT = ROOT / "results/tables/gene_program_audit"
REPORT = ROOT / "results/reports/gene_program_availability_report.txt"

OUT.mkdir(parents=True, exist_ok=True)
REPORT.parent.mkdir(parents=True, exist_ok=True)

# Candidate signatures: preliminary, literature-informed.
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

EXCLUDED_IDENTITY_GENES = [
    "Krt8", "Krt18", "Krt19", "Cldn4", "Sprr1a"
]


def get_group_masks(adata):
    obs = adata.obs

    primary = (
        obs["cell_type"].astype(str).to_numpy() == "Krt8+ ADI"
    )

    alternative = (
        obs["meta_celltype"].astype(str).to_numpy() == "Krt8 ADI"
    )

    shared = primary & alternative
    alternative_only = alternative & ~primary
    non_adi = ~primary & ~alternative

    return {
        "ADI_primary_shared": shared,
        "ADI_alternative_only": alternative_only,
        "non_ADI_by_both": non_adi,
        "ADI_primary_all": primary,
        "ADI_alternative_all": alternative,
    }


def detection_statistics(matrix, mask):
    subset = matrix[mask]

    n_cells = int(mask.sum())

    if n_cells == 0:
        return None, None, 0

    if sparse.issparse(subset):
        detected = np.asarray((subset > 0).sum(axis=0)).ravel()
        total = np.asarray(subset.sum(axis=0)).ravel()
    else:
        detected = np.sum(subset > 0, axis=0)
        total = np.sum(subset, axis=0)

    pct = detected / n_cells * 100
    mean_counts = total / n_cells

    return pct, mean_counts, n_cells


def main():
    print("=== CANDIDATE GENE PROGRAM AUDIT ===")
    print(f"Input: {INPUT}")

    if not INPUT.exists():
        raise FileNotFoundError(INPUT)

    adata = sc.read_h5ad(INPUT)

    if "counts" not in adata.layers:
        raise RuntimeError("Required raw counts layer is missing.")

    if "cell_type" not in adata.obs:
        raise RuntimeError("cell_type annotation is missing.")

    if "meta_celltype" not in adata.obs:
        raise RuntimeError("meta_celltype annotation is missing.")

    X = adata.layers["counts"]

    if X.shape != adata.shape:
        raise RuntimeError("Counts layer shape does not match AnnData.")

    if not adata.var_names.is_unique:
        raise RuntimeError("Gene names are not unique.")

    gene_to_index = {
        str(gene): i
        for i, gene in enumerate(adata.var_names)
    }

    masks = get_group_masks(adata)

    print(f"Cells: {adata.n_obs}")
    print(f"Genes: {adata.n_vars}")

    for group, mask in masks.items():
        print(f"{group}: {int(mask.sum())} cells")

    rows = []
    report_lines = [
        "CANDIDATE GENE PROGRAM AVAILABILITY AUDIT",
        "=" * 65,
        "",
        f"AnnData shape: {adata.n_obs} x {adata.n_vars}",
        "Expression source: layers['counts']",
        "Expression scale: raw integer counts",
        "No normalization or filtering performed.",
        "",
    ]

    all_genes = []

    for program, tiers in PROGRAMS.items():
        for tier, genes in tiers.items():
            for gene in genes:
                all_genes.append((program, tier, gene))

    for program, tier, gene in all_genes:
        if gene in EXCLUDED_IDENTITY_GENES:
            raise RuntimeError(
                f"ADI identity gene incorrectly included: {gene}"
            )

        if gene not in gene_to_index:
            rows.append({
                "program": program,
                "tier": tier,
                "gene": gene,
                "present_in_matrix": False,
                "group": "",
                "n_cells": "",
                "detected_cells": "",
                "pct_detected": "",
                "mean_raw_counts_per_cell": "",
            })
            continue

        gene_idx = gene_to_index[gene]
        gene_vector = X[:, gene_idx]

        for group, mask in masks.items():
            n_cells = int(mask.sum())

            if n_cells == 0:
                continue

            subset = gene_vector[mask]

            if sparse.issparse(subset):
                values = np.asarray(subset.toarray()).ravel()
            else:
                values = np.asarray(subset).ravel()

            detected = int(np.sum(values > 0))
            pct = detected / n_cells * 100
            mean_counts = float(np.mean(values))

            rows.append({
                "program": program,
                "tier": tier,
                "gene": gene,
                "present_in_matrix": True,
                "group": group,
                "n_cells": n_cells,
                "detected_cells": detected,
                "pct_detected": round(pct, 4),
                "mean_raw_counts_per_cell": round(mean_counts, 6),
            })

    output_csv = OUT / "candidate_gene_availability.csv"

    columns = [
        "program", "tier", "gene", "present_in_matrix",
        "group", "n_cells", "detected_cells",
        "pct_detected", "mean_raw_counts_per_cell",
    ]

    with output_csv.open(
        "w", encoding="utf-8-sig", newline=""
    ) as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)

    report_lines.append("PROGRAM GENE INVENTORY")

    for program, tiers in PROGRAMS.items():
        report_lines.extend(["", program, "-" * 55])

        for tier, genes in tiers.items():
            present = [g for g in genes if g in gene_to_index]
            missing = [g for g in genes if g not in gene_to_index]

            report_lines.append(
                f"{tier}: {len(present)}/{len(genes)} present"
            )
            report_lines.append(
                "Present: " + (", ".join(present) or "None")
            )
            report_lines.append(
                "Missing: " + (", ".join(missing) or "None")
            )

    report_lines.extend([
        "",
        "IMPORTANT INTERPRETATION",
        "-" * 55,
        "Detection percentages and mean raw counts are descriptive.",
        "Mean raw counts are affected by sequencing depth.",
        "No normalized expression, module scores, or statistical tests",
        "were calculated in this audit.",
        "",
        "ADI identity genes were excluded from the three candidate",
        "programs to avoid circularity with the cell annotation.",
        "",
        f"Detailed CSV: {output_csv}",
    ])

    REPORT.write_text("\n".join(report_lines), encoding="utf-8")

    print(f"CSV: {output_csv}")
    print(f"Report: {REPORT}")
    print("GENE PROGRAM AUDIT COMPLETED.")


if __name__ == "__main__":
    main()

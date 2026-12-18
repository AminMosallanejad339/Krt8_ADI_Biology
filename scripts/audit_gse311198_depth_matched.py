from pathlib import Path
import numpy as np
import pandas as pd
import scanpy as sc

ROOT = Path(__file__).resolve().parents[1]
H5 = ROOT / "data/raw/GSE311198/extracted/GSM9320915_filtered_feature_bc_matrix.h5"
OUT = ROOT / "results/tables/GSE311198_depth_matched"
REPORT = ROOT / "results/reports/GSE311198_depth_matched_audit.txt"

TARGET = 2000
N_REPEATS = 20
SEED = 42026

GENES = [
    "Sprr1a", "Krt8", "Krt18", "Krt19", "Cldn4",
    "Ager", "Pdpn", "Hopx", "Aqp5", "Cav1",
    "Isg15", "Ifit1", "Ifit3", "Stat1", "Irf7",
    "Itgb6", "Areg", "Hbegf", "Edn1", "Lgals3",
    "Mmp7", "Serpine1", "Timp1", "Fn1", "Cthrc1", "Il11"
]

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)

    adata = sc.read_10x_h5(H5, gex_only=True)
    X = adata.X.tocsr()
    X.data = np.rint(X.data).astype(np.int64)

    genes = pd.Index(adata.var_names.astype(str))
    gene_idx = {}

    for gene in ["EGFP"] + GENES:
        matches = np.flatnonzero(
            genes.str.lower().to_numpy() == gene.lower()
        )
        if len(matches) == 1:
            gene_idx[gene] = int(matches[0])

    if "EGFP" not in gene_idx:
        raise RuntimeError("EGFP feature not found.")

    totals = np.asarray(X.sum(axis=1)).ravel()
    egfp_counts = np.asarray(X[:, gene_idx["EGFP"]].toarray()).ravel()
    egfp_positive = egfp_counts > 0

    # Restrict to cells with enough counts for equal-depth comparison.
    eligible = totals >= TARGET
    keep = np.flatnonzero(eligible)

    group = egfp_positive[keep]
    retained_totals = totals[keep]

    n_pos = int(group.sum())
    n_neg = int((~group).sum())

    if n_pos < 10 or n_neg < 10:
        raise RuntimeError(
            f"Too few eligible cells: EGFP+={n_pos}, EGFP-={n_neg}"
        )

    rng = np.random.default_rng(SEED)
    records = []

    for repeat in range(N_REPEATS):
        detected = {}

        for gene, j in gene_idx.items():
            detected[gene] = np.zeros(len(keep), dtype=bool)

        for local_i, original_i in enumerate(keep):
            row = X.getrow(original_i)
            total = int(totals[original_i])
            probability = min(1.0, TARGET / total)

            # Binomial thinning of each observed count.
            sampled = rng.binomial(
                row.data.astype(np.int64),
                probability
            )

            indices = row.indices
            positive_indices = indices[sampled > 0]

            for gene, j in gene_idx.items():
                detected[gene][local_i] = j in positive_indices

        for gene in GENES:
            if gene not in detected:
                continue

            values = detected[gene]

            records.append({
                "repeat": repeat + 1,
                "gene": gene,
                "EGFP_positive_n": n_pos,
                "EGFP_negative_n": n_neg,
                "EGFP_positive_detection_rate": values[group].mean(),
                "EGFP_negative_detection_rate": values[~group].mean(),
                "detection_rate_difference": (
                    values[group].mean() - values[~group].mean()
                )
            })

    results = pd.DataFrame(records)
    results.to_csv(OUT / "depth_matched_detection_by_repeat.csv", index=False)

    summary = (
        results.groupby("gene")
        .agg(
            EGFP_positive_mean=("EGFP_positive_detection_rate", "mean"),
            EGFP_positive_sd=("EGFP_positive_detection_rate", "std"),
            EGFP_negative_mean=("EGFP_negative_detection_rate", "mean"),
            EGFP_negative_sd=("EGFP_negative_detection_rate", "std"),
            difference_mean=("detection_rate_difference", "mean"),
            difference_sd=("detection_rate_difference", "std")
        )
        .reset_index()
    )

    summary.to_csv(OUT / "depth_matched_detection_summary.csv", index=False)

    retention = pd.DataFrame([
        {
            "group": "EGFP_positive",
            "original_n": int(egfp_positive.sum()),
            "eligible_n": n_pos,
            "retained_fraction": n_pos / int(egfp_positive.sum())
        },
        {
            "group": "EGFP_negative",
            "original_n": int((~egfp_positive).sum()),
            "eligible_n": n_neg,
            "retained_fraction": n_neg / int((~egfp_positive).sum())
        }
    ])
    retention.to_csv(OUT / "cell_retention_summary.csv", index=False)

    lines = [
        "GSE311198 DEPTH-MATCHED AUDIT",
        "=" * 65,
        f"Original cells: {adata.n_obs:,}",
        f"Target counts per cell: {TARGET:,}",
        f"Eligible cells: {len(keep):,}",
        f"EGFP-positive eligible cells: {n_pos:,}",
        f"EGFP-negative eligible cells: {n_neg:,}",
        f"Repeats: {N_REPEATS}",
        f"Random seed: {SEED}",
        "",
        "CELL RETENTION:",
        retention.to_string(index=False),
        "",
        "DEPTH-MATCHED GENE DETECTION SUMMARY:",
        summary.to_string(index=False),
        "",
        "INTERPRETATION:",
        "- Positive differences indicate higher detection in EGFP-positive cells.",
        "- Negative differences indicate higher detection in EGFP-negative cells.",
        "- Values are averaged across repeated stochastic downsampling.",
        "- This is a technical depth-sensitivity analysis, not biological replication.",
        "- Restriction to cells with >=2,000 original counts changes the analyzed population.",
        "- EGFP positivity remains an operational reporter definition.",
        "- No normalization, module scoring, integration, or inferential testing performed."
    ]

    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print(f"\nReport: {REPORT}")
    print("D20-C COMPLETED.")

if __name__ == "__main__":
    main()

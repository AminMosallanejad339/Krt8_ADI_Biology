from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

entries = {
    "docs/decision_log.md": """
## D20-C — GSE311198 depth-matched audit

- Completed a 20-repeat stochastic count-thinning audit at a target of 2,000 counts per cell (seed 42026).
- Of 11,846 cells, 6,510 met the original-count eligibility threshold.
- Retention was asymmetric: 333/369 EGFP-positive cells (90.2%) and 6,177/11,477 EGFP-negative cells (53.8%).
- Several ADI-context genes (Krt8, Krt18, Krt19, Cldn4) and selected AT1/remodeling-associated genes remained more frequently detected in EGFP-positive cells after depth matching.
- The pattern was not uniform: Cav1, Hopx, Irf7 and Stat1 showed higher detection in EGFP-negative cells.
- Sprr1a detection remained uncommon. Original EGFP/Sprr1a overlap was limited.
- Decision: retain GSE311198 as a reporter-associated supporting/enrichment dataset only. EGFP positivity is not equivalent to ADI identity or independent validation.
- The >=2,000-count restriction changes the analyzed population and has asymmetric group retention. Results are technical and descriptive, not biological-replicate-level inference.
""",
    "docs/methods.md": """
## D20-C — GSE311198 depth-matching method

- Input: filtered 10x count matrix from GSM9320915.
- Cells with fewer than 2,000 original total counts were excluded from this technical sensitivity analysis.
- Eligible cells were stochastically thinned to a target of 2,000 counts per cell using binomial count thinning.
- Downsampling was repeated 20 times with random seed 42026.
- Gene detection was summarized separately for EGFP-positive and EGFP-negative cells across repeats.
- This procedure is depth matching, not normalization, integration, module scoring, or differential-expression testing.
- Group retention was reported because eligibility differed between EGFP-positive and EGFP-negative cells.
""",
    "docs/analysis_plan.md": """
## D20-C — Interpretation and analysis-plan update

- Use depth-matched results only to assess whether selected gene-detection differences are robust to sequencing-depth differences in the eligible subset.
- Do not interpret repeated downsampling runs as biological replicates.
- Do not infer ADI identity from EGFP positivity alone.
- Do not make inferential claims from this single GSM/BioSample dataset.
- Preserve GSE311198 as a supporting reporter-associated dataset, with caveats about limited EGFP/Sprr1a overlap, asymmetric cell retention, and unresolved biological replication.
- Do not use this dataset as independent validation of GSE141259 temporal or gene-program findings.
"""
}

for relative_path, section in entries.items():
    path = ROOT / relative_path

    if not path.exists():
        raise FileNotFoundError(f"Required documentation file not found: {path}")

    marker = "D20-C —"
    existing = path.read_text(encoding="utf-8")

    if marker in existing:
        print(f"SKIPPED (already recorded): {relative_path}")
        continue

    with path.open("a", encoding="utf-8") as handle:
        handle.write("\n" + section.strip() + "\n")

    print(f"UPDATED: {relative_path}")

print("\nD20-C documentation update finished.")

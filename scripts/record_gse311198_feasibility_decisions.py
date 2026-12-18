from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

entries = {
    "docs/decision_log.md": """
## D20-D — Final GSE311198 feasibility decision

- The GSE311198 feasibility audit is complete.
- Dataset: GSE311198; GSM9320915; BioSample SAMN53380801; SRA experiment SRX31216095.
- Available matrix: 11,846 cells and 19,071 features, GRCm39.
- Only one GSM/BioSample/SRA experiment was identified in the audited GEO records. Animal-level replicate count, pooling structure, and biological independence remain unresolved.
- EGFP-positive cells: 369; Sprr1a-positive cells: 30; double-positive cells: 7.
- EGFP positivity is not equivalent to ADI identity. EGFP-negative status does not establish non-ADI identity.
- Depth matching at 2,000 counts retained 333/369 EGFP-positive and 6,177/11,477 EGFP-negative cells, demonstrating asymmetric eligibility.
- Final decision: retain GSE311198 as a supporting/exploratory reporter-associated dataset only.
- Do not use it as an independent validation cohort or for confirmatory biological-replicate-level inference.
- GSE141259 remains the primary discovery dataset.
""",
    "docs/methods.md": """
## D20-D — GSE311198 feasibility and methodological limitations

- Audited the GEO series, GSM, BioSample, SRA experiment, and filtered 10x matrix.
- Evaluated EGFP, Sprr1a, and selected ADI-context marker detection at the cell level.
- Performed a technical depth-sensitivity analysis using stochastic count thinning to 2,000 counts per eligible cell, repeated 20 times.
- Reported eligibility and retention separately for EGFP-positive and EGFP-negative cells.
- No biological-replicate-level differential expression, inferential testing, integration, or independent validation was performed.
- Animal-level replication and pooling structure remain unresolved.
- The dataset is retained as supporting reporter-associated evidence only.
""",
    "docs/analysis_plan.md": """
## D20-D — Final role of GSE311198 in the analysis plan

- GSE141259 remains the primary high-resolution discovery dataset.
- GSE311198 is a supporting/exploratory reporter-associated dataset, not an orthogonal validation cohort.
- Permitted use: descriptive cell-level reporter and marker detection, plus technical depth-sensitivity assessment.
- Prohibited interpretation: EGFP-positive equals ADI; EGFP-negative equals non-ADI; reporter-positive cells represent all Krt8-positive ADI cells.
- Do not perform confirmatory biological-replicate-level inference without verified independent replicate structure.
- Do not claim independent validation of GSE141259 temporal patterns or gene-program co-organization.
- GSE135893 remains the planned human IPF dataset for a separate cross-species conservation assessment; conservation must not be interpreted as cell identity or fate equivalence.
"""
}

for relative_path, section in entries.items():
    path = ROOT / relative_path

    if not path.exists():
        raise FileNotFoundError(f"Missing documentation file: {path}")

    existing = path.read_text(encoding="utf-8")

    if "D20-D —" in existing:
        print(f"SKIPPED (already recorded): {relative_path}")
        continue

    with path.open("a", encoding="utf-8") as handle:
        handle.write("\n" + section.strip() + "\n")

    print(f"UPDATED: {relative_path}")

print("\nD20-D documentation update finished.")


from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

updates = {
    "decision_log.md": """
### D09 — QC distribution audit and conservative filtering decision

- The primary raw AnnData object passed independent verification.
- Descriptive QC distributions were reviewed across 32,559 cells, 24,051 genes, 32 samples and 14 cell annotations.
- Overall median raw total counts: 1,238; median detected genes: 645; median mitochondrial percentage: 0.858%.
- Overall 99th percentile mitochondrial percentage: approximately 4.15%; maximum: approximately 9.84%.
- QC metrics vary substantially between samples. These differences are not, by themselves, evidence of poor-quality samples.
- The primary Krt8+ ADI annotation contains 2,388 cells. ADI counts are very low in D36-E1 (10), D36-E2 (4), D54-E2 (3), NC-E1 (1), and NC-E2 (2); D28-E contains no primary-annotated ADI cells.
- D10-E1 was not excluded based on lower library-size and detected-gene summaries because these observations alone do not establish poor quality.
- No cells were filtered and no QC thresholds were adopted. Global P01/P99 flags remain descriptive only.
- Any future filtering proposal must be evaluated for sample-specific effects and potential selective loss of ADI states.
""",
    "methods.md": """
### QC distribution assessment

QC distributions were summarized using raw-derived total counts, detected genes, and mitochondrial percentage. Summaries were examined globally, by sample, by cell annotation, and for the primary Krt8+ ADI population.

The primary ADI annotation was defined as `cell_type == "Krt8+ ADI"`. The distribution audit identified substantial between-sample variation in counts and detected genes. Such variation was not interpreted as evidence of poor quality without additional supporting evidence.

No filtering, normalization, or threshold-based cell exclusion was performed during this audit. Global first- and 99th-percentile flags were used descriptively only. Samples with very low ADI cell numbers were retained in the dataset but identified as limited for ADI-level inference.
""",
    "analysis_plan.md": """
### QC distribution audit — completed

- Reviewed global QC distributions and sample-level summaries.
- Reviewed ADI-specific QC summaries by sample.
- Identified samples with very low ADI representation, including D36-E1, D36-E2, D54-E2, NC-E1 and NC-E2.
- Confirmed that D28-E has no cells under the primary Krt8+ ADI annotation.
- No QC filtering thresholds have been selected or applied.
- Next: perform an ADI-focused cell-level QC sensitivity assessment and evaluate the impact of candidate QC rules before any filtering decision.
"""
}

for filename, addition in updates.items():
    path = DOCS / filename
    if not path.exists():
        raise FileNotFoundError(f"Required document not found: {path}")

    marker = {
        "decision_log.md": "### D09 — QC distribution audit and conservative filtering decision",
        "methods.md": "### QC distribution assessment",
        "analysis_plan.md": "### QC distribution audit — completed",
    }[filename]

    current = path.read_text(encoding="utf-8")
    if marker in current:
        print(f"ALREADY RECORDED: {filename}")
        continue

    with path.open("a", encoding="utf-8") as f:
        f.write("\n\n" + addition.strip() + "\n")

    print(f"UPDATED: {filename}")

print("Documentation update complete.")

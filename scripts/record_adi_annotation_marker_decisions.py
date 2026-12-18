
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

updates = {
    "decision_log.md": """
## D11-D12 — ADI QC-flag and annotation/marker sensitivity assessment

### QC flag inspection (D11)
- The primary ADI population contains 2,388 cells.
- Twenty-five cells had one QC flag and one cell had two flags, giving 26 uniquely flagged cells under the inspected criteria.
- Flag criteria included low raw counts, low detected genes, and elevated mitochondrial fraction.
- The annotation comparison identified 29 alternative-only cells. The earlier apparent result that 0/29 were QC-flagged is not interpretable: the QC flag table was restricted to primary ADI cells and did not include these 29 cells.
- No cells were removed and no QC threshold was adopted.

### Annotation sensitivity and marker inspection (D12)
- Primary annotation: `cell_type == "Krt8+ ADI"` (2,388 cells).
- Alternative annotation: `meta_celltype == "Krt8 ADI"` (2,417 cells).
- The alternative definition adds 29 cells not included in the primary definition.
- Original labels of the 29 alternative-only cells: 25 AT2 activated, 3 Club activated, and 1 MHC-II+ Club.
- All 15 genes in the inspected ADI-associated, AT2, Club, and MHC-II marker panels were available in the raw-count matrix.
- In the alternative-only group, detection frequencies were lower for the inspected ADI-associated markers than in the shared ADI group: Krt8 31.0%, Krt18 48.3%, Krt19 13.8%, Cldn4 13.8%, and Sprr1a 10.3%.
- AT2 markers were detected in a subset of alternative-only cells, including Sftpc in 37.9% and Sftpb in 48.3%.
- These descriptive findings are consistent with the original AT2-activated labels of most alternative-only cells, but do not establish cell identity or developmental fate.

### Decisions
- Retain `cell_type == "Krt8+ ADI"` as the primary operational ADI annotation.
- Retain the 29 alternative-only cells as an annotation-sensitivity group; do not merge them into the primary ADI population.
- Do not interpret raw mean counts as normalized expression differences.
- Do not remove cells or introduce QC thresholds based on this assessment.
""",

    "methods.md": """
## ADI annotation and marker sensitivity assessment

The primary ADI population was defined using the supplied `cell_type` annotation (`Krt8+ ADI`). An alternative annotation was defined using `meta_celltype` (`Krt8 ADI`) and examined separately. The primary set contained 2,388 cells; the alternative set contained 2,417 cells, including 29 alternative-only cells.

The 29 alternative-only cells were inspected by their original cell-type labels and by descriptive detection of predefined marker panels. Their original labels were 25 AT2 activated, 3 Club activated, and 1 MHC-II+ Club. All inspected genes were present in the raw-count matrix.

Marker detection was calculated from the unnormalized integer counts layer. For each gene and annotation group, the assessment reported the number and percentage of cells with nonzero counts, alongside descriptive raw-count summaries. Raw-count means were not interpreted as normalized expression or as direct evidence of differential expression because library size and sequencing depth can affect these values.

The alternative-only group showed lower detection frequencies for the inspected ADI-associated markers than the shared ADI group, while a subset showed AT2-marker detection. These results support retaining the supplied primary annotation and treating the alternative-only cells as a sensitivity group. They do not establish lineage, transition, or cell fate.

The QC-flag table used in the primary ADI analysis did not contain the alternative-only cells. Therefore, its absence of records for those cells cannot be interpreted as evidence that they passed QC. No cells were filtered and no QC thresholds were adopted in this assessment.
""",

    "analysis_plan.md": """
## Completed: ADI annotation and marker sensitivity assessment

- Inspected QC flag reasons and overlaps in the primary ADI population.
- Compared primary and alternative supplied ADI annotations.
- Inspected the original labels and sample distribution of the 29 alternative-only cells.
- Confirmed availability of the 15 genes in the predefined ADI-associated, AT2, Club, and MHC-II marker panels.
- Compared descriptive marker detection frequencies using raw counts.

### Analysis decisions
- Use `cell_type == "Krt8+ ADI"` as the primary ADI definition.
- Keep the 29 alternative-only cells separate for annotation-sensitivity analyses.
- Do not interpret raw-count means as normalized expression.
- Do not infer cell fate or lineage from these marker summaries.
- No cell filtering or QC threshold was applied.

### Next steps
1. Verify the biological meaning of sample identifiers and whether samples represent independent biological replicates.
2. Establish the experimental condition and time-point metadata from the source study documentation.
3. Define normalized expression and gene-program scoring procedures before comparing transcriptional programs.
4. Evaluate sample-level feasibility before conducting inferential temporal comparisons or pseudobulk analyses.
"""
}

for filename, section in updates.items():
    path = DOCS / filename
    if not path.exists():
        raise FileNotFoundError(f"Required documentation file not found: {path}")

    content = path.read_text(encoding="utf-8")
    marker = section.strip().splitlines()[0]

    if marker in content:
        print(f"SKIPPED (already recorded): {filename}")
        continue

    with path.open("a", encoding="utf-8") as f:
        f.write("\n\n" + section.strip() + "\n")

    print(f"UPDATED: {filename}")

print("\nDocumentation update complete.")

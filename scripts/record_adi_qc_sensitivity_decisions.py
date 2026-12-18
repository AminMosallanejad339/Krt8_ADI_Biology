
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

updates = {
    "decision_log.md": """
## D10 — ADI-focused QC sensitivity assessment

The primary ADI population (`cell_type == "Krt8+ ADI"`) contains 2,388 cells.

Exploratory QC scenarios were evaluated without modifying or filtering the
primary AnnData object.

Overall results:
- Counts <300: 0 cells flagged.
- Counts <500: 12 cells flagged (0.50%).
- Detected genes <250: 0 cells flagged.
- Detected genes <300: 2 cells flagged (0.08%).
- Mitochondrial fraction >5%: 13 cells flagged (0.54%).
- Mitochondrial fraction >10%: 0 cells flagged.
- Combined conservative scenario: 13 cells flagged (0.54%).
- Combined moderate scenario: 26 cells flagged (1.09%).

The conservative scenario flags the same 13 cells as the >5% mitochondrial
scenario because neither of its lower-count nor lower-gene criteria flags
any additional cells.

The moderate scenario has a disproportionate relative impact on some
low-cell-count samples:
- D2-E2: 8/48 cells (16.7%).
- D36-E1: 2/10 cells (20.0%).
- D36-E2: 1/4 cells (25.0%).
- D54-E2: 2/3 cells (66.7%).

Decision:
- No QC threshold is adopted as a final filtering rule at this stage.
- No cells are removed from the primary AnnData object.
- The conservative and moderate scenarios remain exploratory sensitivity
  analyses only.
- Sample-level ADI availability must be considered in downstream analyses.
- Very low ADI counts at late time points limit inferential interpretation.

These flags are operational QC indicators and do not establish that a cell
is biologically invalid or technically unusable.
""",
    "methods.md": """
## ADI-focused QC sensitivity assessment

QC sensitivity was evaluated within the primary ADI annotation
(`cell_type == "Krt8+ ADI"`; 2,388 cells).

Exploratory criteria included lower raw-count thresholds (<300 and <500),
lower detected-gene thresholds (<250 and <300), and upper mitochondrial
fractions (>5% and >10%). Two combined scenarios were also evaluated:
a conservative combination (<300 counts, <250 genes, or >5% mitochondrial
fraction) and a moderate combination (<500 counts, <300 genes, or >5%
mitochondrial fraction).

The conservative scenario flagged 13 cells (0.54%), all accounted for by
the mitochondrial fraction criterion. The moderate scenario flagged 26
cells (1.09%). These criteria were used only to quantify sensitivity to
candidate QC rules; they were not applied to the primary dataset.

The moderate scenario disproportionately affected samples with very few
ADI cells, including D36-E1, D36-E2, and D54-E2. Consequently, global
flagging percentages alone are insufficient to assess the impact of a
candidate QC rule. Per-sample retention must also be considered.

No final QC threshold has been selected, and no cells have been filtered.
The original raw-count AnnData object remains unchanged.
""",
    "analysis_plan.md": """
## ADI-focused QC sensitivity assessment — completed

An exploratory sensitivity assessment was completed for the 2,388 cells
in the primary ADI annotation.

The conservative combined scenario flagged 13 cells (0.54%); the moderate
combined scenario flagged 26 cells (1.09%). The moderate scenario had a
disproportionate effect on low-cell-count samples, notably D36-E1,
D36-E2, and D54-E2.

No final filtering threshold was selected and no cells were removed.

### Next steps

1. Inspect the identities and individual QC metrics of flagged cells.
2. Examine overlap among the individual scenario flags.
3. Compare primary and alternative ADI annotations as a separate
   annotation-sensitivity assessment.
4. Preserve sample-level cell counts and biological-replicate limitations
   in all downstream analyses.
"""
}

for filename, content in updates.items():
    path = DOCS / filename

    if not path.exists():
        raise FileNotFoundError(f"Required documentation file missing: {path}")

    marker = "D10 — ADI-focused QC sensitivity assessment"

    if filename == "decision_log.md":
        if marker in path.read_text(encoding="utf-8"):
            print(f"SKIPPED (already recorded): {filename}")
            continue
    else:
        section_marker = "## ADI-focused QC sensitivity assessment"
        if section_marker in path.read_text(encoding="utf-8"):
            print(f"SKIPPED (already recorded): {filename}")
            continue

    with path.open("a", encoding="utf-8") as f:
        f.write("\n\n" + content.strip() + "\n")

    print(f"UPDATED: {filename}")

print("\nDocumentation update complete.")

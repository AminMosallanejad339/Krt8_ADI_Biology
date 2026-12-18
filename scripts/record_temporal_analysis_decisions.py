from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKER = "<!-- D19 — Temporal pattern analysis -->"

entries = {
    "docs/decision_log.md": """
<!-- D19 — Temporal pattern analysis -->

## D19 — Descriptive temporal analysis of ADI gene-program scores

- Analyzed existing sample-level module scores from 31 samples: 29 injury-time samples and 2 PBS controls.
- Injury-time analysis covered 16 distinct days. PBS controls were kept separate and were not treated as an injury time point.
- 26 injury-time samples contained at least 20 primary-annotated ADI cells; three injury-time samples were below this descriptive reliability threshold (D36-E1: 10, D36-E2: 4, D54-E2: 3).
- Spearman associations between numeric injury day and sample-level median scores were descriptive:
  - AT1 Core: rho=0.653 across all injury samples; rho=0.519 among samples with at least 20 ADI cells.
  - AT1 Full: rho=0.811 and rho=0.739, respectively.
  - IFN Core: rho=-0.054 and rho=-0.222.
  - IFN Full: rho=-0.114 and rho=-0.141.
  - Remodeling Core: rho=0.075 and rho=0.081.
  - Remodeling Full: rho=0.278 and rho=0.322.
- The positive AT1 temporal association is exploratory and is attenuated when low-cell samples are excluded from the sensitivity subset. Late time points, particularly day 54, have very few ADI cells and cannot support strong conclusions.
- Between-sample heterogeneity within time points was observed; for example, the day-12 AT1 Core sample-median range was 0.324.
- These results do not establish successful AT1 regeneration, maladaptive fate, or causal temporal transitions.
- Biological independence of sample IDs remains unresolved. No confirmatory temporal inference was performed.
- No cells were filtered, no module scores were recalculated, and no raw data were modified.

""",
    "docs/methods.md": """
<!-- D19 — Temporal pattern analysis -->

## D19 — Descriptive temporal pattern analysis

Existing sample-level summaries of cell-level module scores were used. Numeric injury days were parsed from labels of the form `day N`; PBS controls were analyzed separately. For each program and score tier (Core and Full), Spearman correlation was calculated between numeric injury day and the sample-level median score. The analysis was repeated in a sensitivity subset containing at least 20 primary-annotated ADI cells per sample. This threshold was used only to flag and compare sample-level summaries; it was not a cell-filtering or sample-exclusion rule for the primary dataset.

Within-time-point sample ranges were summarized where multiple samples were available. Mean-versus-median score comparisons were also generated to inspect sensitivity to within-sample score distributions. All temporal associations and plots are descriptive. Because biological independence of sample IDs has not been established and time is potentially confounded with sample effects, no confirmatory temporal hypothesis tests or causal interpretations were made.

""",
    "docs/analysis_plan.md": """
<!-- D19 — Temporal pattern analysis -->

## D19 outcome and next steps

The descriptive temporal analysis suggests a positive association of AT1 differentiation-associated scores with injury day (Core Spearman rho=0.653 across 29 injury samples; rho=0.519 in the 26-sample subset with at least 20 ADI cells). The Full score showed stronger associations (rho=0.811 and 0.739). IFN scores showed little monotonic temporal association. Remodeling Core scores also showed little monotonic association, while Remodeling Full showed a modest positive descriptive association.

These findings are exploratory. Late samples have very low ADI cell counts, sample-level heterogeneity is present, and biological replicate independence remains unresolved. The results must not be interpreted as proof of AT1 regeneration or maladaptive remodeling.

Next:
1. Preserve these findings as descriptive observations.
2. Assess the feasibility and metadata of the supporting GSE311198 dataset before attempting cross-dataset comparison.
3. Reassess biological replicate structure and sample provenance wherever source metadata permit.
4. Only then plan a supporting-dataset analysis with explicit differences in cell enrichment, annotation, and assay design.
5. Defer human IPF comparison until the supporting dataset and primary gene-program definitions are sufficiently documented.

"""
}

for relative, addition in entries.items():
    path = ROOT / relative
    if not path.exists():
        raise FileNotFoundError(path)

    current = path.read_text(encoding="utf-8")

    if MARKER in current:
        print(f"SKIPPED (already recorded): {relative}")
        continue

    with path.open("a", encoding="utf-8") as handle:
        handle.write("\n" + addition.strip() + "\n")

    print(f"UPDATED: {relative}")

print("\nD19 DOCUMENTATION UPDATE COMPLETED.")

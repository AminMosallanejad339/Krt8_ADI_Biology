from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

records = {
    "decision_log.md": """
## D15-D17 — Candidate gene programs and score robustness

### D15 — Candidate gene availability and detection
- All candidate genes in the AT1 differentiation-associated, IFN-associated, and maladaptive remodeling-associated programs were present in the raw count matrix.
- Candidate gene detection was assessed in the primary Krt8+ ADI population (2,388 cells across 31 represented samples).
- Detection frequency varied substantially across genes and samples.
- Detection summaries were treated as descriptive; raw mean counts were not interpreted as depth-independent expression measures.
- ADI identity genes (Krt8, Krt18, Krt19, Cldn4, Sprr1a) remained excluded from the three candidate programs to avoid circularity.

### D16 — Normalized expression and module scoring
- A separate ADI analysis AnnData object was generated from the primary raw-count AnnData.
- Primary ADI annotation: cell_type == "Krt8+ ADI".
- The analysis object contains 2,388 cells and 24,051 genes from 31 samples.
- X was normalized to a total of 10,000 counts per cell and log1p-transformed.
- Raw integer counts were preserved in layers['counts']; the original primary raw AnnData was not modified.
- Scanpy score_genes was used to calculate Core and Full scores for each of the three candidate programs.
- No cell filtering or inferential testing was performed.

### D17 — Score robustness and program co-organization
- Spearman Core-versus-Full agreement was 0.778 for AT1, 0.514 for IFN, and 0.951 for maladaptive remodeling.
- Core and Full scores were retained separately for all programs.
- Pooled and within-sample-centered cell-level correlations among different programs were generally weak.
- Sample-level correlations differed from cell-level correlations. In the subset of 26 samples with at least 20 ADI cells, IFN Core and remodeling Core sample medians showed a descriptive negative correlation (Spearman rho = -0.683).
- This sample-level association is exploratory and may reflect temporal, compositional, technical, or biological differences between samples.
- The minimum-20-cell subset is a sensitivity analysis, not a cell or sample filtering decision.
- No confirmatory temporal inference or causal interpretation was made.
""",

    "methods.md": """
## Candidate gene programs, normalization, and scoring (D15-D17)

Candidate genes were organized into three programs: AT1 differentiation-associated, IFN-associated, and maladaptive remodeling-associated. Core and extended tiers were defined before scoring. ADI identity genes (Krt8, Krt18, Krt19, Cldn4, Sprr1a) were excluded from these programs to avoid circularity with the primary cell annotation.

Candidate gene availability and detection were audited using raw counts in the primary ADI population defined by cell_type == "Krt8+ ADI". Detection percentages and mean raw counts were treated as descriptive measures. Mean raw counts were not interpreted independently of sequencing depth.

A separate analysis AnnData object was generated for the 2,388 primary ADI cells represented in 31 samples. Counts were normalized using normalize_total(target_sum=10000), followed by log1p transformation. Raw counts were preserved in layers['counts']; the source raw AnnData was not modified.

Core and Full module scores were calculated separately using scanpy.tl.score_genes, with ctrl_size=50, n_bins=25, and random_state=42. These scores represent relative expression of candidate gene sets against expression-matched control genes; they are not direct measurements of pathway activity, cell fate, successful AT1 regeneration, or pathological remodeling.

Score robustness was assessed using Spearman correlations between Core and Full scores. Program co-organization was explored using pooled cell-level correlations, within-sample-centered cell-level correlations, and sample-level correlations of sample median scores. Sample-level summaries were also examined in a descriptive sensitivity subset with at least 20 ADI cells per sample. This threshold was not used to filter the source data.

All correlations and associated p-values in this exploratory audit are descriptive. Cell-level correlations do not establish independent biological replication. Sample-level correlations are potentially confounded by time point and other sample-level factors. No confirmatory inferential temporal analysis was performed.
""",

    "analysis_plan.md": """
## D15-D17 — Gene program analysis status and next steps

### Completed
- Candidate gene availability and sample-level detection audits.
- Separate normalized/log-transformed ADI analysis object with raw counts preserved.
- Core and Full scores for AT1 differentiation-associated, IFN-associated, and maladaptive remodeling-associated programs.
- Core-versus-Full score robustness assessment.
- Pooled, within-sample-centered, and sample-level descriptive correlation analyses.

### Current interpretation
- AT1 and remodeling scores show relatively high Core-versus-Full agreement; IFN agreement is moderate.
- Cell-level correlations between different programs are generally weak.
- Sample-level correlations can differ from cell-level correlations. The negative IFN-remodeling sample-level association in the >=20-ADI-cell sensitivity subset remains exploratory.
- No final biological interpretation of regeneration, persistent fibrosis, or cell fate is supported by module scores alone.

### Next steps
1. Visualize Core and Full score distributions at cell and sample levels.
2. Examine score distributions across time points while displaying sample-level observations and sample sizes.
3. Assess whether sample-level associations are sensitive to time point and low-cell-count samples.
4. Resolve biological replicate identity and independence before confirmatory inference.
5. Keep all source cells and raw counts unchanged; do not introduce filtering based solely on the exploratory >=20-cell sensitivity threshold.
"""
}

for filename, content in records.items():
    path = DOCS / filename

    if not path.exists():
        raise FileNotFoundError(f"Required document not found: {path}")

    marker = "D15-D17 — Candidate gene programs"
    if marker in path.read_text(encoding="utf-8"):
        print(f"SKIPPED (marker already present): {filename}")
        continue

    with path.open("a", encoding="utf-8") as f:
        f.write("\n\n")
        f.write("<!-- D15-D17 — Candidate gene programs -->\n")
        f.write(content.strip())
        f.write("\n")

    print(f"UPDATED: {filename}")

print("D15-D17 DOCUMENTATION UPDATE COMPLETED.")

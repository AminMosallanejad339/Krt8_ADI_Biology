
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

content = {
    "decision_log.md": """
## D15 — Candidate molecular program gene availability audit

The preliminary candidate gene inventory was evaluated against the primary raw-count AnnData object (32,559 cells x 24,051 genes), using `layers['counts']`.

All 36 candidate genes were present in the matrix:
- AT1 differentiation-associated: 10/10
- IFN-associated: 17/17
- Maladaptive remodeling-associated: 13/13

In the 2,388 cells shared by the primary and alternative ADI annotations, descriptive detection rates included:

**AT1-associated**
- Emp2: 50.84%
- Ager: 32.45%
- Aqp5: 27.14%
- Clic5: 23.12%
- Pdpn: 7.33%
- Hopx: 11.39%
- Cav1: 8.00%
- Igfbp2: 1.55%
- Rtkn2: 2.55%

**IFN-associated**
- Ifitm3: 28.31%
- Bst2: 25.34%
- Isg15: 10.22%
- Stat1: 9.72%
- Ifit1: 5.74%
- Ifit3: 4.44%
- Irf7: 4.31%
- Mx2: 1.09%

**Maladaptive remodeling-associated**
- Lgals3: 64.41%
- Hbegf: 39.91%
- Areg: 36.68%
- Itgb6: 28.39%
- Edn1: 16.33%
- Ctgf: 8.54%
- Mmp7: 0.04%
- Cthrc1: 0.34%
- Il11: 0.38%

Detection rates were calculated from raw counts and are descriptive. Mean raw counts are affected by sequencing depth. Low detection does not by itself establish biological absence or lack of pathway activity.

**Decisions:**
1. Retain the literature-informed candidate inventory provisionally; do not remove genes solely on the basis of pooled detection rates.
2. Do not treat gene presence in the matrix as evidence that the gene is suitable for cell-level scoring.
3. Examine sample- and timepoint-level detection patterns before finalizing gene sets.
4. Keep ADI identity genes (Krt8, Krt18, Krt19, Cldn4, Sprr1a) excluded from the three biological program scores to avoid circularity.
5. No normalization, module scoring, statistical testing, cell filtering, or expression-data modification was performed in this audit.

Output:
- `results/tables/gene_program_audit/candidate_gene_availability.csv`
- `results/reports/gene_program_availability_report.txt`
""",

    "methods.md": """
## Candidate molecular program gene availability

A preliminary literature-informed inventory of AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated genes was checked against the primary raw-count AnnData object. All 36 candidate genes were present in the 24,051-gene matrix.

For each gene, the fraction of cells with a nonzero raw count and the mean raw count per cell were calculated descriptively in the shared ADI population (n=2,388), alternative-only cells (n=29), and non-ADI cells (n=30,142).

These detection summaries were not normalized for sequencing depth and were not used as inferential tests. Low detection may reflect biological heterogeneity, transient expression, or technical dropout. Consequently, pooled detection alone was not used to remove genes from the candidate inventory.

ADI identity/context genes (Krt8, Krt18, Krt19, Cldn4, Sprr1a) were excluded from the three candidate biological programs to avoid circularity between cell annotation and program scoring.

No normalization, module scoring, statistical testing, or filtering was performed at this stage.
""",

    "analysis_plan.md": """
## Candidate gene availability audit completed

All 36 preliminary candidate genes were found in the primary raw-count matrix. Detection was heterogeneous across genes and programs in the 2,388 shared ADI cells.

The next step is a sample- and timepoint-stratified detection audit. This will determine whether genes with low pooled detection are concentrated in particular samples or timepoints, rather than uniformly rare.

Do not finalize program signatures or calculate module scores until:
- sample-level detection patterns have been examined;
- gene-set overlap and biological specificity have been reviewed;
- an appropriate scoring method for sparse single-cell counts has been selected.

No cells were filtered and no expression values were modified.
"""
}


def append_once(path, heading, text):
    existing = path.read_text(encoding="utf-8") if path.exists() else ""

    if heading in existing:
        print(f"ALREADY PRESENT: {path.name}")
        return

    with path.open("a", encoding="utf-8") as handle:
        handle.write("\n\n" + text.strip() + "\n")

    print(f"UPDATED: {path.name}")


def main():
    for filename, text in content.items():
        heading = text.strip().splitlines()[0]
        append_once(DOCS / filename, heading, text)

    print("D15 GENE AVAILABILITY DOCUMENTATION COMPLETE.")


if __name__ == "__main__":
    main()

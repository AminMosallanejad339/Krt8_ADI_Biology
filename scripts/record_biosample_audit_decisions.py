
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

updates = {
    "decision_log.md": """
## D14 — GEO BioSample metadata retrieval and biological independence audit

**Status: Retrieval completed; animal-level independence unresolved.**

- All 32 unique BioSample accessions associated with the GSE141259 High Resolution dataset were retrieved successfully from NCBI.
- No records were missing after the accession-by-accession retrieval procedure.
- Automated field-name screening identified no explicit candidate fields for animal/individual identity, biological replicate identity, or pooling.
- This automated result does not establish that such information is absent from every free-text field. The complete attribute table and report remain available for manual review.
- A unique GSM or BioSample accession is not sufficient evidence of an independently sampled animal.
- Animal-level biological independence therefore remains unresolved.

**Decisions:**
1. Do not describe the 32 GEO/BioSample records as 32 independent animals.
2. Do not assume that two libraries at a time point represent two independent biological replicates.
3. Descriptive and exploratory analyses may proceed with sample-level structure explicitly shown.
4. Do not perform confirmatory pseudobulk inference that assumes animal-level independence until the experimental design is independently verified.
5. Preserve all original samples and cells; no filtering or expression-data modification was performed.

**Audit outputs:**
- `results/tables/replicate_audit/biosample_summary.csv`
- `results/tables/replicate_audit/biosample_all_attributes.csv`
- `results/tables/replicate_audit/biosample_fetch_status.csv`
- `data/raw/geo_official_audit/GSE141259_biosample_metadata.xml`
- `results/reports/biosample_animal_metadata_report.txt`
""",

    "methods.md": """
## GEO BioSample metadata and biological replicate assessment

NCBI BioSample metadata were retrieved for all 32 High Resolution GEO sample accessions associated with GSE141259. Accession-by-accession retrieval returned 32 records with no missing accessions.

An automated screening of BioSample attribute names did not identify explicit candidate fields for animal or individual identity, biological replicate identity, or pooling. This screening is a heuristic and does not prove that relevant information is absent from free-text descriptions or other experimental documentation.

Accordingly, distinct GEO sample and BioSample accessions were treated as distinct database records, not as proof of independent animals. Animal-level biological independence remains unresolved.

Descriptive and exploratory analyses can retain the recorded sample structure. Confirmatory sample-level inference requiring independent animals, including pseudobulk differential testing under an animal-independent replicate assumption, is deferred until the experimental design is verified.

No cells were filtered and no expression values were modified during this audit.
""",

    "analysis_plan.md": """
## BioSample audit completed — biological independence remains unresolved

All 32 GSE141259 High Resolution BioSample accessions were retrieved successfully. Automated screening found no explicit candidate animal-identity, biological-replicate, or pooling fields.

This does not prove that samples are or are not independent animals. The experimental unit must be verified from the original study methods, supplementary documentation, or direct clarification from the data authors.

**Analysis implications:**
- Proceed with descriptive and exploratory characterization of the ADI molecular programs.
- Preserve sample identity in summaries and visualizations.
- Avoid treating cells as independent biological replicates.
- Defer confirmatory pseudobulk inference requiring independent animals.
- Do not infer animal-level replication from unique GSM/BioSample accessions alone.

Next: define and document the AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated gene programs before calculating program scores.
"""
}


def append_once(path, heading, content):
    path.parent.mkdir(parents=True, exist_ok=True)

    existing = path.read_text(encoding="utf-8") if path.exists() else ""

    if heading in existing:
        print(f"ALREADY PRESENT: {path.name}")
        return

    with path.open("a", encoding="utf-8") as handle:
        handle.write("\n\n" + content.strip() + "\n")

    print(f"UPDATED: {path.name}")


def main():
    for filename, content in updates.items():
        heading = content.strip().splitlines()[0]
        append_once(DOCS / filename, heading, content)

    print("D14 BIOSAMPLE DOCUMENTATION UPDATE COMPLETE.")


if __name__ == "__main__":
    main()

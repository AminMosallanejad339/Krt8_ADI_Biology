from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]

report_path = ROOT / "results/reports/GSE311198_feasibility_summary.txt"
table_path = ROOT / "results/tables/GSE311198_feasibility_decisions.csv"

report_path.parent.mkdir(parents=True, exist_ok=True)
table_path.parent.mkdir(parents=True, exist_ok=True)

report = """GSE311198 — FINAL FEASIBILITY SUMMARY
D20-D
============================================================

1. DATASET IDENTITY AND AVAILABILITY
------------------------------------
GEO accession: GSE311198
GSM: GSM9320915
BioSample: SAMN53380801
SRA experiment: SRX31216095
Reported material: whole-lung single-cell suspension
Treatment: bleomycin, 2 weeks
Reporter: AAV-Sprr1a-sesR-EGFP

Available filtered 10x matrix:
- 11,846 cells
- 19,071 features
- Genome annotation: GRCm39
- EGFP feature present
- Raw count values are nonnegative and integer-valued
- No per-cell sample metadata in the matrix
- One GSM/BioSample/SRA experiment identified in the audited GEO records

Important: one GSM/BioSample does not establish the number of animals,
pooling structure, or biological independence. These remain unresolved.

2. REPORTER AND MARKER OVERLAP
------------------------------
Initial cell-level audit:
- EGFP-positive: 369 / 11,846 (3.11%)
- Sprr1a-positive: 30 / 11,846 (0.25%)
- Krt8-positive: 794 / 11,846 (6.70%)
- EGFP-positive and Sprr1a-positive: 7 cells
- EGFP-positive cells that were Sprr1a-positive: 7 / 369 (1.90%)
- Sprr1a-positive cells that were EGFP-positive: 7 / 30 (23.3%)

Interpretation:
EGFP positivity cannot be treated as equivalent to Sprr1a positivity
or as a definitive ADI cell identity label. The limited overlap does
not establish reporter specificity or sensitivity for the full ADI
compartment.

3. SEQUENCING-DEPTH AUDIT
-------------------------
Original median total counts:
- EGFP-positive: 12,852
- EGFP-negative: 2,224

Depth-matched analysis:
- Target: 2,000 counts per cell
- Repeats: 20
- Random seed: 42026
- Eligible cells: 6,510 / 11,846
- EGFP-positive eligible: 333 / 369 (90.24%)
- EGFP-negative eligible: 6,177 / 11,477 (53.82%)

The >=2,000-count restriction changes the analyzed population and
retains different fractions of the two groups. Results therefore
describe the eligible subset, not the complete original dataset.

Selected detection differences after depth matching:
Higher in EGFP-positive:
- Krt8, Krt18, Krt19, Cldn4
- Ager, Aqp5
- Lgals3, Areg, Itgb6, Fn1, Serpine1

Higher in EGFP-negative:
- Cav1, Hopx, Irf7, Stat1, Edn1, Timp1

These are descriptive detection differences, not differential
expression results or evidence of coherent biological programs.
Repeated stochastic downsampling is technical replication only.

4. FEASIBILITY DECISION
-----------------------
Overall classification:
SUPPORTING / EXPLORATORY REPORTER-ASSOCIATED DATASET

Recommended uses:
- Describe the availability and properties of the reporter-associated
  whole-lung dataset.
- Report EGFP, Sprr1a and selected marker detection descriptively.
- Use depth matching as a technical sensitivity analysis.
- Discuss whether selected ADI-context and repair/remodeling-associated
  genes are detectable in the reporter-positive subset.
- Use findings to generate hypotheses for future experiments.

Not justified with the currently audited evidence:
- Treating all EGFP-positive cells as ADI cells.
- Treating EGFP-negative cells as non-ADI cells.
- Claiming that EGFP-positive cells represent all Krt8-positive ADI cells.
- Claiming independent biological replication or animal-level effects.
- Performing confirmatory group-level differential expression without
  verified biological replicate structure.
- Claiming independent validation of GSE141259 temporal patterns.
- Claiming successful AT1 regeneration, pathological fate, or causal
  biological mechanisms from these data alone.

5. ROLE IN PROPOSAL v4.4
------------------------
GSE141259 remains the primary high-resolution discovery dataset.

GSE311198 should be described as a supporting reporter-associated
dataset with limited cell-level characterization and technical
depth-sensitivity analysis.

It should not be described as an orthogonal validation dataset or
as definitive validation of ADI identity.

The reporter-associated evidence may provide contextual support for
selected gene-level observations, but it does not independently
validate the distribution, temporal dynamics, or co-organization of
the three transcriptional programs.

6. REMAINING UNCERTAINTIES
--------------------------
- Animal-level biological replicate count and pooling structure.
- Reporter specificity and sensitivity for the complete ADI population.
- Whether the EGFP-positive subset is representative of the intended
  reporter-enriched biological population.
- The impact of the asymmetric depth eligibility restriction.
- Whether additional raw or sample-level metadata are available beyond
  the audited GEO records.

7. FINAL RECOMMENDATION
-----------------------
Retain GSE311198 as a limited supporting dataset.
Do not use it as an independent validation cohort.
Do not make biological-replicate-level inferential claims from the
currently available single GSM/BioSample record.

No raw data were modified. No normalization, integration, module
scoring, or inferential testing was performed in this feasibility
summary.

END OF REPORT
"""

decisions = [
    ["Question", "Decision", "Reason"],
    ["Dataset role", "Supporting/exploratory only",
     "One audited GSM/BioSample; biological replication unresolved"],
    ["EGFP as ADI identity", "Not justified",
     "Limited EGFP/Sprr1a overlap; reporter identity is not definitive"],
    ["EGFP-negative as non-ADI", "Not justified",
     "Reporter-negative status does not establish absence of ADI identity"],
    ["Depth matching", "Descriptive technical sensitivity analysis",
     "Asymmetric eligibility and retention between groups"],
    ["Differential expression inference", "Not justified currently",
     "No verified independent biological replicate structure"],
    ["Independent validation of GSE141259", "Not justified",
     "Reporter and sample-level limitations prevent orthogonal validation"],
    ["Selected marker detection", "Permitted descriptively",
     "Cell-level detection rates can be reported with caveats"],
    ["Temporal inference", "Not justified",
     "Single audited GSM/BioSample and no temporal series established"],
    ["Proposal role", "Supporting reporter-associated evidence",
     "Contextual support only; not independent validation"],
]

def safe_write(path, content, binary=False):
    if path.exists():
        existing = path.read_bytes() if binary else path.read_text(encoding="utf-8")
        if existing == content:
            print(f"UNCHANGED (identical): {path.relative_to(ROOT)}")
            return
        raise FileExistsError(
            f"Refusing to overwrite an existing different file: {path}"
        )

    if binary:
        path.write_bytes(content)
    else:
        path.write_text(content, encoding="utf-8")

    print(f"CREATED: {path.relative_to(ROOT)}")

safe_write(report_path, report)

from io import StringIO
buffer = StringIO()
writer = csv.writer(buffer, lineterminator="\n")
writer.writerows(decisions)
safe_write(table_path, buffer.getvalue())

print("\nD20-D feasibility summary generated.")
print("No raw data or previous analysis outputs were modified.")

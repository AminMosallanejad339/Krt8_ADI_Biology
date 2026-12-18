from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REPORT = ROOT / "results/reports/GSE135893_epithelial_feasibility.txt"

SECTIONS = {
    "docs/decision_log.md": r"""
## D21-I — GSE135893 epithelial feasibility and human-dataset role

The corrected epithelial feasibility audit completed successfully. The output contains 30 observed Sample_Name-level rows, all with positive cell counts, representing 43 libraries. No cells were filtered, and no normalization or gene-level scoring was performed.

The annotated dataset contains 37,325 epithelial cells. In the IPF/control subset, epithelial representation is:

| Diagnosis | Source | Samples | Epithelial cells | Transitional AT2 cells |
|---|---|---:|---:|---:|
| Control | DNA | 3 | 2,831 | 71 |
| Control | Vanderbilt | 7 | 5,599 | 372 |
| IPF | NTI | 5 | 2,370 | 19 |
| IPF | Vanderbilt | 7 | 22,521 | 562 |

The primary human comparison is restricted to Vanderbilt IPF versus Vanderbilt Control (7 Sample_Name units per group), because NTI contains IPF samples but no controls, while DNA contains controls but no IPF samples. The full multi-source cohort may be used descriptively or for explicitly qualified sensitivity analyses, not as an unqualified pooled disease comparison.

Transitional AT2 representation is highly uneven. VUILD59 contributes 500 of the 562 Vanderbilt IPF Transitional AT2 cells (approximately 89%). Therefore, analyses of this population must report sample-level distributions and include a sensitivity analysis excluding VUILD59. Transitional AT2 is an existing human annotation and must not be treated as equivalent to murine Krt8+ ADI identity.

Sample_Name is retained as a provisional sample-level biological unit. Multiple orig.ident libraries within a Sample_Name must not be counted as independent biological replicates. The relationship between Sample_Name, patient identity, biopsies, and libraries requires confirmation from study documentation before definitive patient-level claims.

GSE135893 is retained as an exploratory human dataset for cross-species conservation of transcriptional program patterns. It cannot establish equivalent cell identity, lineage, differentiation fate, or functional regeneration across species.
""",
    "docs/methods.md": r"""
## D21-I — GSE135893 epithelial feasibility audit

The corrected audit used the annotated raw-count AnnData object `data/processed/GSE135893_annotated_raw_counts.h5ad` and grouped only observed combinations of sample, diagnosis, source, and cell annotation. Categorical groupings were handled with observed-category semantics to prevent artificial zero-count combinations.

The audit confirmed 114,396 annotated cells, 30 unique Sample_Name values, 43 unique orig.ident libraries, and 37,325 epithelial cells. All 30 sample-level rows had positive total cell counts. No filtering, normalization, integration, differential-expression testing, or gene-program scoring was performed.

For the IPF/control subset, source-specific epithelial and Transitional AT2 counts were tabulated. DNA contained 3 Control samples and no IPF samples; NTI contained 5 IPF samples and no Control samples; Vanderbilt contained 7 IPF and 7 Control samples. This source-diagnosis structure motivates restricting the primary human comparison to Vanderbilt.

Transitional AT2 counts were also summarized per Sample_Name. VUILD59 contributed 500 of 562 Vanderbilt IPF Transitional AT2 cells. Any analysis of this annotation must therefore include sample-level reporting and a leave-VUILD59-out sensitivity analysis. Sample_Name is treated provisionally as the sample-level unit; multiple libraries nested within a Sample_Name are not independent biological replicates.

Audit outputs:
- `results/reports/GSE135893_epithelial_feasibility.txt`
- `results/tables/GSE135893_epithelial_feasibility/IPF_control_epithelial_summary.csv`
- `results/tables/GSE135893_epithelial_feasibility/IPF_control_patient_counts.csv`
- `results/tables/GSE135893_epithelial_feasibility/patient_celltype_counts.csv`
- `results/tables/GSE135893_epithelial_feasibility/patient_epithelial_counts.csv`
- `results/tables/GSE135893_epithelial_feasibility/sample_metadata_consistency.csv`
""",
    "docs/analysis_plan.md": r"""
## D21-I — Human epithelial analysis feasibility and constraints

GSE135893 will be used only for exploratory cross-species comparison of transcriptional program patterns. The primary human disease comparison will be restricted to Vanderbilt IPF versus Vanderbilt Control (7 provisional sample-level units per group), avoiding the direct source-diagnosis confounding present when DNA controls and NTI IPF samples are pooled.

The following analyses are conditional on a separate gene-coverage and sample-level feasibility audit:

1. Verify ortholog/gene-symbol coverage for the predefined AT1-associated, IFN-associated, and maladaptive-remodeling-associated signatures.
2. Quantify epithelial and relevant cell-annotation coverage per Sample_Name before scoring.
3. If scoring is feasible, calculate program scores without treating individual cells as independent biological replicates; summarize at the provisional sample level.
4. Report the full Vanderbilt sample-level distributions, not only pooled cell-level summaries.
5. For Transitional AT2, include a sensitivity analysis excluding VUILD59 because it contributes approximately 89% of the Vanderbilt IPF Transitional AT2 cells.
6. Treat NTI IPF samples as descriptive supporting data only; there is no matched NTI Control group.
7. Do not equate human Transitional AT2 annotation with murine Krt8+ ADI identity, and do not interpret cross-species program conservation as proof of shared lineage, fate, or regenerative outcome.

No human differential-expression or inferential testing is authorized by this feasibility audit alone. Confirm the biological meaning of Sample_Name and the nesting of multiple orig.ident libraries before finalizing the statistical unit.
"""
}

def main():
    if not REPORT.exists():
        raise FileNotFoundError(f"Required audit report not found: {REPORT}")

    report_text = REPORT.read_text(encoding="utf-8")
    required = [
        "Patient rows in output: 30",
        "All patient rows have positive cell counts: True",
        "Total epithelial cells: 37,325",
        "No cells were filtered.",
    ]
    missing = [item for item in required if item not in report_text]
    if missing:
        raise RuntimeError(
            "Audit report did not pass expected-content checks: "
            + ", ".join(missing)
        )

    for relative_path, section in SECTIONS.items():
        path = ROOT / relative_path
        if not path.exists():
            raise FileNotFoundError(f"Required document not found: {path}")

        marker = section.strip().splitlines()[0]
        current = path.read_text(encoding="utf-8")

        if marker in current:
            print(f"SKIP (section already exists): {relative_path}")
            continue

        updated = current.rstrip() + "\n\n" + section.strip() + "\n"
        temp_path = path.with_suffix(path.suffix + ".tmp")
        temp_path.write_text(updated, encoding="utf-8")
        temp_path.replace(path)
        print(f"UPDATED: {relative_path}")

    print("\nD21-I documentation update completed.")
    print("No raw or processed data files were modified.")

if __name__ == "__main__":
    main()

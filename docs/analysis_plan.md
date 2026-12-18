# Analysis plan (working document)

## Primary objective
Characterize the distribution and co-organization of AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated transcriptional programs within Krt8+ ADI candidates during injury and repair.

## Core aims
1. Characterize candidate ADI-associated epithelial states.
2. Assess whether the programs are discrete, continuous, overlapping, or inconclusive.
3. Examine temporal changes in program scores and sample-level composition.
4. Assess program-level evidence in supporting mouse and human datasets, subject to metadata and assay compatibility.

## Mandatory feasibility gate
Before inferential analysis, document for each biological sample:
- dataset component (e.g. High Resolution versus Whole Lung)
- animal/sample identifier
- condition and timepoint
- total cells and epithelial cells
- candidate ADI cell counts under each definition
- missingness and exclusions

Do not treat cells as biological replicates. Do not combine distinct dataset components without a documented rationale.

## Interpretation boundaries
- ADI marker expression is not lineage tracing.
- AT1-associated expression is not proof of successful regeneration.
- A maladaptive-associated expression profile is not proof of pathogenic function.
- Pseudotime is not lineage evidence.
- Cell-cell communication inference is hypothesis-generating.

## Data validation and feasibility update — 2026-12-17

### Completed validation

- Confirmed the High Resolution matrix contains 32,559 cells and
  24,051 genes.
- Confirmed exact barcode order agreement between matrix, barcode file,
  and metadata.
- Confirmed all 32,559 cells are represented in metadata.
- Confirmed no duplicated gene identifiers or cell barcodes.
- Confirmed raw matrix values are non-negative integers.
- Confirmed matrix-derived detected-gene counts match metadata
  `n_genes` for every cell.
- Identified an unresolved discrepancy between matrix-derived raw
  library sizes and metadata `n_counts`.

### Current ADI feasibility

The primary annotation identifies 2,388 Krt8+ ADI cells.
The alternative metadata annotation identifies 2,417 cells, including
29 additional cells.

ADI abundance is strongly uneven across time points. In particular,
the PBS controls contain only 1 and 2 primary-annotated ADI cells;
day 28 has zero primary ADI cells among 48 total cells; day 36 has
10 and 4; and day 54 has 3 in its single sample.

### Analysis constraints

- Use matrix-derived raw counts for library-size and detected-gene QC.
- Do not use metadata `n_counts` as raw library size until its
  definition is verified.
- Use `cell_type` as the primary ADI annotation and `meta_celltype`
  as an alternative annotation.
- Do not treat cells as independent biological replicates.
- Confirm whether `identifier` corresponds to an independent animal
  or another experimental unit.
- Restrict inferential temporal comparisons to groups with a defensible
  number of independent biological replicates and sufficient ADI cells.
- Treat sparse late time points and PBS controls as descriptive or
  exploratory unless additional data support stronger inference.


## Completed: raw count and QC provenance audit

The raw count matrix, barcode file, cell metadata, and existing H5AD have been reconciled.

Key findings:

1. All 32,559 cells match across raw inputs and H5AD.
2. The raw matrix contains 24,051 genes; the existing H5AD contains a subset of 18,952 genes.
3. Raw counts restricted to the H5AD gene set reproduce H5AD `total_counts` and `n_genes_by_counts` exactly.
4. Raw-derived detected-gene counts match metadata `n_genes` exactly.
5. Raw-derived mitochondrial fraction agrees closely with metadata `percent_mito`; H5AD `total_counts_mt` matches exactly.
6. Metadata `n_counts` is not a valid substitute for raw library size.
7. Existing H5AD `X` is non-integer and is not suitable as the primary raw-count input.

### Updated implementation plan

- Build the Phase II primary AnnData object from the complete 24,051-gene raw count matrix.
- Preserve all original cell metadata and add explicitly named raw-derived QC columns.
- Keep the existing H5AD as an auxiliary processed reference.
- Do not apply QC exclusions until distributions, sample-level patterns, and biological implications have been reviewed.


### QC distribution audit — completed

- Reviewed global QC distributions and sample-level summaries.
- Reviewed ADI-specific QC summaries by sample.
- Identified samples with very low ADI representation, including D36-E1, D36-E2, D54-E2, NC-E1 and NC-E2.
- Confirmed that D28-E has no cells under the primary Krt8+ ADI annotation.
- No QC filtering thresholds have been selected or applied.
- Next: perform an ADI-focused cell-level QC sensitivity assessment and evaluate the impact of candidate QC rules before any filtering decision.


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


### Official GEO source verification completed

- [x] Download official High Resolution matrix, barcode, and gene files.
- [x] Compare SHA-256 hashes against Phase I source files.
- [x] Verify matrix orientation and dimensions.
- [x] Verify barcode and gene uniqueness.
- [x] Compare GEO descriptive cell counts with observed local sample counts.

**Outcome:** The official GEO files are byte-identical to the Phase I source files. The verified primary dataset contains 32,559 cells and 24,051 genes. The GEO descriptive metadata discrepancy (34,068 reported cells) is documented; no cells will be added, removed, or reconstructed on this basis.

**Remaining feasibility item:** Establish whether GEO samples represent independent animals. Distinct GSM/BioSample accessions alone are not sufficient evidence of animal-level biological replication. Inferential sample-level analysis remains on hold until this is clarified.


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


## Candidate gene availability audit completed

All 36 preliminary candidate genes were found in the primary raw-count matrix. Detection was heterogeneous across genes and programs in the 2,388 shared ADI cells.

The next step is a sample- and timepoint-stratified detection audit. This will determine whether genes with low pooled detection are concentrated in particular samples or timepoints, rather than uniformly rare.

Do not finalize program signatures or calculate module scores until:
- sample-level detection patterns have been examined;
- gene-set overlap and biological specificity have been reviewed;
- an appropriate scoring method for sparse single-cell counts has been selected.

No cells were filtered and no expression values were modified.


<!-- D15-D17 — Candidate gene programs -->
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

## D20-C — Interpretation and analysis-plan update

- Use depth-matched results only to assess whether selected gene-detection differences are robust to sequencing-depth differences in the eligible subset.
- Do not interpret repeated downsampling runs as biological replicates.
- Do not infer ADI identity from EGFP positivity alone.
- Do not make inferential claims from this single GSM/BioSample dataset.
- Preserve GSE311198 as a supporting reporter-associated dataset, with caveats about limited EGFP/Sprr1a overlap, asymmetric cell retention, and unresolved biological replication.
- Do not use this dataset as independent validation of GSE141259 temporal or gene-program findings.

## D20-D — Final role of GSE311198 in the analysis plan

- GSE141259 remains the primary high-resolution discovery dataset.
- GSE311198 is a supporting/exploratory reporter-associated dataset, not an orthogonal validation cohort.
- Permitted use: descriptive cell-level reporter and marker detection, plus technical depth-sensitivity assessment.
- Prohibited interpretation: EGFP-positive equals ADI; EGFP-negative equals non-ADI; reporter-positive cells represent all Krt8-positive ADI cells.
- Do not perform confirmatory biological-replicate-level inference without verified independent replicate structure.
- Do not claim independent validation of GSE141259 temporal patterns or gene-program co-organization.
- GSE135893 remains the planned human IPF dataset for a separate cross-species conservation assessment; conservation must not be interpreted as cell identity or fate equivalence.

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

<!-- D21-K-FINAL-HUMAN-SENSITIVITY -->

## D21-K — Human epithelial program scoring and preprocessing sensitivity

### Analysis design
The primary human comparison used Vanderbilt epithelial cells from IPF
and Control samples (7 Sample_Name units per group). Sample_Name was
treated as a provisional sample-level unit; patient-level independence
has not been independently established.

Raw counts were independently normalized in each sensitivity scenario
using normalize_total(target_sum=10000), followed by log1p and
Scanpy score_genes. Scoring parameters were ctrl_size=50, n_bins=25,
and random_state=42026.

Three core programs were scored:
- AT1-associated: AGER, PDPN, HOPX, AQP5, CAV1
- IFN-associated: ISG15, IFIT1, IFIT3, MX2, STAT1, IRF7
- Remodeling-associated: CTGF, ITGB6, AREG, HBEGF, EDN1, LGALS3

### Preprocessing sensitivity
Four scenarios were evaluated:
Baseline; exclusion of VUILD59; exclusion of VUHD69; and exclusion
of both samples. Exclusions were applied before normalization and
scoring, rather than only during sample-level aggregation.

The baseline results reproduced the original D21-K group summaries.

IPF-minus-Control differences in median sample-level scores:

| Program | Baseline | Exclude VUILD59 | Exclude VUHD69 | Exclude both |
|---|---:|---:|---:|---:|
| AT1 core | -0.0929 | -0.1565 | -0.1474 | -0.2439 |
| IFN core | 0.0003 | 0.0044 | 0.0012 | 0.0079 |
| Remodeling core | 0.0442 | 0.0363 | 0.0330 | 0.0359 |

### Interpretation and limitations
- AT1 core scores were descriptively lower in IPF in all scenarios,
  but the magnitude of the group difference was sensitive to sample
  composition.
- IFN core scores showed very small descriptive differences between
  IPF and Control across scenarios.
- Remodeling core scores were descriptively higher in IPF, with a
  relatively stable positive group difference across the tested
  exclusions.
- Each scenario independently recalculated normalization and
  score_genes control-gene selection. Absolute scores across scenarios
  are therefore not directly comparable; interpretation focuses on
  within-scenario IPF-versus-Control differences.
- No cell-level inferential testing was performed. No inferential
  conclusion about patient populations is justified by these
  descriptive summaries.
- Transcriptional scores do not directly establish pathway activity,
  cell fate, successful regeneration, or maladaptive pathology.
- The human analysis is exploratory cross-species program-level
  comparison, not independent validation of mouse ADI identity or fate.

### Recorded decision
Retain AT1 core, IFN core, and Remodeling core as separate exploratory
human program summaries. Report their distinct robustness profiles.
Do not combine them into a single score or interpret them as direct
measures of cell fate.

Outputs:
- results/D21K_human_epithelial_scoring/preprocessing_sensitivity/
  cell_level_scores_by_scenario.csv
- results/D21K_human_epithelial_scoring/preprocessing_sensitivity/
  sample_level_scores_by_scenario.csv
- results/D21K_human_epithelial_scoring/preprocessing_sensitivity/
  group_summary_by_scenario.csv
- results/D21K_human_epithelial_scoring/preprocessing_sensitivity/
  preprocessing_sensitivity_report.txt


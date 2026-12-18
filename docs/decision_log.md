# Decision log

| Date | Decision / observation | Rationale | Impact / follow-up |
|---|---|---|---|
| YYYY-MM-DD | Project scaffold created | Separate biological follow-up from the initial sensitivity project | Populate after data audit |

Record both positive and negative decisions. Never silently change thresholds or cohort definitions.

## Data validation decisions — 2026-12-17

### D01. High Resolution matrix and metadata alignment

- Dataset: GSE141259 High Resolution.
- Raw count matrix shape: 32,559 cells × 24,051 genes.
- Non-zero matrix entries: 24,222,960.
- Gene identifiers: 24,051; no duplicated entries.
- Cell barcodes: 32,559; no duplicated entries.
- Metadata records: 32,559.
- Matrix row order matches the barcode file.
- Barcode order matches `metadata.cell_barcode`.
- All matrix barcodes are present in metadata.
- `n_genes` in metadata matches the number of detected genes per cell
  calculated from the raw matrix for all 32,559 cells.
- Matrix values are non-negative integers.

**Decision:** The raw matrix is interpreted as cells × genes. The matrix,
gene list, barcode list, and metadata are structurally aligned. No cell
reordering or removal is justified by the current validation.

### D02. Metadata `n_counts` is not validated as raw library size

The sum of raw matrix counts per cell does not match metadata `n_counts`.

- Raw matrix sum: mean 1,585.44; median 1,238.
- Metadata `n_counts`: mean 180.32; median 178.73.
- Pearson correlation: -0.0533.
- Spearman correlation: 0.1187.
- Metadata `n_counts` is floating-point and only 119 of 32,559 values
  are integer-valued.
- The ratio of metadata `n_counts` to raw matrix sum is highly variable.

**Decision:** Do not use metadata `n_counts` as raw UMI/library size,
do not apply a constant rescaling factor, and do not use it for raw-count
QC thresholds until its provenance and definition are established.
Calculate library-size metrics directly from the raw count matrix.

The reason for the discrepancy remains unresolved.

### D03. ADI annotation definitions

- Primary annotation: `cell_type == "Krt8+ ADI"`: 2,388 cells.
- Alternative annotation: `meta_celltype == "Krt8 ADI"`: 2,417 cells.
- Intersection: 2,388 cells.
- Alternative-only cells: 29.
- Primary-only cells: 0.

The 29 alternative-only cells are assigned other labels in `cell_type`,
mostly AT2 activated, with some Club-related labels.

**Decision:** Use `cell_type == "Krt8+ ADI"` as the primary annotation
for the initial analysis. Retain `meta_celltype == "Krt8 ADI"` as an
alternative annotation for a predefined annotation-sensitivity check.
Do not silently merge the two definitions.

### D04. Sample and temporal feasibility

The metadata contains 32 sample IDs and 32 identifiers, with a
one-to-one mapping between these fields. This mapping alone does not
establish the biological meaning of each identifier or confirm animal-level
replication.

Primary ADI cell counts per sample:

- Day 2: 32, 48
- Day 3: 84, 59
- Day 4: 133, 84
- Day 5: 134, 85
- Day 6: 78 (one sample)
- Day 7: 124, 64
- Day 8: 87, 105
- Day 9: 134, 99
- Day 10: 84, 74
- Day 11: 98, 93
- Day 12: 109, 87
- Day 13: 116, 78
- Day 15: 59, 82
- Day 21: 138 (one sample)
- Day 28: 0 (48 total cells in the sample)
- Day 36: 10, 4
- Day 54: 3 (one sample)
- PBS controls: 1, 2

**Decision:** Treat temporal coverage as uneven. Day 28, day 36, day 54,
and PBS controls do not currently support robust ADI-specific
sample-level inference. The two-sample time points also require cautious,
primarily descriptive interpretation. Confirm biological replicate
identity before inferential testing.


## D05 — Raw counts and H5AD gene-set reconciliation

**Status: Confirmed**

- The raw Matrix Market matrix contains 32,559 cells × 24,051 genes.
- The existing H5AD contains the same 32,559 cells but 18,952 genes.
- All 18,952 H5AD genes are present in the raw matrix; there are no H5AD-only genes.
- The H5AD therefore represents a subset of the raw gene universe, with 5,099 raw genes absent.
- Raw row sums restricted to the 18,952 shared genes exactly reproduce H5AD `total_counts` for all 32,559 cells.
- Raw detected-gene counts restricted to the shared genes exactly reproduce H5AD `n_genes_by_counts` for all cells.

**Decision:** Use the complete 24,051-gene raw count matrix as the primary Phase II count source. Treat the existing H5AD as a processed, gene-filtered auxiliary object, not as the primary count matrix.

## D06 — QC metric provenance

**Status: Confirmed with qualifications**

- Raw matrix-derived detected-gene counts exactly match metadata `n_genes` for all cells.
- The H5AD `total_counts_mt` exactly matches mitochondrial counts recalculated from the raw matrix using the 25 genes marked mitochondrial in H5AD `var`.
- Metadata `percent_mito` agrees with the raw mitochondrial fraction to within a maximum absolute difference of approximately 0.000139 (fraction units).
- H5AD `pct_counts_mt` is highly correlated with the raw calculation, with small numerical differences.
- Metadata `n_counts` does not represent raw library size: its correlation with raw row sums is weak (Pearson r approximately -0.0533).

**Decision:** Derive library size, detected genes, and mitochondrial fraction directly from the complete raw count matrix for Phase II. Preserve original metadata QC columns for provenance, but do not use `n_counts` as library size.

## D07 — Existing H5AD expression representation

**Status: Confirmed**

- Existing H5AD has 18,952 genes, no `.raw`, and no layers.
- Its `X` contains non-integer values and is not a raw count matrix.
- The exact transformation history of `X` is not fully established by the available H5AD metadata.

**Decision:** Do not use existing H5AD `X` as raw counts or as the primary expression input for count-based analyses. Retain the file as an auxiliary reference for prior annotations and processing history.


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


### D13 — Official GEO source-file verification

**Decision:** The Phase II primary raw-count source is verified against the official GSE141259 GEO supplementary files.

Evidence:
- SHA-256 hashes of the raw count matrix, barcode file, and gene file are identical between the official GEO downloads and the Phase I source files.
- Matrix dimensions are 32,559 cells × 24,051 genes.
- Matrix rows correspond to barcodes; matrix columns correspond to genes.
- Barcode and gene identifiers are unique.
- Matrix dimensions match the corresponding barcode and gene counts.

The GEO series/sample description reports 34,068 High Resolution cells, but the official downloadable matrix and barcode file contain 32,559 cells. The discrepancy is therefore in the GEO descriptive metadata, not evidence of cell loss during transfer to Phase II.

Five sample records differ by one cell between the GEO `number of cells` characteristic and the actual local barcode count. The largest discrepancy is muc9297: GEO descriptive metadata reports 1,552 cells, whereas the official matrix contains 48 cells for this identifier.

**Decision:** Retain the verified 32,559-cell matrix without adding, removing, or reconstructing cells. Use actual matrix/barcode contents as the authoritative source for cell counts. Preserve GEO descriptive discrepancies as documented metadata limitations.

Biological independence at the animal level remains unconfirmed and must be investigated separately before inferential sample-level analyses.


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


<!-- D15-D17 — Candidate gene programs -->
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

## D20-C — GSE311198 depth-matched audit

- Completed a 20-repeat stochastic count-thinning audit at a target of 2,000 counts per cell (seed 42026).
- Of 11,846 cells, 6,510 met the original-count eligibility threshold.
- Retention was asymmetric: 333/369 EGFP-positive cells (90.2%) and 6,177/11,477 EGFP-negative cells (53.8%).
- Several ADI-context genes (Krt8, Krt18, Krt19, Cldn4) and selected AT1/remodeling-associated genes remained more frequently detected in EGFP-positive cells after depth matching.
- The pattern was not uniform: Cav1, Hopx, Irf7 and Stat1 showed higher detection in EGFP-negative cells.
- Sprr1a detection remained uncommon. Original EGFP/Sprr1a overlap was limited.
- Decision: retain GSE311198 as a reporter-associated supporting/enrichment dataset only. EGFP positivity is not equivalent to ADI identity or independent validation.
- The >=2,000-count restriction changes the analyzed population and has asymmetric group retention. Results are technical and descriptive, not biological-replicate-level inference.

## D20-D — Final GSE311198 feasibility decision

- The GSE311198 feasibility audit is complete.
- Dataset: GSE311198; GSM9320915; BioSample SAMN53380801; SRA experiment SRX31216095.
- Available matrix: 11,846 cells and 19,071 features, GRCm39.
- Only one GSM/BioSample/SRA experiment was identified in the audited GEO records. Animal-level replicate count, pooling structure, and biological independence remain unresolved.
- EGFP-positive cells: 369; Sprr1a-positive cells: 30; double-positive cells: 7.
- EGFP positivity is not equivalent to ADI identity. EGFP-negative status does not establish non-ADI identity.
- Depth matching at 2,000 counts retained 333/369 EGFP-positive and 6,177/11,477 EGFP-negative cells, demonstrating asymmetric eligibility.
- Final decision: retain GSE311198 as a supporting/exploratory reporter-associated dataset only.
- Do not use it as an independent validation cohort or for confirmatory biological-replicate-level inference.
- GSE141259 remains the primary discovery dataset.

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


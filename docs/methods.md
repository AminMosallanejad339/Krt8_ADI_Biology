# Methods decision record

Record exact software versions, input accessions/files, filtering thresholds, random seeds, and all deviations.

## Decisions requiring confirmation before execution
- Exact metadata columns and biological sample identifiers.
- Which GSE141259 component is the discovery cohort.
- Sample-aware QC thresholds and doublet/ambient RNA strategy.
- Primary batch-handling strategy and uncorrected sensitivity analysis.
- ADI candidate definitions and threshold derivation.
- Module gene lists and minimum detected-gene rules.
- Statistical models supported by the number of biological replicates.
- Ortholog mapping source/version for mouse-human comparison.

## Raw data and metadata validation — 2026-12-17

### Input structure

The GSE141259 High Resolution raw matrix is stored as a
32,559 × 24,051 sparse matrix (cells × genes), with 24,222,960
non-zero entries. The barcode file contains 32,559 unique barcodes,
and the gene file contains 24,051 unique entries.

The matrix row order matches the barcode file, and the barcode order
matches `cell_barcode` in the tab-separated metadata file.

### Count validation

Raw matrix values were checked and found to be non-negative integers.
For every cell, the number of non-zero genes in the matrix exactly
matches metadata `n_genes`.

In contrast, the per-cell raw matrix sum does not match metadata
`n_counts`. The two measurements have weak association
(Pearson r = -0.0533; Spearman rho = 0.1187). Metadata `n_counts`
is floating-point, and its provenance is currently unknown.

Accordingly:

1. Calculate raw library size directly from the raw count matrix.
2. Calculate detected genes directly from the raw count matrix.
3. Do not treat metadata `n_counts` as raw UMI counts.
4. Do not infer a normalization factor from the observed ratio.
5. Preserve the original metadata column for provenance and later
   investigation; do not overwrite it.

### ADI annotation

The primary annotation is `cell_type == "Krt8+ ADI"`.
The alternative annotation is `meta_celltype == "Krt8 ADI"`.

The alternative annotation contains all 2,388 primary cells plus
29 additional cells. Analyses using the alternative definition should
be reported as an annotation-sensitivity analysis, not as a replacement
of the primary definition.

### Replication and temporal interpretation

`sample_id` and `identifier` have a one-to-one mapping in the current
metadata. Their biological meaning and animal-level independence still
require confirmation from the dataset documentation.

Cells are not biological replicates. Sample-level summaries and
sample-level statistical units must be used where appropriate.
Time points with one sample cannot support within-time-point
replicate-based inference. Time points with two samples have limited
replication and should be interpreted cautiously.


## Raw count and H5AD validation

The original Matrix Market file was verified to contain 32,559 cells and 24,051 genes. Barcode and metadata identifiers matched exactly across the raw inputs and the existing H5AD.

The existing H5AD contains 18,952 genes, all of which are present in the raw gene set. The 5,099 remaining raw genes are absent from this processed object. Restricting the raw matrix to the H5AD gene set reproduces H5AD `total_counts` and `n_genes_by_counts` exactly for every cell.

The H5AD expression matrix contains non-integer values and has neither `.raw` nor layers. Its transformation provenance is not fully established. It is therefore not used as the primary raw-count source.

### QC metric derivation

Phase II QC metrics will be derived from the complete raw count matrix:

- Library size: sum of raw counts across all 24,051 genes per cell.
- Detected genes: number of genes with a count greater than zero per cell.
- Mitochondrial counts: sum of counts across the 25 mitochondrial genes identified by the existing H5AD gene annotation, after matching gene identifiers to the raw matrix.
- Mitochondrial fraction: mitochondrial counts divided by total raw counts.

Raw-derived detected-gene counts exactly match metadata `n_genes`. Raw-derived mitochondrial fraction agrees with metadata `percent_mito` within a maximum absolute difference of approximately 0.000139 in fraction units. H5AD `total_counts_mt` matches raw-derived mitochondrial counts exactly.

Metadata `n_counts` does not agree with raw library size and must not be used as a library-size measure. Original metadata columns will be preserved for traceability.

No cell filtering threshold has been selected or applied at this stage.


### QC distribution assessment

QC distributions were summarized using raw-derived total counts, detected genes, and mitochondrial percentage. Summaries were examined globally, by sample, by cell annotation, and for the primary Krt8+ ADI population.

The primary ADI annotation was defined as `cell_type == "Krt8+ ADI"`. The distribution audit identified substantial between-sample variation in counts and detected genes. Such variation was not interpreted as evidence of poor quality without additional supporting evidence.

No filtering, normalization, or threshold-based cell exclusion was performed during this audit. Global first- and 99th-percentile flags were used descriptively only. Samples with very low ADI cell numbers were retained in the dataset but identified as limited for ADI-level inference.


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


## ADI annotation and marker sensitivity assessment

The primary ADI population was defined using the supplied `cell_type` annotation (`Krt8+ ADI`). An alternative annotation was defined using `meta_celltype` (`Krt8 ADI`) and examined separately. The primary set contained 2,388 cells; the alternative set contained 2,417 cells, including 29 alternative-only cells.

The 29 alternative-only cells were inspected by their original cell-type labels and by descriptive detection of predefined marker panels. Their original labels were 25 AT2 activated, 3 Club activated, and 1 MHC-II+ Club. All inspected genes were present in the raw-count matrix.

Marker detection was calculated from the unnormalized integer counts layer. For each gene and annotation group, the assessment reported the number and percentage of cells with nonzero counts, alongside descriptive raw-count summaries. Raw-count means were not interpreted as normalized expression or as direct evidence of differential expression because library size and sequencing depth can affect these values.

The alternative-only group showed lower detection frequencies for the inspected ADI-associated markers than the shared ADI group, while a subset showed AT2-marker detection. These results support retaining the supplied primary annotation and treating the alternative-only cells as a sensitivity group. They do not establish lineage, transition, or cell fate.

The QC-flag table used in the primary ADI analysis did not contain the alternative-only cells. Therefore, its absence of records for those cells cannot be interpreted as evidence that they passed QC. No cells were filtered and no QC thresholds were adopted in this assessment.


### Official GEO source-file verification

The three official GSE141259 High Resolution supplementary files (raw count matrix, barcodes, and genes) were downloaded independently and compared with the Phase I source files using SHA-256 checksums. All three file hashes were identical.

The official matrix was independently inspected. Its shape was 32,559 × 24,051, corresponding to 32,559 cell barcodes and 24,051 gene identifiers. Matrix rows matched barcodes, columns matched genes, and both identifier lists contained unique entries.

The GEO descriptive metadata reports 34,068 cells, which does not agree with the official downloadable matrix. Per-sample comparison identified a major discrepancy for muc9297 (1,552 reported versus 48 observed) and one-cell discrepancies for muc9269, muc9277, muc9281, muc9292, and muc9295.

For all downstream analyses, actual matrix contents and barcode records are authoritative for cell counts. GEO descriptive cell-count fields are retained as source metadata but are not used to reconstruct or modify the count matrix.


## GEO BioSample metadata and biological replicate assessment

NCBI BioSample metadata were retrieved for all 32 High Resolution GEO sample accessions associated with GSE141259. Accession-by-accession retrieval returned 32 records with no missing accessions.

An automated screening of BioSample attribute names did not identify explicit candidate fields for animal or individual identity, biological replicate identity, or pooling. This screening is a heuristic and does not prove that relevant information is absent from free-text descriptions or other experimental documentation.

Accordingly, distinct GEO sample and BioSample accessions were treated as distinct database records, not as proof of independent animals. Animal-level biological independence remains unresolved.

Descriptive and exploratory analyses can retain the recorded sample structure. Confirmatory sample-level inference requiring independent animals, including pseudobulk differential testing under an animal-independent replicate assumption, is deferred until the experimental design is verified.

No cells were filtered and no expression values were modified during this audit.


## Candidate molecular program gene availability

A preliminary literature-informed inventory of AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated genes was checked against the primary raw-count AnnData object. All 36 candidate genes were present in the 24,051-gene matrix.

For each gene, the fraction of cells with a nonzero raw count and the mean raw count per cell were calculated descriptively in the shared ADI population (n=2,388), alternative-only cells (n=29), and non-ADI cells (n=30,142).

These detection summaries were not normalized for sequencing depth and were not used as inferential tests. Low detection may reflect biological heterogeneity, transient expression, or technical dropout. Consequently, pooled detection alone was not used to remove genes from the candidate inventory.

ADI identity/context genes (Krt8, Krt18, Krt19, Cldn4, Sprr1a) were excluded from the three candidate biological programs to avoid circularity between cell annotation and program scoring.

No normalization, module scoring, statistical testing, or filtering was performed at this stage.


<!-- D15-D17 — Candidate gene programs -->
## Candidate gene programs, normalization, and scoring (D15-D17)

Candidate genes were organized into three programs: AT1 differentiation-associated, IFN-associated, and maladaptive remodeling-associated. Core and extended tiers were defined before scoring. ADI identity genes (Krt8, Krt18, Krt19, Cldn4, Sprr1a) were excluded from these programs to avoid circularity with the primary cell annotation.

Candidate gene availability and detection were audited using raw counts in the primary ADI population defined by cell_type == "Krt8+ ADI". Detection percentages and mean raw counts were treated as descriptive measures. Mean raw counts were not interpreted independently of sequencing depth.

A separate analysis AnnData object was generated for the 2,388 primary ADI cells represented in 31 samples. Counts were normalized using normalize_total(target_sum=10000), followed by log1p transformation. Raw counts were preserved in layers['counts']; the source raw AnnData was not modified.

Core and Full module scores were calculated separately using scanpy.tl.score_genes, with ctrl_size=50, n_bins=25, and random_state=42. These scores represent relative expression of candidate gene sets against expression-matched control genes; they are not direct measurements of pathway activity, cell fate, successful AT1 regeneration, or pathological remodeling.

Score robustness was assessed using Spearman correlations between Core and Full scores. Program co-organization was explored using pooled cell-level correlations, within-sample-centered cell-level correlations, and sample-level correlations of sample median scores. Sample-level summaries were also examined in a descriptive sensitivity subset with at least 20 ADI cells per sample. This threshold was not used to filter the source data.

All correlations and associated p-values in this exploratory audit are descriptive. Cell-level correlations do not establish independent biological replication. Sample-level correlations are potentially confounded by time point and other sample-level factors. No confirmatory inferential temporal analysis was performed.

<!-- D19 — Temporal pattern analysis -->

## D19 — Descriptive temporal pattern analysis

Existing sample-level summaries of cell-level module scores were used. Numeric injury days were parsed from labels of the form `day N`; PBS controls were analyzed separately. For each program and score tier (Core and Full), Spearman correlation was calculated between numeric injury day and the sample-level median score. The analysis was repeated in a sensitivity subset containing at least 20 primary-annotated ADI cells per sample. This threshold was used only to flag and compare sample-level summaries; it was not a cell-filtering or sample-exclusion rule for the primary dataset.

Within-time-point sample ranges were summarized where multiple samples were available. Mean-versus-median score comparisons were also generated to inspect sensitivity to within-sample score distributions. All temporal associations and plots are descriptive. Because biological independence of sample IDs has not been established and time is potentially confounded with sample effects, no confirmatory temporal hypothesis tests or causal interpretations were made.

## D20-C — GSE311198 depth-matching method

- Input: filtered 10x count matrix from GSM9320915.
- Cells with fewer than 2,000 original total counts were excluded from this technical sensitivity analysis.
- Eligible cells were stochastically thinned to a target of 2,000 counts per cell using binomial count thinning.
- Downsampling was repeated 20 times with random seed 42026.
- Gene detection was summarized separately for EGFP-positive and EGFP-negative cells across repeats.
- This procedure is depth matching, not normalization, integration, module scoring, or differential-expression testing.
- Group retention was reported because eligibility differed between EGFP-positive and EGFP-negative cells.

## D20-D — GSE311198 feasibility and methodological limitations

- Audited the GEO series, GSM, BioSample, SRA experiment, and filtered 10x matrix.
- Evaluated EGFP, Sprr1a, and selected ADI-context marker detection at the cell level.
- Performed a technical depth-sensitivity analysis using stochastic count thinning to 2,000 counts per eligible cell, repeated 20 times.
- Reported eligibility and retention separately for EGFP-positive and EGFP-negative cells.
- No biological-replicate-level differential expression, inferential testing, integration, or independent validation was performed.
- Animal-level replication and pooling structure remain unresolved.
- The dataset is retained as supporting reporter-associated evidence only.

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


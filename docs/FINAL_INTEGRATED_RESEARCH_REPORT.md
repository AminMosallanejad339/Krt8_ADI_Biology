# Molecular Program Characterization of Krt8⁺ Alveolar Differentiation Intermediate Cells During Lung Injury and Repair

## Organization and Temporal Dynamics of AT1 Differentiation-Associated, Interferon-Associated, and Maladaptive Remodeling-Associated Transcriptional Programs

**Final Integrated Research Report — Phase II**

---

## Abstract

### Background

Krt8-expressing alveolar differentiation intermediate (ADI) cells have been described during lung injury and repair. However, the transcriptional organization of these cells and the relationship between differentiation-associated, interferon-associated, and maladaptive remodeling-associated programs remain incompletely characterized. In particular, the coexistence of these programs should not be interpreted as evidence that individual cells have reached a particular regenerative or pathological fate.

### Objective

This study investigated how AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated transcriptional programs are distributed and co-organized within the Krt8⁺ ADI compartment during lung injury and repair. A secondary objective was to examine whether selected program-level patterns could be explored in an independent reporter-associated mouse dataset and a human pulmonary fibrosis dataset.

### Methods

Three publicly available single-cell RNA-sequencing datasets were evaluated.

1. **GSE141259** was used as the primary discovery dataset. The analysis focused on 2,388 cells annotated as Krt8⁺ ADI in the high-resolution dataset.
2. **GSE311198** was evaluated as a supporting reporter-associated dataset containing Sprr1a-EGFP-enriched cells.
3. **GSE135893** was used for exploratory cross-species assessment in human lung epithelial cells, with the primary comparison restricted to Vanderbilt IPF and control samples.

Raw count matrices and metadata were audited before downstream analysis. Gene-program scores were calculated after library-size normalization and log transformation. Robustness and temporal patterns were examined descriptively. No cell-level inferential testing was performed.

### Results

In GSE141259, the three transcriptional programs showed different degrees of robustness across alternative gene-set definitions. Spearman correlations between core and extended scores were 0.778 for AT1 differentiation-associated, 0.514 for interferon-associated, and 0.951 for remodeling-associated programs. The AT1 core score showed a positive descriptive association with injury time at the sample level, whereas interferon and remodeling core scores showed no comparably consistent temporal trend.

GSE311198 contained 11,846 cells, including 369 EGFP-positive cells. EGFP positivity was associated with substantially greater library depth than EGFP negativity. Although several ADI-associated and remodeling-associated genes were detected more frequently in EGFP-positive cells, the depth imbalance and limited sample structure prevented this dataset from providing independent validation or inferential evidence.

In the human GSE135893 dataset, the primary Vanderbilt comparison included seven IPF and seven control Sample_Name groups. AT1 differentiation-associated scores were descriptively lower in IPF, interferon-associated scores were very similar between groups, and remodeling-associated scores were higher in IPF. The direction of the remodeling-associated difference was relatively stable across preprocessing sensitivity scenarios. The magnitude of the AT1-associated difference was more sensitive to sample composition.

### Conclusion

The results support a heterogeneous and multidimensional transcriptional organization of Krt8⁺ ADI-associated states rather than a single uniform transcriptional trajectory. AT1 differentiation-associated, interferon-associated, and remodeling-associated programs exhibit distinct patterns across the examined datasets. The human analysis is strictly contextual and descriptive: it compares selected epithelial gene-program scores in Vanderbilt IPF and control samples, without inferential testing or direct identification of human Krt8⁺ ADI-equivalent cells. It does not establish equivalent cell identity, cell fate, or causal mechanisms across species. Confirmation will require clearly established biological replication and appropriately designed sample-level statistical analyses.

---

# 1. Introduction

Alveolar epithelial injury and repair involve changes in cellular identity and transcriptional state. Following injury, alveolar epithelial cells may enter transitional states characterized by expression of genes associated with stress responses, epithelial remodeling, and differentiation.

Krt8⁺ alveolar differentiation intermediate (ADI) cells have been described as part of this injury-associated epithelial response. Their presence raises important questions about the organization of transcriptional programs within the ADI compartment.

Three broad transcriptional dimensions are particularly relevant:

- **AT1 differentiation-associated programs**, representing expression of genes associated with alveolar type 1 epithelial characteristics.
- **Interferon-associated programs**, representing expression of genes associated with interferon-responsive transcription.
- **Maladaptive remodeling-associated programs**, representing expression of genes associated with epithelial remodeling and injury-associated processes that may occur during persistent or maladaptive repair.

These dimensions should not be assumed to be mutually exclusive. Their expression may vary across cells and samples, and the presence of a transcriptional program does not necessarily establish a corresponding functional state or eventual cell fate.

The interpretation of these programs also requires care. Expression of AT1-associated genes does not demonstrate successful AT1 regeneration. Similarly, expression of remodeling-associated genes does not independently establish pathological remodeling, and interferon-associated expression does not necessarily indicate a specific upstream signaling mechanism.

This study therefore focuses on the distribution and organization of transcriptional programs rather than assigning definitive regenerative or pathological identities to individual cells.

## 1.1 Central research question

How are AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated transcriptional programs distributed and co-organized within the Krt8⁺ ADI compartment during lung injury and repair?

## 1.2 Specific objectives

1. Characterize the expression of three transcriptional programs in Krt8⁺ ADI cells in the primary mouse dataset.
2. Assess the robustness of program scores to alternative gene-set definitions.
3. Describe temporal patterns in sample-level program scores.
4. Evaluate the feasibility and limitations of a Sprr1a-EGFP reporter-associated mouse dataset as supporting evidence.
5. Explore program-level patterns in human IPF epithelial cells and compare them descriptively with human controls.
6. Identify the biological and technical limitations that constrain interpretation and future statistical testing.

---

# 2. Materials and Methods

## 2.1 Study design and datasets

Three publicly available datasets were examined.

| Dataset | Species | Role in this study |
|---|---|---|
| GSE141259 | Mouse | Primary discovery dataset |
| GSE311198 | Mouse | Supporting reporter-associated dataset |
| GSE135893 | Human | Exploratory cross-species comparison |

The datasets were analyzed separately. They were not treated as interchangeable biological experiments, and no direct cell-level integration was used to claim equivalence between mouse and human cell populations.

## 2.2 Primary dataset: GSE141259

The high-resolution dataset from GSE141259 contained:

- 32,559 cells
- 24,051 genes
- 32 sample identifiers
- 18 recorded time-point categories

The raw count matrix, barcode file, and cell metadata were examined for structural consistency.

The matrix contained nonnegative integer counts. Gene and barcode identifiers were unique, and the barcode ordering matched the metadata exactly.

The metadata contained 32 unique sample identifiers and 32 unique study identifiers. These identifiers showed a one-to-one mapping. However, the available metadata did not establish that each identifier represented an independent animal. Consequently, the number of independent biological replicates could not be confirmed.

### ADI cell selection

The primary ADI population was defined using the conservative annotation:

`cell_type == "Krt8+ ADI"`

This yielded 2,388 cells.

An alternative annotation, `meta_celltype == "Krt8 ADI"`, identified 2,417 cells. The two annotations were not silently combined. The primary analysis retained the more conservative annotation.

Genes associated with ADI identity and selection context, including Krt8, Krt18, Krt19, Cldn4, and Sprr1a, were excluded from the three downstream program signatures to reduce circular interpretation.

### Quality control

Raw count integrity and metadata consistency were evaluated before downstream scoring.

No global QC filtering threshold was imposed in the primary analysis. A descriptive inspection identified a limited number of cells with potentially unusual QC characteristics, but these observations were not used to justify undocumented cell removal.

The metadata field `n_counts` did not agree with raw matrix library sizes and was therefore not treated as a substitute for raw count-derived library size.

## 2.3 Mouse transcriptional programs

Three gene programs were defined before scoring.

### AT1 differentiation-associated program

Core genes:

- Ager
- Pdpn
- Hopx
- Aqp5
- Cav1

Extended genes:

- Clic5
- Emp2
- Igfbp2
- Rtkn2
- Gata6

### Interferon-associated program

Core genes:

- Isg15
- Ifit1
- Ifit3
- Mx2
- Stat1
- Irf7

Extended genes:

- Ifit2
- Mx1
- Oas1a
- Oas1g
- Rsad2
- Usp18
- Stat2
- Ifitm3
- Bst2
- Gbp2
- Gbp3

### Remodeling-associated program

Core genes:

- Ctgf
- Itgb6
- Areg
- Hbegf
- Edn1
- Lgals3

Extended genes:

- Mmp7
- Serpine1
- Timp1
- Fn1
- Cthrc1
- Il11
- Il11ra1

The three programs were analyzed separately. Il11 and Il11ra1 were treated as distinct genes, and the presence of either was not interpreted as direct evidence of pathway activation.

## 2.4 Program scoring in GSE141259

Counts were normalized to a total of 10,000 counts per cell and log-transformed using `log1p`.

Gene-program scores were calculated using Scanpy's `score_genes` implementation with:

- `ctrl_size = 50`
- `n_bins = 25`
- `random_state = 42`

Core and extended signatures were scored separately.

The resulting scores were used for descriptive assessment of cell-level distributions, sample-level summaries, robustness, and temporal patterns.

## 2.5 Supporting mouse dataset: GSE311198

GSE311198 contained a filtered single-cell gene-expression matrix associated with an AAV-Sprr1a reporter experiment.

The available dataset included:

- 11,846 cells
- 19,071 features
- One GEO sample record
- One BioSample record

EGFP was detected in 369 cells, representing approximately 3.11% of the dataset. Sprr1a was detected in 30 cells, and Krt8 was detected in 794 cells.

Only seven cells were both EGFP-positive and Sprr1a-positive.

**Given only seven double-positive cells in the analyzed expression matrix, this dataset cannot validate the Sprr1a-reporter relationship to the ADI compartment in this analysis.** The original reporter study provides important biological context, but the present matrix-level detection results are too sparse to independently confirm that relationship. Here, GSE311198 is reported as a technical observation about reporter detection and sequencing depth, not as independent validation of the full Krt8⁺ ADI compartment.

EGFP-positive cells had substantially higher median library size than EGFP-negative cells:

- EGFP-positive median counts: 12,852
- EGFP-negative median counts: 2,224

A depth-matched descriptive comparison was conducted using repeated subsampling. The target was 2,000 cells per group, with 20 repetitions and random seed 42026. Replicate-level numerical results are not presented in this report; therefore, no claim is made that subsampling did or did not change the interpretation.

This analysis was used to evaluate feasibility and descriptive gene-detection patterns, not to perform differential-expression testing or establish independent biological replication.

## 2.6 Human dataset: GSE135893

The human GSE135893 dataset contained 114,396 annotated cells and 33,694 genes.

The metadata included:

- 57,682 IPF cells
- 31,644 control cells
- 8,638 NSIP cells
- 7,535 chronic hypersensitivity pneumonitis cells
- 4,891 sarcoidosis cells
- 4,006 ILD cells

The dataset included 30 unique `Sample_Name` values and 43 unique `orig.ident` values.

Multiple `orig.ident` values occurred within some `Sample_Name` groups. These were treated as library- or biopsy-level identifiers rather than automatically considered independent biological replicates.

### Primary human comparison

The primary comparison was restricted to Vanderbilt IPF and Vanderbilt control samples to reduce confounding between diagnosis and sample source.

The selected groups contained:

- 7 Vanderbilt IPF Sample_Name groups
- 7 Vanderbilt control Sample_Name groups

The primary analysis included 28,120 epithelial cells.

Other disease groups and sample sources were not incorporated into the primary comparison. The full cohort was retained for descriptive context.

### Human gene programs

Human orthologous gene symbols were evaluated for availability and detection.

The core signatures were:

**AT1-associated:** AGER, PDPN, HOPX, AQP5, CAV1

**Interferon-associated:** ISG15, IFIT1, IFIT3, MX2, STAT1, IRF7

**Remodeling-associated:** CTGF, ITGB6, AREG, HBEGF, EDN1, LGALS3

The extended signatures were considered exploratory because several genes showed low or uneven detection across samples.

The selected human core genes were present and detected in the dataset.

### Human program scoring

Counts were normalized to 10,000 counts per cell and log-transformed.

Program scores were calculated with Scanpy's `score_genes` using:

- `ctrl_size = 50`
- `n_bins = 25`
- `random_state = 42026`

Cell-level scores were summarized at the `Sample_Name` level using sample medians and means.

The primary descriptive group summaries used the median of sample-level medians.

## 2.7 Sensitivity analysis

Human preprocessing sensitivity was evaluated by independently repeating normalization and scoring from raw counts under four scenarios:

1. All 14 primary Vanderbilt samples.
2. Excluding VUILD59.
3. Excluding VUHD69.
4. Excluding both VUILD59 and VUHD69.

The exclusion scenarios were designed to examine the influence of a very large IPF sample and a very small control sample.

Because normalization and control-gene selection were recalculated in each scenario, absolute scores were not interpreted as directly comparable across scenarios. The primary comparison was the within-scenario difference between IPF and control sample-level summaries.

## 2.8 Statistical interpretation

The analyses were descriptive and exploratory.

No cell-level inferential tests were performed. The available metadata did not establish the independence of all biological samples, which is essential for defensible sample-level statistical inference.

Spearman correlations were used to describe temporal associations in GSE141259. These values were not interpreted as evidence of causal relationships.

Pseudotime, cell-cell communication, and transcriptional program scores were not treated as direct measurements of cell fate, pathway activity, or successful regeneration.

---

# 3. Results

## 3.1 GSE141259 data integrity and ADI population

The primary dataset passed the principal structural checks.

The matrix contained 32,559 cells and 24,051 genes. Barcode and metadata alignment was exact, with no duplicate gene or barcode identifiers.

The primary annotation identified 2,388 Krt8⁺ ADI cells.

The alternative annotation identified 2,417 cells, with 29 cells present only in the alternative annotation. This difference reinforces the importance of retaining the conservative annotation for the primary analysis.

The sample-to-identifier mapping was one-to-one. However, the available metadata did not independently verify animal-level biological replication.

ADI cell abundance was uneven across time points. Several time points had only one recorded sample, and some late time points had limited ADI cell numbers. In particular, the day 28 group contained only 48 ADI cells.

These limitations were considered in interpreting temporal patterns.

## 3.2 Robustness of transcriptional program definitions

The relationship between core and extended gene-program scores differed across the three programs. These are **within-program** comparisons (core versus extended definitions of the same program), not correlations between different biological programs.

| Program | Spearman correlation between core and extended scores |
|---|---:|
| AT1 differentiation-associated | 0.778 |
| Interferon-associated | 0.514 |
| Remodeling-associated | 0.951 |

The remodeling-associated program showed the strongest within-program agreement between its core and extended definitions (ρ = 0.951). This should not be confused with the much weaker **cross-program** association between AT1 core and remodeling core scores (ρ = 0.074), which asks a different question: whether two distinct programs covary across cells.

The AT1-associated program showed substantial but lower agreement.

The interferon-associated program showed the weakest agreement, suggesting greater sensitivity to gene-set composition.

These results indicate that the three programs differ in their robustness to alternative signature definitions. They do not establish that one program is biologically more important than another.

## 3.3 Sample-level organization of programs

Cell-level pooled correlations between program scores were weak and were not treated as evidence of a stable cell-level relationship.

Exploratory sample-level analysis suggested that the relationship between interferon-associated and remodeling-associated scores could vary across samples. In the subset of samples with at least 20 ADI cells, the association was negative.

This pattern should be interpreted cautiously because the number of samples was limited and the biological independence of sample identifiers was not established.

The findings are more consistent with variable transcriptional organization across samples than with a single uniform relationship between the three programs.

## 3.4 Temporal patterns in GSE141259

Temporal analyses were conducted using sample-level median program scores.

For numeric injury time, 29 samples were available.

The Spearman correlations between time and sample-level median scores were:

| Program | Core, all samples | Core, ≥20 ADI cells | Extended, all samples | Extended, ≥20 ADI cells |
|---|---:|---:|---:|---:|
| AT1-associated | 0.653 | 0.519 | 0.811 | 0.739 |
| Interferon-associated | -0.054 | -0.222 | -0.114 | -0.141 |
| Remodeling-associated | 0.075 | 0.081 | 0.278 | 0.322 |

The AT1-associated program showed the clearest positive descriptive association with injury time.

This pattern was also present when restricting the analysis to samples with at least 20 ADI cells, although the correlation was weaker.

The interferon-associated core score did not show a consistent positive temporal association.

The remodeling-associated core score showed little temporal association in this analysis.

These observations are compatible with a temporal increase in AT1 differentiation-associated transcriptional features within the ADI compartment. However, they do not establish that individual cells progressively differentiate into AT1 cells.

The temporal analysis is limited by uneven sample representation, small numbers of samples at several time points, and unresolved animal-level replication.

## 3.5 Feasibility assessment of GSE311198

GSE311198 contained 11,846 cells and 19,071 features.

EGFP was detected in 369 cells, approximately 3.11% of the dataset. Sprr1a was detected in 30 cells, while Krt8 was detected in 794 cells.

The overlap between EGFP-positive and Sprr1a-positive cells was limited: only seven cells were positive for both.

This observation demonstrates that EGFP positivity and Sprr1a detection were not interchangeable in the available matrix.

EGFP-positive cells also had substantially higher library sizes than EGFP-negative cells. This imbalance represents an important technical consideration because higher sequencing depth can increase the probability of detecting genes.

In the depth-matched descriptive analysis, several genes were more frequently detected in EGFP-positive cells, including:

- Krt8
- Krt18
- Krt19
- Cldn4
- Ager
- Aqp5
- Lgals3
- Areg
- Itgb6
- Fn1
- Serpine1

Other genes showed greater detection in EGFP-negative cells, including Cav1, Hopx, Irf7, Stat1, Edn1, and Timp1.

These differences were descriptive and did not constitute differential-expression results.

Because the dataset contained only one GEO sample record and did not provide sufficient evidence of independent biological replication, it was not used for inferential validation.

### Interpretation

GSE311198 is useful as a supporting reporter-associated dataset for assessing the feasibility of examining Sprr1a-EGFP-enriched cells.

It cannot be interpreted as an independent validation of all Krt8⁺ ADI cells. Sprr1a-EGFP reporter positivity may identify an enriched subset rather than the entire ADI compartment.

## 3.6 Human epithelial program coverage

The human dataset contained 37,325 epithelial cells.

The primary Vanderbilt IPF/control comparison included 28,120 epithelial cells.

All core genes in the three human signatures were represented in the dataset and detected.

However, detection prevalence varied across genes and samples.

The AT1 core genes were represented across all seven samples in both groups, although PDPN showed relatively low expression prevalence.

The interferon core genes were generally represented across samples, but IFIT3, ISG15, and MX2 showed incomplete detection in some control samples.

The remodeling core genes were broadly represented, although HBEGF was not detected in every control sample.

Several extended remodeling genes, including CTHRC1, IL11, and SERPINE1, showed low or uneven sample-level detection. Therefore, the core signatures were retained for the main human analysis, while extended signatures were considered exploratory.

## 3.7 Human epithelial program scores: IPF versus control

The primary human comparison produced the following descriptive results. The table reports the median of sample-level medians for seven provisional Sample_Name groups per diagnosis; it is not a cell-level inferential comparison. The IPF-minus-control differences in the all-sample scenario were −0.0929 for AT1, +0.0003 for IFN, and +0.0442 for remodeling. These are descriptive contrasts only.

| Program | Control median of sample medians | IPF median of sample medians |
|---|---:|---:|
| AT1-associated | -0.0295 | -0.1224 |
| Interferon-associated | -0.0524 | -0.0521 |
| Remodeling-associated | 0.1128 | 0.1570 |

### AT1 differentiation-associated program

The median sample-level AT1-associated score was lower in IPF than in control samples.

However, the distribution across samples was heterogeneous. Some IPF samples showed positive scores, while others showed substantially negative scores.

The difference should therefore be interpreted as a descriptive group-level pattern rather than a uniform characteristic of all IPF epithelial samples.

### Interferon-associated program

The interferon-associated scores were very similar between the two groups.

The median sample-level values were nearly identical, suggesting no clear descriptive separation between IPF and control samples in this analysis.

### Remodeling-associated program

The median remodeling-associated score was higher in IPF than in controls.

The magnitude of this pattern varied across samples. Some IPF samples showed particularly high scores, indicating substantial between-sample heterogeneity.

These scores reflect relative transcriptional expression patterns, not direct measurements of tissue fibrosis, pathway activation, or pathological cell fate.

## 3.8 Human preprocessing sensitivity

The IPF-control differences were examined under four independent preprocessing scenarios.

The following table reports the difference between the IPF and control median sample-level scores within each scenario.

| Scenario | AT1-associated difference | Interferon-associated difference | Remodeling-associated difference |
|---|---:|---:|---:|
| All samples | -0.0929 | +0.0003 | +0.0442 |
| Excluding VUILD59 | -0.1565 | +0.0044 | +0.0363 |
| Excluding VUHD69 | -0.1474 | +0.0012 | +0.0330 |
| Excluding both | -0.2439 | +0.0079 | +0.0359 |

The direction of the AT1-associated difference remained negative in all four scenarios. However, its magnitude changed substantially with sample composition.

The interferon-associated difference remained small across all scenarios.

The remodeling-associated difference remained positive and relatively stable across all four scenarios.

### Interpretation

The human sensitivity analysis suggests that the remodeling-associated group difference is comparatively stable to the tested sample exclusions.

The AT1-associated difference is directionally consistent but more sensitive in magnitude to sample composition.

The interferon-associated program shows little descriptive separation between groups.

These findings remain exploratory because the independence of the biological samples has not been conclusively established and no inferential tests were performed.

---

# 4. Discussion

## 4.1 Main findings

This study examined three transcriptional dimensions associated with Krt8⁺ ADI states during lung injury and repair.

The principal findings are:

1. The AT1 differentiation-associated program showed the clearest descriptive positive temporal association in the primary mouse dataset.
2. The interferon-associated program showed weaker robustness to alternative gene-set definitions and no clear temporal trend in the primary analysis.
3. The remodeling-associated program showed high agreement between core and extended definitions, but little temporal association in the primary mouse analysis.
4. The supporting Sprr1a-EGFP dataset demonstrated technical and biological limitations that prevent its use as independent validation.
5. In human epithelial cells, IPF samples showed descriptively lower AT1-associated scores, similar interferon-associated scores, and higher remodeling-associated scores compared with Vanderbilt controls.
6. The remodeling-associated human difference was relatively stable across the tested preprocessing sensitivity scenarios, whereas the magnitude of the AT1-associated difference was more sensitive to sample composition.

Together, these findings support a multidimensional interpretation of ADI-associated transcriptional states.

## 4.2 ADI-associated transcriptional heterogeneity

The results do not support treating the Krt8⁺ ADI compartment as a single homogeneous transcriptional state. The three programs showed different degrees of robustness and different temporal patterns.

Importantly, weak linear correlation between distinct program scores does not exclude a bimodal or multimodal structure in which subsets of cells express different programs at high levels. Such structure cannot be resolved by pairwise correlation alone and requires dedicated subclustering, mixture modelling, and stability assessment. This is directly aligned with the biological heterogeneity question motivating the project.

In particular, the interferon-associated program was more sensitive to alternative gene-set definitions than the remodeling-associated program.

This difference emphasizes the importance of evaluating signature robustness before assigning biological meaning to score differences.

A single aggregate ADI score would likely obscure these distinct dimensions.

## 4.3 Interpretation of AT1-associated expression

The positive temporal association of the AT1-associated program in GSE141259 is compatible with increasing expression of AT1-associated transcriptional features over the examined injury time course.

However, this observation does not demonstrate successful alveolar regeneration.

AT1-associated gene expression can occur in transitional or stressed epithelial states without proving terminal differentiation or functional restoration.

Longitudinal lineage tracing, functional assessment, or other direct evidence of cell fate would be required to establish successful regeneration.

## 4.4 Interpretation of interferon-associated expression

The interferon-associated program showed comparatively weak temporal association in the primary dataset and nearly identical median scores in the human IPF and control groups.

The moderate correlation between core and extended mouse signatures suggests that the score may depend more strongly on gene-set composition than the remodeling-associated program.

The current data do not establish whether interferon-associated transcription is transient, persistent, restricted to particular ADI subsets, or influenced by other cellular and tissue-level factors.

## 4.5 Interpretation of remodeling-associated expression

The remodeling-associated program showed high agreement between its core and extended mouse definitions.

In the human comparison, remodeling-associated scores were higher in IPF than in control samples, and the direction of this difference remained consistent across the tested sensitivity scenarios.

This is compatible with enrichment of remodeling-associated transcriptional features in IPF epithelial cells.

However, transcriptional expression of genes such as CTGF, ITGB6, AREG, HBEGF, EDN1, and LGALS3 does not directly demonstrate pathway activation or pathological cell fate.

The results should therefore be interpreted as evidence of a relative transcriptional pattern rather than proof of maladaptive remodeling.

## 4.6 Cross-species interpretation

The human analysis provides an exploratory opportunity to examine whether selected transcriptional patterns are also observed in human pulmonary fibrosis.

The results suggest that the three programs do not behave identically in the human comparison:

- AT1-associated expression was descriptively lower in IPF.
- Interferon-associated expression was similar between groups.
- Remodeling-associated expression was descriptively higher in IPF.

These findings may be relevant to understanding epithelial transcriptional changes in pulmonary fibrosis.

Nevertheless, cross-species similarity at the level of gene-program scores does not establish equivalent cell identity, developmental origin, or cell fate.

Human epithelial cell annotations and mouse ADI annotations are not interchangeable. The human analysis should therefore be described as a program-level comparison, not direct validation of mouse ADI cell identity.

## 4.7 Strengths

The study has several strengths:

- Raw count and metadata integrity were evaluated before downstream analysis.
- The primary ADI population was defined conservatively.
- ADI identity genes were excluded from downstream signatures to reduce circularity.
- Core and extended gene-program definitions were evaluated separately.
- Sample-level summaries were emphasized over pooled cell-level comparisons.
- The human analysis used a source-restricted primary comparison to reduce diagnosis-source confounding.
- Human preprocessing sensitivity was performed by recalculating normalization and scoring from raw counts in each scenario.
- Limitations of the reporter-associated dataset were explicitly assessed rather than assuming it provided independent validation.

## 4.8 Limitations

1. **Biological replication:** The available metadata did not conclusively establish animal-level independence for GSE141259; patient-level independence in GSE135893 also requires confirmation.
2. **Uneven temporal representation:** ADI cell counts and sample numbers vary across injury days; day 36 contains 14 ADI cells across two samples and day 54 contains only 3 ADI cells in one sample.
3. **Reporter detection and depth:** GSE311198 contains one GEO sample record, a marked library-depth imbalance, and only seven EGFP⁺/Sprr1a⁺ cells in the analyzed matrix.
4. **Gene-program scoring:** Scores depend on gene-set composition, normalization, expression prevalence, and control-gene selection; they are not direct measures of pathway activity or fate.
5. **No inferential testing:** No inferential tests were performed; cells were not treated as independent biological replicates.
6. **Human sample composition:** The primary human comparison contains seven provisional sample groups per diagnosis, and the magnitude of the AT1 contrast is sensitive to sample composition.
7. **Cross-species interpretation:** Human epithelial program scores do not establish equivalence to mouse Krt8⁺ ADI identity.
8. **No direct fate or functional evidence:** Expression scores cannot demonstrate successful AT1 regeneration, pathological fate, or causality.
9. **No dedicated subclustering yet:** Discrete versus continuous ADI heterogeneity has not been tested with clustering stability, mixture modelling, or sample recurrence.
10. **No pseudobulk differential-expression analysis:** Sample-level pseudobulk and pathway enrichment remain future work.
11. **Reporter subsampling results:** The depth-matched subsampling was performed, but replicate-level results are not reported here.
12. **Output provenance:** The committed mouse scoring script specifies seed 42; previously generated outputs should be regenerated or linked to run logs for strict computational provenance.

### Biological replication

The available metadata did not conclusively establish animal-level independence for GSE141259.

Similarly, `Sample_Name` in GSE135893 was used as a provisional sample-level unit, but patient-level independence was not independently confirmed.

This prevents strong inferential claims based on the current sample structure.

### Uneven temporal representation

The number of ADI cells and samples varied across time points in GSE141259.

Several time points had only one recorded sample, and some groups contained relatively few ADI cells.

Consequently, temporal associations may be influenced by sample composition and uneven representation.

### Reporter-associated dataset limitations

GSE311198 contained only one GEO sample record.

EGFP-positive cells also had substantially greater library depth than EGFP-negative cells, creating a technical imbalance.

The reporter-positive population cannot be assumed to represent all Krt8⁺ ADI cells.

### Gene-program scoring limitations

Gene-program scores are relative expression summaries.

They are affected by gene-set composition, normalization, expression prevalence, and control-gene selection.

They do not directly measure protein abundance, pathway activity, cellular function, or cell fate.

### Human sample composition

The primary human comparison included seven provisional sample groups per diagnosis.

The exclusion sensitivity analysis demonstrated that sample composition influenced the magnitude of some score differences.

In particular, the very small control sample VUHD69 and the large IPF sample VUILD59 were important considerations.

### Lack of inferential testing

No cell-level inferential tests were performed.

Without confirmed biological replication and a defensible sample-level statistical design, formal significance testing would risk pseudoreplication and overinterpretation.

### Cross-species differences

Mouse and human cell annotations, experimental contexts, and tissue sampling strategies differ.

Program-level comparison cannot establish equivalent biological identities or developmental trajectories.

---

# 5. Overall Conclusion

The findings support a heterogeneous transcriptional organization of Krt8⁺ ADI-associated states during lung injury and repair.

AT1 differentiation-associated, interferon-associated, and remodeling-associated transcriptional programs showed distinct patterns in the primary mouse dataset.

The AT1-associated program displayed the clearest positive descriptive temporal association, whereas the interferon-associated and remodeling-associated core scores showed little temporal association in the current sample-level analysis.

The human epithelial comparison revealed a distinct pattern: lower AT1-associated scores, similar interferon-associated scores, and higher remodeling-associated scores in IPF relative to Vanderbilt controls. The remodeling-associated difference was comparatively stable across the tested preprocessing sensitivity scenarios.

The supporting Sprr1a-EGFP dataset was useful for feasibility assessment but did not provide independent validation.

Overall, the results favor a multidimensional model of injury-associated epithelial transcriptional states rather than a single uniform ADI trajectory.

The study does not establish that AT1-associated expression represents successful regeneration, that remodeling-associated expression proves pathological fate, or that mouse and human populations represent equivalent cell identities.

The most defensible conclusion is that these transcriptional programs show distinct and context-dependent distributions within injury-associated epithelial populations, warranting further investigation using confirmed biological replication and direct functional or lineage-based evidence.

---

# 6. Recommendations for Further Work

The following steps would strengthen the study:

1. **Confirm biological replication:** Obtain original study-level documentation to determine whether sample identifiers correspond to independent animals or patients.
2. **Strengthen sample-level inference:** Once biological replication is confirmed, use sample-level statistical models rather than treating individual cells as independent observations.
3. **Evaluate ADI heterogeneity:** Investigate whether distinct combinations of AT1, interferon, and remodeling-associated expression define reproducible ADI subgroups.
4. **Assess gene-level contributions:** Identify which genes drive the program-level patterns and whether results are robust to individual gene removal.
5. **Improve human sensitivity analysis:** Examine the influence of sample composition and epithelial subtype composition using prespecified sample-level approaches.
6. **Use direct biological validation:** Where possible, evaluate protein expression, spatial localization, lineage tracing, or functional regeneration outcomes.
7. **Preserve interpretive distinctions:** Continue distinguishing transcriptional association from pathway activation, cell identity, and eventual cell fate.

---

# 7. Data and Reproducibility

The project used publicly available datasets:

- **Phase II repository:** https://github.com/AminMosallanejad339/Krt8_ADI_Biology
- **Phase I repository (methodological sensitivity analysis):** https://github.com/AminMosallanejad339/Krt8-ADI-Sensitivity-Analysis

The primary mouse scoring script (scripts/score_adi_gene_programs.py) explicitly defines SEED = 42 and passes it to scanpy.tl.score_genes. This resolves the mouse scoring-seed documentation discrepancy for the committed workflow. The human scoring and GSE311198 subsampling analyses use seed 42026 in their respective workflows; these values should not be conflated.

The script setting confirms the committed workflow configuration. If strict provenance of previously generated output files is required, the outputs should be regenerated from the committed script or matched to an archived run log.

- GSE141259 — primary mouse discovery dataset.
- GSE311198 — supporting mouse reporter-associated dataset.
- GSE135893 — human IPF dataset.

Raw count matrices were preserved. Processed AnnData objects were created for analysis, and the primary data-integrity checks were documented.

The existing project scripts, tables, figures, and audit reports provide the computational basis for reproducing the analyses.

The analysis environment used the existing `karimoon` Conda environment. No unnecessary environment replacement was required.

The final project should preserve the distinction between:

- Raw downloaded data.
- Processed count matrices.
- Cell-level score outputs.
- Sample-level summaries.
- Descriptive figures.
- Audit reports and methodological decisions.

All future modifications should be documented, and raw input data should remain unchanged.

---



## Figure files

The following publication-style PNGs are committed in the Phase II repository:

**Figure 1.** Cell-level distributions of the three gene-program scores.  
![Figure 1](https://raw.githubusercontent.com/AminMosallanejad339/Krt8_ADI_Biology/main/results/figures/01_cell_score_distributions_redesigned.png)

**Figure 2.** Relationships among gene-program scores.  
![Figure 2](https://raw.githubusercontent.com/AminMosallanejad339/Krt8_ADI_Biology/main/results/figures/02_cell_program_correlations_redesigned.png)

**Figure 3.** Program correlation heatmaps.  
![Figure 3](https://raw.githubusercontent.com/AminMosallanejad339/Krt8_ADI_Biology/main/results/figures/03_program_correlation_heatmaps_redesigned.png)

**Figure 4.** Sample-level temporal patterns; PBS controls are excluded from the numeric injury-time analysis.  
![Figure 4](https://raw.githubusercontent.com/AminMosallanejad339/Krt8_ADI_Biology/main/results/figures/04_temporal_sample_score_patterns_redesigned.png)

**Figure 5.** Comparison of per-day sample-level mean and median summaries.  
![Figure 5](https://raw.githubusercontent.com/AminMosallanejad339/Krt8_ADI_Biology/main/results/figures/05_mean_median_comparison_redesigned.png)

# 8. Final Scientific Statement

This project provides an exploratory, reproducible framework for examining the organization of AT1 differentiation-associated, interferon-associated, and remodeling-associated transcriptional programs in Krt8⁺ ADI-associated epithelial populations.

Its principal contribution is the separation of these transcriptional dimensions, evaluation of their robustness, and cautious comparison across mouse injury and human pulmonary fibrosis datasets.

The findings generate biologically relevant hypotheses about epithelial-state heterogeneity and remodeling-associated transcription in lung injury. They do not establish definitive cell-fate transitions or causal mechanisms.

Further progress depends primarily on confirmation of biological replication and validation using independent biological or functional evidence.


# 9. References

1. Strunz M, Simon LM, Ansari M, et al. **Alveolar regeneration through a Krt8+ transitional stem cell state that persists in human lung fibrosis.** *Nature Communications*. 2020;11:3559. doi:10.1038/s41467-020-17358-3. (Primary biological description of Krt8⁺ ADI; source study associated with GSE141259.)
2. Habermann AC, Gutierrez AJ, Bui LT, et al. **Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis.** *Science Advances*. 2020;6(28):eaba1972. doi:10.1126/sciadv.aba1972. (Source study associated with GSE135893.)
3. Peng F, Jiang C, Zheng Z, et al. **Transcriptomic signature-guided depletion of intermediate alveolar epithelial cells ameliorates pulmonary fibrosis in mice.** *Nature Communications*. 2026;17:1636. PMID: 40470235. (Source study associated with GSE311198.)
4. Wolf FA, Angerer P, Theis FJ. **SCANPY: large-scale single-cell gene expression data analysis.** *Genome Biology*. 2018;19:15. doi:10.1186/s13059-017-1382-0.
5. Scanpy documentation. scanpy.tl.score_genes. https://scanpy.readthedocs.io/ (accessed 18 December 2026).
6. NCBI Gene Expression Omnibus. GSE141259, GSE311198, and GSE135893. https://www.ncbi.nlm.nih.gov/geo/.

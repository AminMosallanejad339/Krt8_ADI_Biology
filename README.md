# Molecular Program Characterization of Krt8⁺ Alveolar Differentiation Intermediate Cells During Lung Injury and Repair

**Organization and Temporal Dynamics of AT1 Differentiation-Associated, Interferon-Associated, and Maladaptive Remodeling-Associated Transcriptional Programs**

---

**Last updated:** 18 December 2026  
**Phase:** II — exploratory biological analysis

## Project overview

This project investigates the transcriptional heterogeneity of Krt8⁺ alveolar differentiation intermediate (ADI) cells during lung injury and repair. It focuses on three expression-based program domains:

1. **AT1 differentiation-associated** — genes associated with alveolar type 1 epithelial characteristics.
2. **Interferon-associated** — interferon-stimulated and immune-response-related genes.
3. **Maladaptive remodeling-associated** — genes associated with epithelial remodeling and injury-associated responses.

The central question is:

> How are AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated transcriptional programs distributed and co-organized within the Krt8⁺ ADI compartment during lung injury?

The project treats these programs as separately measured transcriptional features. It does not assume that they define mutually exclusive cell states or establish cell fate.

> **📄 Full report:** This README provides a summary. The complete integrated research report — including full methods, sensitivity analyses, the status of proposed analyses, and detailed limitations — is available at [`docs/FINAL_INTEGRATED_RESEARCH_REPORT.md`](docs/FINAL_INTEGRATED_RESEARCH_REPORT.md).
>
> **Known limitations:** Open methodological questions, analysis decisions, and unresolved constraints are documented in [`docs/decision_log.md`](docs/decision_log.md), [`docs/methods.md`](docs/methods.md), and the limitations section of the [full report](docs/FINAL_INTEGRATED_RESEARCH_REPORT.md). No GitHub Issue #1 is currently available in this repository; this README therefore does not link to a placeholder issue.

## Research framework

### Phase I — Methodological foundation

**Sensitivity Analysis of Krt8⁺ ADI Cell Population Stability in Pulmonary Fibrosis scRNA-seq Data**

Phase I established the methodological foundation for identifying and evaluating the stability of Krt8⁺ ADI populations in GSE141259. Phase I code is maintained in a separate repository: [`Krt8-ADI-Sensitivity-Analysis`](https://github.com/AminMosallanejad339/Krt8-ADI-Sensitivity-Analysis).

### Phase II — Biological exploration

Phase II extends the work from population identification to the distribution, relationships, and temporal patterns of transcriptional programs within the Krt8⁺ ADI compartment.

The analysis is exploratory. Expression of AT1-associated genes is not proof of successful regeneration; interferon-associated expression is not by itself proof of active pathway signaling; and remodeling-associated expression does not establish irreversible pathology or cell fate.

## Datasets and analytical roles

| Dataset                                                      | Role in this project                                         |
| ------------------------------------------------------------ | ------------------------------------------------------------ |
| [GSE141259](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE141259) | Primary discovery dataset and main source for Krt8⁺ ADI temporal analysis |
| [GSE311198](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE311198) | Supporting exploratory analysis of reporter-associated cells |
| [GSE135893](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135893) | Human IPF cross-species contextual analysis                  |

**Dataset interpretation**

- **GSE141259** is the primary discovery dataset. The primary expression matrix contains **32,559 cells and 24,051 genes**. The conservative Krt8⁺ ADI-like annotation includes **2,388 cells**; an alternative annotation includes **2,417 cells** (29 cells not in the conservative set).
- **GSE311198** is a reporter-associated supporting dataset, **not** an independent validation cohort. It contains **11,846 cells and 19,071 features**. EGFP was detected in **369 cells (3.11%)**, Sprr1a in 30 cells, and Krt8 in 794 cells; only **seven cells** were both EGFP-positive and Sprr1a-positive. Sprr1a-EGFP labels a subset of Krt8⁺ ADI cells and should not be interpreted as labeling all ADI cells. Reporter-positive cells had a higher median library size than reporter-negative cells (**12,852 vs 2,224**), indicating an important sequencing-depth consideration. The dataset has a **single GEO sample record**.
- **GSE135893** provides human disease context. It contains **114,396 annotated cells and 33,694 genes**. The primary descriptive comparison focuses on IPF and control epithelial cells (**28,120 cells across seven `Sample_Name` groups per diagnosis**). Cross-species expression similarity does not establish equivalent cell identity or cell fate.
- Available sample identifiers do not establish animal-level biological independence for all mouse samples. In the human metadata, multiple `orig.ident` values occur within some `Sample_Name` groups.

## Transcriptional program definitions

Predefined core and extended gene sets were scored separately. ADI identity-associated genes (`Krt8`, `Krt18`, `Krt19`, `Cldn4`, and `Sprr1a`) are excluded from these program scores to avoid using population-defining markers as independent evidence of biological state.

### Mouse programs

**AT1 differentiation-associated**

- **Core:** `Ager`, `Pdpn`, `Hopx`, `Aqp5`, `Cav1`
- **Extended additions:** `Clic5`, `Emp2`, `Igfbp2`, `Rtkn2`, `Gata6`

**Interferon-associated**

- **Core:** `Isg15`, `Ifit1`, `Ifit3`, `Mx2`, `Stat1`, `Irf7`
- **Extended additions:** `Ifit2`, `Mx1`, `Oas1a`, `Oas1g`, `Rsad2`, `Usp18`, `Stat2`, `Ifitm3`, `Bst2`, `Gbp2`, `Gbp3`

**Maladaptive remodeling-associated**

- **Core:** `Ctgf`, `Itgb6`, `Areg`, `Hbegf`, `Edn1`, `Lgals3`
- **Extended additions:** `Mmp7`, `Serpine1`, `Timp1`, `Fn1`, `Cthrc1`, `Il11`, `Il11ra1`

### Human orthologous core genes (GSE135893)

- **AT1:** `AGER`, `PDPN`, `HOPX`, `AQP5`, `CAV1`
- **IFN:** `ISG15`, `IFIT1`, `IFIT3`, `MX2`, `STAT1`, `IRF7`
- **Remodeling:** `CTGF`, `ITGB6`, `AREG`, `HBEGF`, `EDN1`, `LGALS3`

## Selected results and figures

The five redesigned figures below are generated from the analysis outputs in this repository; they are not illustrative or simulated data. The primary cell-level score table contains **2,388 Krt8⁺ ADI cells**, and the sample-level score table contains **31 sample summaries**. All five PNG files have been verified at the paths shown under `results/figures/`.

Principal source tables:

- `results/tables/gene_program_scores/adi_cell_program_scores.csv` — cell-level core and extended scores, sample identifiers, and time-point metadata.
- `results/tables/gene_program_scores/adi_program_scores_by_sample.csv` — sample-level means, medians, and ADI cell counts.
- `results/tables/gene_program_score_robustness/cell_score_correlations_pooled.csv` — pooled-cell and within-sample-centered score correlations.
- `results/tables/temporal_pattern_analysis/exploratory_time_associations.csv` — descriptive sample-level associations with numeric injury time.

### 1. Cell-level distributions of transcriptional program scores

The six panels show the distributions of the three predefined core and extended gene-program scores across the 2,388 cells in the conservative primary Krt8⁺ ADI annotation. These plots describe cell-to-cell variation within the annotated compartment. Individual cells are not independent biological replicates, and the distributions should not be interpreted as population-level inferential evidence. These distributions do not establish discrete subpopulations without dedicated clustering, mixture modelling, or other formal heterogeneity analyses.

![Cell-level distributions of core and extended ADI program scores](results/figures/01_cell_score_distributions_redesigned.png)

### 2. Pairwise relationships among core program scores

Hexbin density plots show pairwise relationships among AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated core scores across individual ADI cells. The pooled-cell Spearman correlations are weak (**AT1–IFN: 0.081; AT1–remodeling: 0.074; IFN–remodeling: −0.026**). The density plots make the broad cell-level score distributions visible; they do not establish direct biological interactions or independent replicate-level associations.

![Pairwise cell-level relationships among core program scores](results/figures/02_cell_program_correlations_redesigned.png)

### 3. Pooled-cell and within-sample-centered correlation heatmaps

The heatmaps compare Spearman correlations calculated across pooled cells with correlations calculated after centering scores within each sample. The off-diagonal pooled-cell correlations are close to zero (approximately **0.08** for AT1–IFN, **0.07** for AT1–remodeling, and **−0.03** for IFN–remodeling). The corresponding within-sample-centered correlations are also weak (approximately **0.06**, **0.08**, and **0.02**, respectively). This consistency indicates that strong cell-level co-variation among these three core scores is not evident in this analysis. Correlation does not imply a direct biological interaction. Weak linear correlation does not exclude a bimodal or multimodal structure in which subsets of cells express high levels of different programs; this possibility requires dedicated subclustering or mixture modelling.

![Pooled and within-sample-centered core program correlation heatmaps](results/figures/03_program_correlation_heatmaps_redesigned.png)

### 4. Sample-level temporal patterns of core program scores

Each point represents a sample-level median core score plotted against numeric injury time. Point size represents the number of ADI cells contributing to that sample summary; open markers identify samples with fewer than 20 ADI cells. PBS/control samples are excluded from the numeric injury-time analysis. The temporal analysis includes **29 samples with numeric injury times across 16 time points**; the subset with at least 20 ADI cells contains **26 samples across 14 time points**. The plotted associations are descriptive, not inferential. Unequal sample representation and low ADI cell counts in some later samples (including 14 cells at day 36 and 3 cells at day 54) limit temporal interpretation.

![Sample-level temporal patterns of core ADI program scores](results/figures/04_temporal_sample_score_patterns_redesigned.png)

### 5. Comparison of sample-level median and mean summaries across injury time

This figure compares two ways of summarizing the sample-level data by injury day: the median of sample-level medians and the mean of sample-level means. Each biological sample contributes one sample summary to the corresponding day-level aggregation; cells are not pooled across samples for this comparison. The two summaries are descriptive and can differ when sample distributions are skewed or when between-sample variability is substantial. The number of contributing samples at each time point should be considered when interpreting the plotted patterns.

![Comparison of sample-level median and mean program-score summaries](results/figures/05_mean_median_comparison_redesigned.png)

## Analytical workflow

The project follows a reproducible single-cell RNA-seq workflow:

1. **Data acquisition and provenance:** retrieval and documentation of GEO source datasets and metadata.
2. **Raw data organization:** construction of AnnData objects while preserving raw count information.
3. **Quality-control assessment:** descriptive evaluation of library size, detected genes, mitochondrial expression, and sample-level distributions. No QC filtering threshold is presented as biologically validated.
4. **ADI population definition:** use of the primary Krt8⁺ ADI annotation, with alternative annotation considered as a sensitivity analysis.
5. **Gene-program scoring:** calculation of core and extended transcriptional program scores.
6. **Robustness assessment:** comparison of core and extended signatures and examination of sample-level score relationships.
7. **Temporal exploration:** descriptive assessment of sample-level program scores across injury time points.
8. **Cross-dataset contextual analysis:** exploratory assessment of reporter-associated mouse data and human IPF epithelial data.

### Score calculation

Gene-program scores were calculated using Scanpy's `score_genes` method after total-count normalization to 10,000 and log1p transformation.

Primary scoring parameters:

- Normalization target: 10,000 counts per cell
- Control genes: 50
- Expression bins: 25
- Random seed: **`42`** for the primary mouse analysis, as specified by `SEED = 42` in [`scripts/score_adi_gene_programs.py`](scripts/score_adi_gene_programs.py)

Core and extended signatures were analyzed separately to assess sensitivity to gene-set composition.

**Reproducibility note on scoring seed:** the primary mouse scoring script currently committed in this repository (`scripts/score_adi_gene_programs.py`) explicitly sets `SEED = 42` and passes it as `random_state` to `scanpy.tl.score_genes`. The primary mouse methods section in the full report also specifies `random_state = 42`. Therefore, **42 is the documented seed for the repository's primary mouse scoring workflow**. The value `42026` is used in other analyses (including the human scoring and reporter-dataset subsampling) and must not be substituted for the mouse scoring seed. This confirms the committed script's setting; exact provenance of any previously generated output should still be tied to the run log or regenerated from this script.

## Main exploratory findings

### GSE141259: primary mouse discovery analysis

The primary high-resolution dataset contained 2,388 cells annotated as Krt8⁺ ADI under the conservative primary annotation.

Agreement between core and extended signature scores, assessed by Spearman correlation, was:

| Program                           | Core versus extended agreement |
| --------------------------------- | -----------------------------: |
| AT1 differentiation-associated    |                          0.778 |
| Interferon-associated             |                          0.514 |
| Maladaptive remodeling-associated |                          0.951 |

The degree of agreement differed by program. The interferon-associated score showed lower core-versus-extended agreement than the AT1 and remodeling scores, indicating greater sensitivity to gene-set composition in this analysis.

### Cell-level relationships among core programs

The pooled-cell correlations shown in the heatmap were close to zero:

| Pair of core scores | Spearman correlation |
| ------------------- | -------------------: |
| AT1–IFN             |                 0.08 |
| AT1–remodeling      |                 0.07 |
| IFN–remodeling      |                −0.03 |

The corresponding within-sample-centered correlations were also weak (approximately 0.06, 0.08, and 0.02). These results caution against describing the three programs as strongly co-varying at the cell level. Pooled-cell correlations can also reflect sample composition and should not be treated as replicate-level inference.

### Temporal associations

Exploratory Spearman associations between injury day and sample-level program summaries:

| Program             | All eligible samples (n = 29; 16 days) | Samples with ≥20 ADI cells (n = 26; 14 days) |
| ------------------- | -------------------------------------: | -------------------------------------------: |
| AT1 core            |                              ρ = 0.653 |                                    ρ = 0.519 |
| AT1 extended        |                              ρ = 0.811 |                                    ρ = 0.739 |
| IFN core            |                             ρ = −0.054 |                                   ρ = −0.222 |
| IFN extended        |                             ρ = −0.114 |                                   ρ = −0.141 |
| Remodeling core     |                              ρ = 0.075 |                                    ρ = 0.081 |
| Remodeling extended |                              ρ = 0.278 |                                    ρ = 0.322 |

These are descriptive sample-level associations, not inferential tests. Uneven cell numbers, especially at later time points, and unresolved animal-level replicate identity limit interpretation. The attenuation of the AT1 association after restricting to samples with ≥20 cells suggests that part of the pooled-sample association may be driven by low-cell-count samples.

### GSE311198: supporting reporter-related evidence

EGFP was detected in **369 of 11,846 cells (3.11%)**. Sprr1a was detected in 30 cells and Krt8 in 794 cells; only **seven cells** were both EGFP-positive and Sprr1a-positive. The median library size was **12,852** in EGFP-positive cells versus **2,224** in EGFP-negative cells, indicating a substantial sequencing-depth imbalance. A depth-matched descriptive subsampling analysis was performed using 2,000 cells per group, 20 repetitions, and seed 42026; detailed replicate-level subsampling results are not summarized here and are not used to support a validation claim.

Given only seven double-positive cells, GSE311198 **cannot validate the Sprr1a-reporter relationship to the ADI compartment**. It is retained only as a technical observation about reporter detection and sequencing depth, not as evidence that the reporter captures the full ADI compartment or as an independent biological validation cohort.

### GSE135893: human IPF contextual analysis

The primary human comparison used Vanderbilt IPF and control samples, with seven `Sample_Name` groups per diagnosis. Descriptive sample-level median scores were:

| Program                           | Control |     IPF |
| --------------------------------- | ------: | ------: |
| AT1 differentiation-associated    | −0.0295 | −0.1224 |
| Interferon-associated             | −0.0524 | −0.0521 |
| Maladaptive remodeling-associated |  0.1128 |  0.1570 |

Sensitivity analyses (IPF minus control differences):

| Scenario             | AT1 core | IFN core | Remodeling core |
| -------------------- | -------: | -------: | --------------: |
| All 14 sample groups |  −0.0929 |  +0.0003 |         +0.0442 |
| Excluding VUILD59    |  −0.1565 |  +0.0044 |         +0.0363 |
| Excluding VUHD69     |  −0.1474 |  +0.0012 |         +0.0330 |
| Excluding both       |  −0.2439 |  +0.0079 |         +0.0359 |

Across these scenarios, the AT1-associated score remained lower in IPF, the IFN-associated difference remained close to zero, and the remodeling-associated score remained higher in IPF. Sample heterogeneity was substantial. No inferential statistical testing was performed; these values are descriptive and do not establish a disease-associated effect or patient-level significance.

## What the current analyses do and do not show

**Supported by the current analyses:**

- A conservatively annotated Krt8⁺ ADI-like compartment can be identified in GSE141259.
- Its estimated size is similar under the two annotation strategies compared (2,388 vs 2,417 cells).
- AT1, IFN, and remodeling program scores show distinct patterns of within-program and cross-program correlation.
- AT1-associated sample-level scores show positive rank associations with injury day in the available sample summaries.
- Human IPF sample-level summaries show lower AT1-associated and higher remodeling-associated scores than controls in the descriptive comparison.
- GSE311198 provides limited reporter-related context but has important depth and sample-structure limitations.

**Not established by the current analyses:**

- That the ADI-like compartment contains a specific number of discrete biological subpopulations.
- That any identified expression pattern represents a regenerative or fibrosis-committed fate.
- That AT1-associated score increases reflect direct differentiation of individual ADI cells into mature AT1 cells.
- That remodeling-associated expression is equivalent to irreversible or maladaptive fibrosis.
- That IFN, AT1, and remodeling programs are statistically independent.
- That the observed differences are statistically significant at the animal or patient level.
- That the human dataset independently validates the mouse ADI-like cell identity.

## Status of proposed analyses

| Proposed research component                                  | Status                                                       |
| ------------------------------------------------------------ | ------------------------------------------------------------ |
| Define the Krt8⁺ ADI-like compartment                        | ✅ Completed as an operational annotation; alternative annotation compared |
| Quantify AT1, IFN, and remodeling programs                   | ✅ Completed descriptively using core and extended gene sets  |
| Examine pooled and within-sample-centered score relationships | ✅ Completed descriptively                                    |
| Describe temporal sample-level patterns                      | ✅ Completed descriptively, with low-cell-count caveats       |
| Use GSE311198 reporter evidence                              | ✅ Completed as limited contextual analysis                   |
| Use human GSE135893 data                                     | ✅ Completed as descriptive contextual analysis               |
| Test clustering across feature sets and Leiden resolutions   | ⬜ Not completed                                              |
| Quantify clustering stability using ARI/Jaccard and subsampling | ⬜ Not completed                                              |
| Test discrete versus continuous structure                    | ⬜ Not completed                                              |
| Perform within-sample permutation tests for program co-occurrence | ⬜ Not completed                                              |
| Separate basaloid, TGFβ, IL11, senescence, and other remodeling components | ⬜ Not completed as a formal modular analysis                 |
| Perform sample-level pseudobulk differential expression and pathway enrichment | ⬜ Not completed                                              |
| Assess ADI abundance and profile composition among epithelial cells | ⬜ Requires further dedicated analysis                        |

## Interpretation and limitations

The analyses support examining Krt8⁺ ADI cells as a heterogeneous transcriptional compartment. However, the current figures do **not** show strong cell-level correlations among the three core programs. The most defensible interpretation is that the programs are measurable within the same annotated compartment, with broad cell-to-cell and sample-to-sample variation; their relationships require further investigation.

Important limitations:

1. **Exploratory design.** The current results are descriptive and do not establish causal relationships or cell fate.
2. **Operational cell definition.** Krt8⁺ ADI-like cells are defined by the project's annotation strategy; this is not equivalent to a definitive lineage identity.
3. **Unresolved heterogeneity.** Formal tests of discrete versus continuous structure, clustering stability across feature sets and Leiden resolutions, and recurrence of candidate states across samples have not yet been completed.
4. **No completed inferential pseudobulk analysis.** Sample-level pseudobulk differential expression and pathway enrichment have not been completed.
5. **No completed permutation-based co-occurrence analysis.** Within-sample permutation testing and FDR correction for high/low program combinations remain future work.
6. **Sample independence.** The metadata do not conclusively establish animal-level biological independence for every mouse sample. The human metadata also contain multiple `orig.ident` values within some `Sample_Name` groups.
7. **Low cell counts at some time points.** Some later time points contain few annotated ADI-like cells (14 cells at day 36; 3 cells at day 54).
8. **Gene-set dependence.** Core and extended gene sets produce different temporal association strengths, particularly for remodeling.
9. **Technical variation.** Differences in sequencing depth and gene detection may influence score distributions, especially in the reporter-related dataset.
10. **Cross-species comparability.** Human and mouse gene sets are not perfectly interchangeable, and the human comparison is not a direct validation of the mouse ADI compartment.
11. **No direct functional validation.** The analyses do not include lineage tracing, perturbation experiments, histological validation, or functional assays.

Additional cautions:

- AT1-associated gene expression does not prove successful AT1 differentiation or regeneration.
- Interferon-associated expression does not by itself establish active interferon signaling.
- Maladaptive remodeling-associated expression does not establish irreversible pathology or a specific cell fate.
- A single marker, such as `Cdkn1a`, is not sufficient to establish cellular senescence.
- Pseudotime, if explored, is hypothesis-generating and does not demonstrate lineage progression.
- Transcriptomic co-expression or correlation does not establish causal interactions.
- No inferential testing, causal inference, or definitive cell-fate claims are made.

## Reproducibility and repository organization

The repository includes analysis scripts, configuration files, documentation, selected figures, tables, and reports.

```text
Krt8_ADI_Biology/
├── README.md
├── LICENSE
├── CITATION.cff
├── MANIFEST.sha256
├── .gitignore
├── requirements.txt
├── config/
├── data/
│   └── README.md
├── docs/
│   ├── analysis_plan.md
│   ├── decision_log.md
│   ├── methods.md
│   ├── reproducibility.md
│   └── FINAL_INTEGRATED_RESEARCH_REPORT.md
├── environment/
├── references/
├── results/
│   ├── figures/
│   │   ├── 01_cell_score_distributions_redesigned.png
│   │   ├── 02_cell_program_correlations_redesigned.png
│   │   ├── 03_program_correlation_heatmaps_redesigned.png
│   │   ├── 04_temporal_sample_score_patterns_redesigned.png
│   │   ├── 05_mean_median_comparison_redesigned.png
│   │   ├── gene_program_analysis/
│   │   ├── qc_audit/
│   │   └── temporal_pattern_analysis/
│   ├── reports/
│   └── tables/
└── scripts/
```

> **Note on figure paths:** the five redesigned figures referenced in this README are committed directly under `results/figures/`. The subdirectories (`gene_program_analysis/`, `qc_audit/`, `temporal_pattern_analysis/`) contain earlier or supplementary outputs.

Raw and processed datasets are not included in the public repository. Refer to `data/README.md` and `references/data_sources.md` for dataset access and provenance information.

The Conda environment specification and package requirements are provided to support reproducibility. Exact reproduction also depends on access to the original GEO files and their associated metadata.

## Project status

Phase II is an exploratory biological analysis built on the methodological foundation of Phase I. The current work provides a structured description of transcriptional program scores, their weak cell-level correlations, and their sample-level temporal variation in the available datasets.

Further biological validation, better-resolved biological replicate metadata, and independent datasets will be required before making stronger conclusions about regeneration, persistent remodeling, or cell fate. The next stage will focus on testing within-compartment molecular heterogeneity (clustering stability, discrete-versus-continuous structure), separating distinct remodeling-related modules, and performing sample-level pseudobulk inference.

## Acknowledgements

I gratefully acknowledge **Dr. Shahram Aliyari, PhD**, for his constructive scientific feedback, thoughtful suggestions, and encouragement following the National Bioinformatics Program workshop. His comments helped refine the biological direction and interpretation of this project.

## Citation

If you use this repository, please cite the project using the information in `CITATION.cff`.

## License

This project is distributed under the license specified in `LICENSE`.


# Biology of Krt8+ Alveolar Differentiation Intermediate States Following Lung Injury

**Organization and Temporal Dynamics of AT1 Differentiation-Associated, Interferon-Associated, and Maladaptive Remodeling-Associated Transcriptional Programs**

## Project overview

This project investigates the biological heterogeneity of Krt8+ alveolar differentiation intermediate (ADI) cells during lung injury and repair.

The central question is:

> How are AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated transcriptional programs distributed and co-organized within the Krt8+ ADI compartment during lung injury?

Rather than treating Krt8+ ADI cells as a uniform transitional population, this project examines the relative expression of three distinct transcriptional programs and their temporal patterns.

The study is an exploratory transcriptomic analysis. Its results describe gene-expression patterns and do not establish cell fate, successful regeneration, or irreversible pathological remodeling.

## Research framework

The project builds on a two-phase research strategy.

### Phase I — Methodological foundation

**Sensitivity Analysis of Krt8+ ADI Cell Population Stability in Pulmonary Fibrosis scRNA-seq Data**

Phase I established the methodological foundation for identifying and evaluating the stability of Krt8+ ADI populations in the GSE141259 dataset.

### Phase II — Biological exploration

Phase II extends the analysis from population identification to the biological organization of transcriptional programs within the Krt8+ ADI compartment.

Three program domains are examined:

1. **AT1 differentiation-associated:** expression of genes associated with alveolar type 1 epithelial characteristics.
2. **Interferon-associated:** expression of interferon-stimulated and immune-response-related genes.
3. **Maladaptive remodeling-associated:** expression of genes associated with epithelial remodeling and injury-associated responses.

These are expression-based indicators, not direct measurements of differentiation, interferon pathway activity, or pathological cell fate.

## Datasets and analytical roles

| Dataset                                                      | Role in this project                                         |
| ------------------------------------------------------------ | ------------------------------------------------------------ |
| [GSE141259](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE141259) | Primary discovery dataset and main source for temporal analysis of Krt8+ ADI cells |
| [GSE311198](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE311198) | Supporting exploratory analysis of reporter-associated ADI cells |
| [GSE135893](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135893) | Human IPF cross-species contextual analysis                  |

**Important dataset limitations**

- GSE141259 is the primary discovery dataset.
- GSE311198 is a reporter-associated supporting dataset, not an independent validation cohort. Sprr1a-EGFP labels a subset of Krt8+ ADI cells and should not be interpreted as labeling all ADI cells.
- GSE135893 provides human disease context. Cross-species expression similarity does not establish equivalent cell identity or cell fate.
- Sample identifiers are not automatically equivalent to independent animal-level biological replicates.

## Biological transcriptional programs

The analysis uses predefined core and extended gene sets.

### AT1 differentiation-associated

Core genes: `Ager`, `Pdpn`, `Hopx`, `Aqp5`, `Cav1`

Extended genes: `Clic5`, `Emp2`, `Igfbp2`, `Rtkn2`, `Gata6`

### Interferon-associated

Core genes: `Isg15`, `Ifit1`, `Ifit3`, `Mx2`, `Stat1`, `Irf7`

Extended genes: `Ifit2`, `Mx1`, `Oas1a`, `Oas1g`, `Rsad2`, `Usp18`, `Stat2`, `Ifitm3`, `Bst2`, `Gbp2`, `Gbp3`

### Maladaptive remodeling-associated

Core genes: `Ctgf`, `Itgb6`, `Areg`, `Hbegf`, `Edn1`, `Lgals3`

Extended genes: `Mmp7`, `Serpine1`, `Timp1`, `Fn1`, `Cthrc1`, `Il11`, `Il11ra1`

ADI identity-associated genes such as `Krt8`, `Krt18`, `Krt19`, `Cldn4`, and `Sprr1a` are excluded from these program scores to avoid using population-defining markers as independent evidence of biological state.

## Selected research figures

The following figures are generated from the project analyses. GitHub displays them directly when the PNG files are included at the indicated relative paths.

### 1. Cell-level transcriptional program score distributions

This figure presents the distributions of AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated scores across the analyzed Krt8+ ADI cells.



### 2. Relationships between transcriptional programs

This heatmap summarizes correlations between the transcriptional program scores. These relationships are exploratory and should not be interpreted as evidence of causal interactions or mutually exclusive cell states.



### 3. Temporal patterns of sample-level program scores

This figure displays sample-level transcriptional program scores across the injury time course. Sample-level summaries are used to avoid treating every cell as an independent biological replicate.



### 4. Temporal patterns across samples

This complementary visualization summarizes temporal variation in the analyzed samples and provides additional context for interpreting the distribution of program scores over time.



## Analytical workflow

The project follows a reproducible single-cell RNA-seq workflow.

1. **Data acquisition and provenance:** retrieval and documentation of GEO source datasets and associated metadata.
2. **Raw data organization:** construction of AnnData objects while preserving raw count information.
3. **Quality-control assessment:** descriptive evaluation of library size, detected genes, mitochondrial expression, and sample-level distributions.
4. **ADI population definition:** use of the primary Krt8+ ADI annotation, with alternative annotation considered as a sensitivity analysis.
5. **Gene-program scoring:** calculation of core and extended transcriptional program scores.
6. **Robustness assessment:** comparison of core versus extended signatures and examination of sample-level score relationships.
7. **Temporal exploration:** assessment of sample-level program-score patterns across injury time points.
8. **Cross-dataset contextual analysis:** exploratory assessment of reporter-associated mouse data and human IPF epithelial data.

### Score calculation

Gene-program scores were calculated using Scanpy's `score_genes` method after total-count normalization to 10,000 and log1p transformation.

The principal scoring parameters were:

- Normalization target: 10,000 counts per cell
- Control genes: 50
- Expression bins: 25
- Random seed: 42026 for the primary mouse analysis

Core and extended signatures were analyzed separately to assess sensitivity to gene-set composition.

## Main exploratory findings

### Mouse discovery dataset: GSE141259

The primary analysis identified 2,388 cells annotated as Krt8+ ADI in the high-resolution dataset.

Core-versus-extended signature agreement, assessed by Spearman correlation, was:

| Program                           | Core versus extended agreement |
| --------------------------------- | ------------------------------ |
| AT1 differentiation-associated    | 0.778                          |
| Interferon-associated             | 0.514                          |
| Maladaptive remodeling-associated | 0.951                          |

The results indicate different levels of robustness across the three gene programs. The interferon-associated score showed lower agreement between core and extended definitions than the other two programs.

### Temporal associations

Exploratory correlations between injury time and sample-level median scores showed:

| Program                           | Core signature: all samples | Core signature: samples with at least 20 ADI cells |
| --------------------------------- | --------------------------- | -------------------------------------------------- |
| AT1 differentiation-associated    | 0.653                       | 0.519                                              |
| Interferon-associated             | -0.054                      | -0.222                                             |
| Maladaptive remodeling-associated | 0.075                       | 0.081                                              |

For the extended signatures, the temporal correlation was 0.811 for AT1 and 0.278 for maladaptive remodeling when all eligible samples were considered.

These observations are descriptive. Low ADI cell numbers in some late time-point samples limit temporal interpretation.

### Human IPF contextual analysis: GSE135893

The primary human comparison used Vanderbilt IPF and control samples, with seven samples in each group.

Descriptive sample-level median scores were:

| Program                           | Control | IPF    |
| --------------------------------- | ------- | ------ |
| AT1 differentiation-associated    | -0.030  | -0.122 |
| Interferon-associated             | -0.052  | -0.052 |
| Maladaptive remodeling-associated | 0.113   | 0.157  |

These results suggest differences in the distributions of some transcriptional program scores, but substantial sample heterogeneity remains. No inferential statistical testing was performed.

## Interpretation and limitations

The combined analyses support investigating Krt8+ ADI cells as a transcriptionally heterogeneous compartment rather than assuming a single uniform intermediate state.

However, several distinctions are essential:

- AT1-associated gene expression does not prove successful AT1 differentiation or regeneration.
- Interferon-associated expression does not by itself establish active interferon signaling.
- Maladaptive remodeling-associated expression does not establish irreversible pathology or a specific cell fate.
- A single marker, such as `Cdkn1a`, is not sufficient to establish cellular senescence.
- Pseudotime, if explored, is hypothesis-generating and does not demonstrate lineage progression.
- Transcriptomic co-expression does not establish causal interactions between programs.
- The available sample metadata do not establish animal-level biological independence for all mouse samples.
- The human analysis is cross-species contextual evidence, not direct validation of mouse ADI cell identity or fate.

No inferential testing, causal inference, or definitive cell-fate claims are made in this project.

## Reproducibility and repository organization

The repository includes analysis scripts, configuration files, documentation, selected figures, tables, and reports.

```
Krt8-ADI-Biology/
├── README.md
├── LICENSE
├── CITATION.cff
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
│   │   ├── gene_program_analysis/
│   │   ├── qc_audit/
│   │   └── temporal_pattern_analysis/
│   ├── reports/
│   └── tables/
└── scripts/
```

Raw and processed datasets are not included in the public repository. Refer to `data/README.md` and `references/data_sources.md` for dataset access and provenance information.

The Conda environment specification and package requirements are provided to support reproducibility. Exact reproduction may also depend on the availability of the original GEO files and their metadata.

## Project status

Phase II is an exploratory biological analysis built on the methodological foundation of Phase I.

The current results establish a structured basis for investigating the organization and temporal dynamics of AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated transcriptional programs in Krt8+ ADI cells.

Further biological validation and improved resolution of biological replicate identity would be required before making stronger conclusions about regeneration, persistent remodeling, or cell fate.

## Citation

If you use this repository, please cite the project using the information in `CITATION.cff`.

## License

This project is distributed under the license specified in `LICENSE`.

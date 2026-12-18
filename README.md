# Biology of Krt8+ Alveolar Differentiation Intermediate States Following Lung Injury

**Organization and Temporal Dynamics of AT1 Differentiation-Associated, Interferon-Associated, and Maladaptive Remodeling-Associated Transcriptional Programs**

---

## Project overview

This project investigates the transcriptional heterogeneity of Krt8+ alveolar differentiation intermediate (ADI) cells during lung injury and repair. It focuses on three expression-based program domains:

1. **AT1 differentiation-associated** — genes associated with alveolar type 1 epithelial characteristics.
2. **Interferon-associated** — interferon-stimulated and immune-response-related genes.
3. **Maladaptive remodeling-associated** — genes associated with epithelial remodeling and injury-associated responses.

The central question is:

> How are AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated transcriptional programs distributed and co-organized within the Krt8+ ADI compartment during lung injury?

The project treats these programs as separately measured transcriptional features. It does not assume that they define mutually exclusive cell states or establish cell fate.

## Research framework

### Phase I — Methodological foundation

**Sensitivity Analysis of Krt8+ ADI Cell Population Stability in Pulmonary Fibrosis scRNA-seq Data**

Phase I established the methodological foundation for identifying and evaluating the stability of Krt8+ ADI populations in GSE141259.

### Phase II — Biological exploration

Phase II extends the work from population identification to the distribution, relationships, and temporal patterns of transcriptional programs within the Krt8+ ADI compartment.

The analysis is exploratory. Expression of AT1-associated genes is not proof of successful regeneration; interferon-associated expression is not by itself proof of active pathway signaling; and remodeling-associated expression does not establish irreversible pathology or cell fate.

## Datasets and analytical roles

| Dataset | Role in this project |
|---|---|
| [GSE141259](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE141259) | Primary discovery dataset and main source for Krt8+ ADI temporal analysis |
| [GSE311198](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE311198) | Supporting exploratory analysis of reporter-associated cells |
| [GSE135893](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135893) | Human IPF cross-species contextual analysis |

**Dataset interpretation**

- GSE141259 is the primary discovery dataset.
- GSE311198 is a reporter-associated supporting dataset, not an independent validation cohort. Sprr1a-EGFP labels a subset of Krt8+ ADI cells and should not be interpreted as labeling all ADI cells.
- GSE135893 provides human disease context. Cross-species expression similarity does not establish equivalent cell identity or cell fate.
- Available sample identifiers do not establish animal-level biological independence for all mouse samples.

## Transcriptional program definitions

Predefined core and extended gene sets were scored separately.

### AT1 differentiation-associated

- **Core:** `Ager`, `Pdpn`, `Hopx`, `Aqp5`, `Cav1`
- **Extended:** `Clic5`, `Emp2`, `Igfbp2`, `Rtkn2`, `Gata6`

### Interferon-associated

- **Core:** `Isg15`, `Ifit1`, `Ifit3`, `Mx2`, `Stat1`, `Irf7`
- **Extended:** `Ifit2`, `Mx1`, `Oas1a`, `Oas1g`, `Rsad2`, `Usp18`, `Stat2`, `Ifitm3`, `Bst2`, `Gbp2`, `Gbp3`

### Maladaptive remodeling-associated

- **Core:** `Ctgf`, `Itgb6`, `Areg`, `Hbegf`, `Edn1`, `Lgals3`
- **Extended:** `Mmp7`, `Serpine1`, `Timp1`, `Fn1`, `Cthrc1`, `Il11`, `Il11ra1`

ADI identity-associated genes (`Krt8`, `Krt18`, `Krt19`, `Cldn4`, and `Sprr1a`) are excluded from these program scores to avoid using population-defining markers as independent evidence of biological state.

## Selected results and figures

**Publication-style results summary:** [Open the evidence-linked Results Overview](results/RESULTS_OVERVIEW.md), including vector figures for cell-level correlations, temporal associations, and the human Vanderbilt comparison.

The figures below are the actual PNG outputs committed in this repository. Captions describe what is plotted and avoid assigning causal or cell-fate meaning to correlations.

### 1. Cell-level co-organization of core programs

This figure uses hexbin density plots to show the pairwise distribution of AT1, interferon, and remodeling core scores across individual ADI cells. The plots illustrate substantial cell-level dispersion rather than sharply separated or mutually exclusive program states. Cell-level patterns are descriptive and are not independent biological replicates.

![Cell-level co-organization of core programs](results/figures/gene_program_analysis/02_cell_program_correlations.png)

### 2. Core-program correlations: pooled cells and within-sample-centered cells

The heatmaps compare Spearman correlations calculated from pooled cells with correlations after within-sample centering. The pooled-cell off-diagonal correlations are weak (approximately 0.08 for AT1–IFN, 0.07 for AT1–remodeling, and −0.03 for IFN–remodeling). The within-sample-centered values are also close to zero (approximately 0.06, 0.08, and 0.02, respectively).

These results do not support strong cell-level co-variation among the three core scores in this analysis. Correlation is not evidence of a direct biological interaction.

![Publication-ready core-program correlation comparison](results/figures/publication_ready/core_program_correlations.svg)

### 3. Sample-level temporal distribution of program scores

Each point represents a sample-level median score at an injury time point. Core and extended (full) signatures are shown separately. The labels include sample identifiers and, where available in the plot, the number of ADI cells contributing to the sample summary.

The figure shows marked between-sample variation. Later time points include samples with relatively few ADI cells, so apparent temporal patterns should be interpreted cautiously.

![Publication-ready temporal association summary](results/figures/publication_ready/temporal_associations.svg)

The original sample-level score distribution plot remains available [here](results/figures/gene_program_analysis/04_temporal_sample_score_patterns.png) as a detailed supplementary view.

### 4. Temporal patterns with ADI cell-count eligibility indicated

This complementary view plots injury time numerically and distinguishes sample summaries with at least 20 ADI cells from those with fewer than 20. Core and extended scores are also distinguished. The cell-count symbols make the uneven support across samples and time points visible.

The threshold is a descriptive reliability flag, not a biological cutoff and not a substitute for confirmed biological replication.

![Descriptive temporal patterns in ADI gene-program scores](results/figures/temporal_pattern_analysis/01_sample_temporal_patterns.png)

## Analytical workflow

The project follows a reproducible single-cell RNA-seq workflow:

1. **Data acquisition and provenance:** retrieval and documentation of GEO source datasets and metadata.
2. **Raw data organization:** construction of AnnData objects while preserving raw count information.
3. **Quality-control assessment:** descriptive evaluation of library size, detected genes, mitochondrial expression, and sample-level distributions. No QC filtering threshold is presented as biologically validated.
4. **ADI population definition:** use of the primary Krt8+ ADI annotation, with alternative annotation considered as a sensitivity analysis.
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
- Random seed: 42026 for the primary mouse analysis

Core and extended signatures were analyzed separately to assess sensitivity to gene-set composition.

## Main exploratory findings

### GSE141259: primary mouse discovery analysis

The primary high-resolution dataset contained 2,388 cells annotated as Krt8+ ADI under the conservative primary annotation.

Agreement between core and extended signature scores, assessed by Spearman correlation, was:

| Program | Core versus extended agreement |
|---|---:|
| AT1 differentiation-associated | 0.778 |
| Interferon-associated | 0.514 |
| Maladaptive remodeling-associated | 0.951 |

The degree of agreement differed by program. The interferon-associated score showed lower core-versus-extended agreement than the AT1 and remodeling scores, indicating greater sensitivity to gene-set composition in this analysis.

### Cell-level relationships among core programs

The pooled-cell correlations shown in the heatmap were close to zero:

| Pair of core scores | Spearman correlation |
|---|---:|
| AT1–IFN | 0.08 |
| AT1–remodeling | 0.07 |
| IFN–remodeling | −0.03 |

The corresponding within-sample-centered correlations were also weak (approximately 0.06, 0.08, and 0.02). These results caution against describing the three programs as strongly co-varying at the cell level. Pooled-cell correlations can also reflect sample composition and should not be treated as replicate-level inference.

### Temporal associations

Exploratory correlations between injury time and sample-level median scores were:

| Program | Core: all eligible samples | Core: samples with at least 20 ADI cells |
|---|---:|---:|
| AT1 differentiation-associated | 0.653 | 0.519 |
| Interferon-associated | −0.054 | −0.222 |
| Maladaptive remodeling-associated | 0.075 | 0.081 |

For the extended signatures, the temporal correlation was 0.811 for AT1 and 0.278 for remodeling when all eligible samples were considered.

These are descriptive sample-level associations, not inferential tests. Uneven cell numbers, especially at later time points, and unresolved animal-level replicate identity limit interpretation.

### GSE135893: human IPF contextual analysis

The primary human comparison used Vanderbilt IPF and control samples, with seven samples in each group. Descriptive sample-level median scores were:

| Program | Control | IPF |
|---|---:|---:|
| AT1 differentiation-associated | −0.030 | −0.122 |
| Interferon-associated | −0.052 | −0.052 |
| Maladaptive remodeling-associated | 0.113 | 0.157 |

The AT1 score median was lower in the IPF group, the IFN medians were nearly identical, and the remodeling median was higher in IPF. Sample heterogeneity was substantial. No inferential statistical testing was performed; these values are descriptive and do not establish a disease-associated effect.

### Human Vanderbilt IPF versus Control: sample-level context

The primary human comparison contains seven Vanderbilt samples per group. The median-of-sample-medians were −0.030 versus −0.122 for AT1 core, −0.052 versus −0.052 for IFN core, and 0.113 versus 0.157 for remodeling core (Control versus IPF). The sample-level values are heterogeneous and descriptive; no inferential testing was performed.

![Human Vanderbilt sample-level program scores](results/figures/publication_ready/human_vanderbilt_sample_scores.svg)

For the complete source-linked summary and figure set, see [results/RESULTS_OVERVIEW.md](results/RESULTS_OVERVIEW.md).

## Interpretation and limitations

The analyses support examining Krt8+ ADI cells as a heterogeneous transcriptional compartment. However, the current figures do **not** show strong cell-level correlations among the three core programs. The most defensible interpretation is that the programs are measurable within the same annotated compartment, with broad cell-to-cell and sample-to-sample variation; their relationships require further investigation.

Important limitations:

- AT1-associated gene expression does not prove successful AT1 differentiation or regeneration.
- Interferon-associated expression does not by itself establish active interferon signaling.
- Maladaptive remodeling-associated expression does not establish irreversible pathology or a specific cell fate.
- A single marker, such as `Cdkn1a`, is not sufficient to establish cellular senescence.
- Pseudotime, if explored, is hypothesis-generating and does not demonstrate lineage progression.
- Transcriptomic co-expression or correlation does not establish causal interactions.
- The available mouse metadata do not establish animal-level biological independence for all samples.
- GSE311198 is a single reporter-associated dataset and cannot serve as independent biological validation.
- The human analysis is cross-species contextual evidence, not direct validation of mouse ADI cell identity or fate.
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
│   │   ├── gene_program_analysis/
│   │   ├── qc_audit/
│   │   └── temporal_pattern_analysis/
│   ├── reports/
│   └── tables/
└── scripts/
```

Raw and processed datasets are not included in the public repository. Refer to `data/README.md` and `references/data_sources.md` for dataset access and provenance information.

The Conda environment specification and package requirements are provided to support reproducibility. Exact reproduction also depends on access to the original GEO files and their associated metadata.

## Project status

Phase II is an exploratory biological analysis built on the methodological foundation of Phase I. The current work provides a structured description of transcriptional program scores, their weak cell-level correlations, and their sample-level temporal variation in the available datasets.

Further biological validation, better-resolved biological replicate metadata, and independent datasets will be required before making stronger conclusions about regeneration, persistent remodeling, or cell fate.

## Citation

If you use this repository, please cite the project using the information in `CITATION.cff`.

## License

This project is distributed under the license specified in `LICENSE`.

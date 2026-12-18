# Biology of Krt8+ Alveolar Differentiation Intermediate States Following Lung Injury

## Project Overview

This project investigates the organization, heterogeneity, and temporal dynamics of transcriptional programs within Krt8+ alveolar differentiation intermediate (ADI) cells following lung injury.

The study focuses on three major transcriptional programs:

1. **AT1 differentiation-associated program**
2. **Interferon-associated program**
3. **Maladaptive remodeling-associated program**

The central objective is to characterize how these transcriptional programs are distributed and co-organized within the Krt8+ ADI compartment during lung injury and repair, and to explore their potential associations with regenerative and maladaptive remodeling processes.

## Study Phases

### Phase I — Methodological Foundation

**Sensitivity Analysis of Krt8+ ADI Cell Population Stability in Pulmonary Fibrosis scRNA-seq Data**

Phase I establishes the methodological foundation by examining the stability of Krt8+ ADI cell population identification under alternative annotation and quality-control considerations.

### Phase II — Biological Exploration

**Biology of Krt8+ Alveolar Differentiation Intermediate States Following Lung Injury**

Phase II builds on the Phase I foundation and explores transcriptional heterogeneity, gene-program organization, and temporal patterns within the Krt8+ ADI compartment.

## Datasets

| Dataset   | Role in this project                               |
| --------- | -------------------------------------------------- |
| GSE141259 | Primary discovery dataset                          |
| GSE311198 | Supporting exploratory reporter-associated dataset |
| GSE135893 | Human IPF cross-species contextual analysis        |

### Dataset interpretation

- **GSE141259:** The primary dataset for investigating Krt8+ ADI transcriptional programs and their temporal patterns.
- **GSE311198:** Used as supporting exploratory evidence for reporter-associated ADI populations. It is not considered an independent validation cohort.
- **GSE135893:** Used to examine the human context of selected transcriptional programs in pulmonary fibrosis. Cross-species expression similarity does not establish cell identity or cell-fate equivalence.

Raw datasets and large intermediate files are not included in this repository. Dataset access information is provided in `references/data_sources.md` and `data/README.md`.

## Repository Structure

```
Krt8-ADI-Biology/
│
├── README.md
├── LICENSE
├── CITATION.cff
├── requirements.txt
├── .gitignore
│
├── config/
│   ├── analysis_config.yaml
│   └── gene_programs.yaml
│
├── data/
│   └── README.md
│
├── docs/
│   ├── analysis_plan.md
│   ├── decision_log.md
│   ├── methods.md
│   ├── FINAL_INTEGRATED_RESEARCH_REPORT.md
│   └── reproducibility.md
│
├── environment/
│   └── environment.yml
│
├── references/
│   └── data_sources.md
│
├── results/
│   ├── figures/
│   ├── reports/
│   └── tables/
│
└── scripts/
    └── Python analysis scripts
```

## Analytical Framework

The project uses a Scanpy- and AnnData-based single-cell RNA-sequencing workflow.

The main analytical components include:

- Construction and validation of the primary AnnData object.
- Assessment of cell population annotations and quality-control characteristics.
- Evaluation of alternative Krt8+ ADI annotation definitions.
- Scoring of AT1 differentiation-associated, interferon-associated, and maladaptive remodeling-associated gene programs.
- Comparison of core and extended gene-program signatures.
- Assessment of gene-program score robustness.
- Exploration of sample-level and temporal patterns.
- Supporting analysis of reporter-associated cells in GSE311198.
- Human epithelial transcriptional program analysis using GSE135893.

## Gene-Program Definitions

Three transcriptional programs are considered separately:

### AT1 Differentiation-Associated Program

A core signature and an extended signature are used to explore AT1-associated transcriptional characteristics.

### Interferon-Associated Program

Core and extended interferon-associated gene signatures are evaluated independently.

### Maladaptive Remodeling-Associated Program

Core and extended signatures are used to explore transcriptional characteristics associated with remodeling.

ADI identity/context genes, including Krt8, Krt18, Krt19, Cldn4, and Sprr1a, are not treated as independent evidence of activity of these three programs.

Mouse and human gene signatures are handled separately, and mouse-specific genes are not automatically assumed to have directly equivalent human counterparts.

Detailed gene lists and configuration information are available in `config/gene_programs.yaml`.

## Reproducibility

The project uses Python 3.11 and a Scanpy-based computational environment.

Environment specifications are provided in:

- `requirements.txt`
- `environment/environment.yml`

To create the Conda environment:

```
conda env create -f environment/environment.yml
conda activate krt8-adi-biology
```

Analysis scripts are provided in the `scripts/` directory.

Before running individual scripts, users should obtain the corresponding GEO datasets and configure the required input and output paths for their local environment.

Additional methodological and reproducibility information is provided in:

- `docs/methods.md`
- `docs/analysis_plan.md`
- `docs/decision_log.md`
- `docs/reproducibility.md`

## Scientific Interpretation and Limitations

The analyses in this project are exploratory and primarily descriptive.

The following interpretive limitations are important:

1. Gene-program scores represent transcriptional patterns and do not directly establish cell fate or successful alveolar regeneration.
2. Maladaptive remodeling-associated expression does not independently demonstrate pathological progression.
3. Interferon-associated expression is analyzed separately from AT1 differentiation and remodeling-associated programs.
4. Pseudotime analyses, where used, are hypothesis-generating and do not establish lineage relationships or actual cell transitions.
5. Inferred cell-cell communication patterns should be interpreted as computational hypotheses rather than experimentally demonstrated interactions.
6. GSE311198 provides supporting reporter-associated evidence and is not treated as an independent validation cohort.
7. GSE135893 provides human cross-species contextual evidence but does not establish direct equivalence between mouse and human cell populations.
8. Biological replicate identity and independence must be considered when interpreting sample-level summaries.

These limitations are incorporated into the analysis plan, methods, and decision documentation.

## Data Availability

All datasets used in this project are publicly available through the NCBI Gene Expression Omnibus:

- GSE141259: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE141259
- GSE311198: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE311198
- GSE135893: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135893

Raw sequencing data, large processed AnnData files, and temporary intermediate files are intentionally excluded from this repository.

## Project Status

This repository contains the research documentation, analysis scripts, configuration files, and reproducibility resources for the Krt8+ ADI biology project.

The repository is intended to provide a transparent and reproducible record of the computational workflow and its scientific interpretation.

## Citation

If you use this repository, please cite the project repository and the original GEO datasets.

Repository citation metadata will be maintained in `CITATION.cff`.

## License

This project is distributed under the license specified in the `LICENSE` file.

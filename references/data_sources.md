# Data sources

The project uses publicly available Gene Expression Omnibus (GEO) datasets.

## GSE141259 — Primary discovery dataset

- Repository: NCBI Gene Expression Omnibus
- Accession: GSE141259
- URL: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE141259
- Role: Primary discovery dataset for Krt8+ alveolar differentiation intermediate (ADI) analysis.
- Main input: High-resolution single-cell RNA-sequencing count matrix and associated cell metadata.

## GSE311198 — Supporting reporter-associated dataset

- Repository: NCBI Gene Expression Omnibus
- Accession: GSE311198
- URL: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE311198
- Role: Supporting exploratory analysis of reporter-associated ADI cells.
- Interpretation: This dataset is not treated as an independent validation cohort. The reporter-associated population should not be assumed to represent all Krt8+ ADI cells.

## GSE135893 — Human IPF dataset

- Repository: NCBI Gene Expression Omnibus
- Accession: GSE135893
- URL: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135893
- Role: Cross-species contextual analysis of epithelial transcriptional programs in human lung disease.
- Interpretation: Cross-species expression similarity does not establish cell identity or cell-fate equivalence.

## Data access and use

Raw data are not redistributed in this repository. Users should obtain the original files from GEO and follow the data-use terms and attribution requirements specified by the original data providers.

Dataset-specific processing decisions and limitations are documented in `docs/analysis_plan.md`, `docs/methods.md`, and `docs/decision_log.md`.

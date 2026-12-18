# Reproducibility guide

## Software

The analysis environment is specified in:
- `environment/environment.yml`
- `requirements.txt`

Create the Conda environment with:

```bash
conda env create -f environment/environment.yml
conda activate krt8-adi-biology
```

## Data

Raw datasets are not included. Obtain them from GEO using the accessions in `references/data_sources.md`.

See `data/README.md` for data organization notes.

## Analysis scripts

Python scripts are provided in `scripts/`.

The analyses use Scanpy and AnnData for single-cell RNA-sequencing data processing and gene-program scoring.

Some scripts originated in a local research workflow and may require adjustment of input/output paths for a different computer.

## Interpretation

The analyses are exploratory and primarily descriptive. Gene-program scores are not direct evidence of cell fate, successful regeneration, or pathological outcome.

The GSE311198 reporter-associated dataset is supporting exploratory evidence, not an independent validation cohort. GSE135893 provides human cross-species context, not proof of cell identity or fate equivalence.

Biological replicate identity and independence must be considered when interpreting sample-level summaries.

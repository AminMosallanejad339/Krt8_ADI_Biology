# Data directory

This directory contains instructions for obtaining the datasets used in this project.

## Raw data

Raw sequencing data and large processed data files are not included in this GitHub repository.

Download the required datasets directly from NCBI GEO:

- GSE141259: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE141259
- GSE311198: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE311198
- GSE135893: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135893

## Expected local organization

After downloading the required files, organize them locally according to the paths expected by the analysis scripts.

The original data files should remain outside version control unless their redistribution is explicitly permitted.

## Processed data

Processed AnnData files (`.h5ad`) and other large intermediate files are not committed by default. They can be regenerated using the analysis scripts and the original source data.

See `docs/reproducibility.md` for general workflow instructions.

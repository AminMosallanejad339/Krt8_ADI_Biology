# Results overview

This page summarizes the completed exploratory analyses using values already present in the repository's result tables and reports. The figures are vector redraws of those reported summary statistics; they do not introduce new measurements or inferential analyses.

## Executive summary

- The primary GSE141259 analysis includes **2,388 Krt8+ ADI cells** under the conservative primary annotation.
- Core-versus-extended score agreement differs by program: **AT1 rho=0.778; IFN rho=0.514; remodeling rho=0.951** (n=2,388 cells for each comparison).
- Cell-level core-program correlations are close to zero in both pooled and within-sample-centered calculations. This does not support strong cell-level co-variation among these scores.
- Temporal associations are descriptive and unevenly supported. Later time points include very small ADI cell counts (14 cells at day 36 and 3 at day 54 in the time-point summary).
- In the Vanderbilt human comparison (7 Control, 7 IPF samples), median-of-sample-medians are lower for AT1 in IPF, nearly identical for IFN, and higher for remodeling. The sample distributions are heterogeneous.

## 1. Mouse discovery analysis: signature robustness

| Program | Spearman rho: core vs extended | Cells |
|---|---:|---:|
| AT1 differentiation-associated | 0.778 | 2,388 |
| Interferon-associated | 0.514 | 2,388 |
| Maladaptive remodeling-associated | 0.951 | 2,388 |

The IFN score has lower core-versus-extended agreement than the other two programs, suggesting greater sensitivity to gene-set composition in this dataset. These correlations assess score agreement, not biological validity.

Source: [core_full_agreement.csv](../tables/gene_program_score_robustness/core_full_agreement.csv).

## 2. Cell-level co-organization

| Pair | Pooled cells | Within-sample centered |
|---|---:|---:|
| AT1–IFN | 0.08 | 0.06 |
| AT1–remodeling | 0.07 | 0.08 |
| IFN–remodeling | −0.03 | 0.02 |

![Cell-level core-program association heatmaps](figures/publication_ready/core_program_correlations.svg)

The off-diagonal correlations are weak and close to zero. The result should not be interpreted as evidence that the programs never coexist in individual cells; rather, these scores show little monotonic co-variation across the analyzed cells.

Source: [sample_score_correlations_all.csv](../tables/gene_program_score_robustness/sample_score_correlations_all.csv) and the existing cell-level correlation figure.

## 3. Temporal associations

![Temporal association summary](figures/publication_ready/temporal_associations.svg)

| Program | Core, all samples (n=29) | Core, ≥20 ADI cells (n=26) |
|---|---:|---:|
| AT1 | 0.653 | 0.519 |
| IFN | −0.054 | −0.222 |
| Remodeling | 0.075 | 0.081 |

Extended-signature correlations with time were AT1 **0.811** (all samples) and **0.739** (≥20 cells); IFN **−0.114** and **−0.141**; remodeling **0.278** and **0.322**, respectively. The 20-cell threshold is a descriptive reliability flag, not a biological cutoff. These correlations are not inferential tests and do not establish temporal causality or cell-state transitions.

Source: [exploratory_time_associations.csv](../tables/temporal_pattern_analysis/exploratory_time_associations.csv).

## 4. Human IPF contextual analysis

Primary comparison: Vanderbilt IPF versus Vanderbilt Control, **7 samples per group**. The table reports the median of sample-level median scores.

| Program | Control | IPF | Descriptive direction |
|---|---:|---:|---|
| AT1 core | −0.030 | −0.122 | Lower median in IPF |
| IFN core | −0.052 | −0.052 | Nearly unchanged median |
| Remodeling core | 0.113 | 0.157 | Higher median in IPF |

![Human Vanderbilt sample-level program scores](figures/publication_ready/human_vanderbilt_sample_scores.svg)

The sample-level distributions are heterogeneous; these medians are not evidence of statistically significant group differences. This analysis is cross-species context, not validation of mouse ADI identity or cell fate.

Source: [GSE135893_D21K_scoring.txt](../../reports/GSE135893_D21K_scoring.txt).

## Interpretation boundaries

- AT1-associated expression is not proof of completed AT1 differentiation or successful regeneration.
- IFN-associated expression is not, by itself, proof of pathway activation.
- Remodeling-associated expression does not establish irreversible pathology or fate.
- Correlations are descriptive and do not establish direct molecular interactions.
- Cell counts are not biological replicate counts. Animal-level independence in the mouse dataset remains unresolved.
- No inferential statistical testing or cell-fate claims are made in these analyses.

## Reproducibility

All values above are traceable to the linked CSV and TXT outputs in this repository. The SVG figures are publication-style visual summaries of these values and can be regenerated from the cited source tables.
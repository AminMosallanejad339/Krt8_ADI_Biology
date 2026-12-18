# Proposal: Biology of Krt8⁺ Alveolar Differentiation Intermediate States Following Lung Injury

**Version:** v4.3
 **Date:** December 2026
 **Author:** Amin Mosallanejad
 **Status:** Research proposal for supervisor review

------

## Title

> **Biology of Krt8⁺ Alveolar Differentiation Intermediate States Following Lung Injury: AT1 Differentiation-Associated, Interferon-Associated, and Maladaptive Remodeling Transcriptional Programs**

------

## 1. Abstract

**Background:** After lung injury, alveolar type 2 (AT2) cells differentiate into AT1 cells through a transitional intermediate, the Krt8⁺ alveolar differentiation intermediate (ADI). In resolving injury ADI cells disappear; in pulmonary fibrosis they persist. Several recent studies describe subpopulations of transitional epithelial cells, but they use different models, markers and species. How distinct transcriptional programs are organized within the ADI compartment across a full injury–repair time course remains unclear.

**Central question:** How are AT1 differentiation-associated, interferon-associated and maladaptive remodeling-associated transcriptional programs organized within the Krt8⁺ ADI compartment, and how do they change during lung injury and repair?

**Approach:** Using single-cell transcriptomics of bleomycin-injured mouse lung (GSE141259), we will (i) define the ADI compartment with three parallel stringency levels, (ii) resolve its molecular states with pre-specified stability criteria, (iii) classify its organization (discrete, continuous, overlapping or inconclusive) using pre-specified decision rules, (iv) track state composition across time at the biological-sample level, and (v) assess whether comparable programs are detectable in human IPF (GSE135893), with orthogonal molecular support from GSE311198. This cross-species step is a secondary analysis, performed after the core results are consolidated.

**Scope:** scRNA-seq identifies transcriptional programs, not definitive cell fates or function. All interpretations in this proposal are made at that level.

------

## 2. Introduction

### 2.1. The biological problem

After alveolar injury, AT2 cells must repopulate the AT1 layer to restore gas exchange. During this process they transiently acquire the **Krt8⁺ alveolar differentiation intermediate (ADI)** state (also described as PATS or DATP) before progressing to AT1 identity (Strunz 2020; Kobayashi 2020). In successful repair ADI cells are transient. In pulmonary fibrosis they accumulate in fibrotic regions (Habermann 2020; Kobayashi 2020; Wang 2023).

> **Interpretive principles (apply throughout):**
>
> 1. Transcriptional programs are not cell fates. We use "associated with" to describe what the data can show.
> 2. Expression of AT1 genes is not evidence of successful regeneration; a cell can express AT1 genes while remaining transitional or damaged.
> 3. A "maladaptive remodeling-associated" profile is not pathological without functional evidence.
> 4. Pseudotime and cell–cell communication analyses are hypothesis-generating only.

### 2.2. What is known

**ADI identity.** ADI cells express Krt7, Krt8, Krt18, Krt19, Cldn4, Sfn, Sprr1a and Cdkn1a and downregulate AT2 markers. They are conserved across injury models and can progress to AT1 cells in lineage-tracing studies (Strunz 2020; Kobayashi 2020; Wang 2023; Peng 2026; Lopez-Martinez 2026).

**Mechanisms linked to persistence.** TP53 is required for PATS differentiation (Kobayashi 2020); K8 regulates SASP chemokines and macrophage recruitment (Wang 2023); IL11 is associated with stalled AT2→AT1 differentiation (Ng 2024); ITGB6/TGFβ1/SMAD3 is associated with AT2-to-basaloid dysplasia via KRT17/SFN (Sahasrabudhe 2026).

**Evidence for heterogeneity.**

- Ctgf⁺ and Lgals3⁺ PATS subpopulations in organoids (Kobayashi 2020).
- A rare senescent/basaloid subset (Wang 2023).
- RATPs, non-fibrogenic transitional progenitors distinct from DATPs (Castaldi 2025).
- ETCs (euplastic) and DTCs (dysplastic) (Sahasrabudhe 2026).
- AB1 (KRT8⁺CLDN4⁺) and AB2 (KRT17⁺KRT5⁻) in human IPF (Ke & Cardoso 2026).
- ABI (Krt17⁻) and iABI (inflammatory) states (Zhao 2026 preprint; Nkx2-1 KO/silicosis model).
- The AbBa niche, mapped spatially (Franzén 2024).

### 2.3. Knowledge gap

These studies identified transitional populations in different models, species and assays. What remains unclear is **how these programs are organized within the Krt8⁺ ADI compartment across the injury–repair time course in a single dataset**, and whether comparable programs are detectable in human IPF. Specifically:

1. **Organization:** Are the programs discrete states, overlapping programs, or points on a continuum?
2. **Dynamics:** How does state composition change across injury and repair?
3. **Conservation:** Are comparable programs detectable in human IPF?

This distinction matters because discrete transcriptional states would indicate separable molecular configurations, whereas a continuum would be consistent with graded variation in transcriptional programs. Neither pattern, by itself, establishes distinct or graded cell-fate decisions. A separable maladaptive-associated state could also generate a potential therapeutic hypothesis, with caution about barrier protection (Ke & Cardoso 2026; Sahasrabudhe 2026).

### 2.4. Central question and working hypotheses

**Central question:** How are AT1 differentiation-associated, interferon-associated and maladaptive remodeling-associated transcriptional programs organized within the Krt8⁺ ADI compartment, and how do they change during lung injury and repair?

The analysis is primarily exploratory. We specify the following hypotheses and decision rules in advance, so that results are interpreted against stated criteria.

| ID   | Hypothesis / question                                        | Null or alternative outcome                                  | Decision rule       |
| ---- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------- |
| H1   | The organization of ADI programs can be classified as discrete, continuous or overlapping. No prior expectation is held. | Inconclusive if no criterion is met                          | Section 3.5         |
| H2a  | The ADI-Core, AT1-associated and interferon-associated gene modules each show signal in the ADI compartment above that of expression-matched random gene sets. Each maladaptive remodeling indicator (basaloid, TGFβ-associated, IL11 axis, senescence) is evaluated separately and descriptively, because the maladaptive profile is an interpretive combination, not a single gene set. | Module scores are no higher than random gene sets (empirical p, FDR-adjusted) | Section 3.6         |
| H2b  | Module scores show non-random patterns of distribution and co-occurrence across cells and samples. | Co-occurrence is no greater than the permutation expectation | Sections 3.5–3.6    |
| H3   | Based on the literature, maladaptive-associated programs are relatively enriched at D10–D14 and AT1-associated programs at later time points. | No time-dependent change in state composition, or a different pattern | scCODA, Section 3.8 |
| H4   | Comparable modules are detectable in human IPF.              | Modules are not detectable, or detectable only descriptively | Section 3.9         |

### 2.5. Specific aims

Priority tiers: Aims 1–3 form the **core project**; Aim 4 (with pseudobulk DE) is **secondary** and is undertaken after the core results are consolidated; Aim 5 is **exploratory**.

- **Aim 1 (core):** Characterize ADI molecular states and classify their organization (discrete, continuous, overlapping or inconclusive).
- **Aim 2 (core):** Define the transcriptional programs that distinguish AT1 differentiation-associated, interferon-associated and maladaptive remodeling-associated ADI states.
- **Aim 3 (core):** Track state composition across the injury time course, using the biological sample as the unit of analysis.
- **Aim 4 (secondary):** Assess whether comparable programs are detectable in human IPF (GSE135893), with orthogonal molecular support from GSE311198 (sorted by Sprr1a).
- **Aim 5 (exploratory, not guaranteed):** Identify candidate cell–cell signaling interactions associated with the AT1-associated and maladaptive remodeling-associated ADI profiles.

------

## 3. Methods

### 3.0. Feasibility gate (Week 1)

Before the analysis plan is finalized, the following will be extracted from GEO metadata and reported in a table: the number of biological samples (mice/patients) per time point or group, cells per sample, and number of ADI cells per sample. The pseudobulk and compositional analyses require at least 3 biological samples per compared group. If this is not met at individual time points, adjacent time points will be grouped into phases (e.g. early, peak-injury, late), and where grouping is also insufficient, the corresponding comparison will be presented descriptively and stated as such.

**Priority tiers.** *Core project (Aims 1–3, GSE141259):* ADI extraction with three definitions, clustering and stability, classification of organization, module scoring with co-expression and null controls, and temporal analysis (descriptive, with scCODA where samples suffice). *Secondary (after the core results are consolidated):* pseudobulk DE, human analysis in GSE135893 (Aim 4) and molecular support from GSE311198. *Exploratory:* CellChat/NicheNet, trajectory inference and spatial comparison. If the core takes longer than planned, secondary analyses are reduced to descriptive module scoring or deferred; the question of Aims 1–3 does not depend on them.

### 3.1. Data sources

| Dataset                                     | Question addressed                                           | Role                                                         |
| ------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| **GSE141259** (mouse bleomycin time course) | Which ADI states exist and how do they change over time?     | Discovery (Aims 1–3)                                         |
| **GSE311198** (EGFP-labeled ADI)            | Do the programs show molecular convergence in an independently generated, Sprr1a-enriched dataset? | Orthogonal molecular validation (Aims 1–2); sorting by Sprr1a means this is not independent confirmation of ADI identity |
| **GSE135893** (human IPF)                   | Are comparable programs detectable in human IPF?             | Cross-species (Aim 4)                                        |

Accession numbers, sorting strategy, time points and sample structure will be confirmed against the GEO records in Week 1.

### 3.2. Quality control

- Per-sample QC: UMI and gene count distributions; thresholds at median ± 3 MAD.
- Doublets: scDblFinder (primary), Scrublet (secondary).
- Ambient RNA: SoupX or CellBender; epithelial–fibroblast cross-contamination assessed.
- Batch correction: Harmony or scVI. The choice is justified by batch reduction (kBET, PCA) **and** preservation of biological structure (cell-type separation, injury-time signal, between-sample biological differences). Batch-corrected representations are used for dimensionality reduction and clustering only; pseudobulk differential expression is performed on raw or appropriately normalized counts, never on integrated expression values.

### 3.3. Defining the ADI population (three stringency levels, analyzed in parallel)

**Epithelial pre-filter:** Epcam⁺ or Krt8/Krt18⁺; exclude Ptprc⁺ (immune) and Col1a1^high/Pdgfra⁺ (fibroblast). Epcam-low cells are retained if Krt8/Krt18 and epithelial markers are present.

**Scores (computed with `sc.tl.score_genes`, so no single-gene dropout can exclude a cell):**

- **Transitional identity score:** Krt8, Krt18, Cldn4.
- **ADI-Core score:** Sprr1a, Krt8, Krt18, Krt19, Cldn4. Cdkn1a is a stress-response marker and is evaluated separately rather than included.
- **AT2 program score:** Sftpc, Sftpb plus further canonical AT2 genes fixed before analysis (proposed: Sftpa1, Napsa, Lamp3).

| Level                                                   | Definition (percentiles computed within epithelial cells; operational, pre-defined) | Purpose                                                      |
| ------------------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| **Broad transitional epithelial candidate compartment** | Transitional identity score ≥ 50th percentile **and** AT2 program score < 50th percentile | Captures weakly transitional cells. A candidate compartment, not definitive ADI. |
| **Stringent ADI-Core population**                       | ADI-Core score > 75th percentile **and** AT2 program score < 25th percentile | High-confidence ADI                                          |
| **Sensitivity populations**                             | Sprr1a > 0; Krt8 > 0; 50th/90th percentile variants of the scores | Tests robustness to threshold choice. Sprr1a-based results are marker-dependent sensitivity, not independent confirmation. |

Thresholds are determined on a **sample-balanced** subset: an equal number of epithelial cells is drawn at random from each biological sample (up to 1000 per sample; samples with fewer cells contribute all of theirs), repeated 100 times, and the median threshold is used, so that samples with many cells do not dominate. The resulting fixed thresholds are then applied to all cells, which preserves sample and time-point differences. Sensitivity analyses repeat the definitions with thresholds from all pooled cells and with sample-stratified thresholds. Programs identified in the Stringent population are cross-checked in the Broad and Sensitivity populations. A program appearing in only one definition is reported as threshold-dependent.

### 3.4. Resolving ADI molecular states

**Features and circularity control.** Because the ADI population is defined by marker genes, clustering and module scoring could be circular. Clustering is therefore run with two feature sets: (a) standard highly variable genes; (b) highly variable genes with the ADI-Core, AT2 and module genes of Section 3.6 removed. States are considered robust only if recovered with both.

**Clustering.** Leiden at 8 resolutions (0.1–0.8).

**Stability criteria** (each reported separately):

- **Resolution stability:** Hungarian matching between clusters at adjacent resolutions; partition-level **ARI ≥ 0.7**; cluster-level **Jaccard ≥ 0.6** between Hungarian-matched clusters; appearance in ≥ 3 consecutive resolutions.
- **Subsampling stability:** 100 random subsamples (80% of cells). The reference partition is the full-data partition. Jaccard is computed between each reference cluster and its best-matched subsample cluster on the shared cells; recovery ≥ 80% (Jaccard ≥ 0.6 in ≥ 80% of subsamples).
- **Size:** ≥ 50 cells per cluster, reported in total and per biological sample. This is a condition for high-confidence status, not for entry into the descriptive analysis; rarer states below the cutoff are still described.

These thresholds are pre-defined operational cutoffs, not universal standards. A cluster meeting all criteria is a **candidate high-confidence state**. A cluster failing any criterion is reported as a **lower-confidence state** and is not discarded from the biological analysis.

### 3.5. Classifying the organization of ADI programs (Aim 1)

Instability of clustering alone cannot distinguish a true continuum, weakly separated populations, and technical or power limitations. The following criteria are therefore evaluated separately and pre-specified:

| Outcome                  | Operational criteria                                         |
| ------------------------ | ------------------------------------------------------------ |
| **Discrete states**      | ≥ 2 candidate high-confidence states recovered with both feature sets, **and** at least one module score shows a multimodal distribution (Hartigan dip test, FDR < 0.05, or a 2-component Gaussian mixture preferred over 1 by BIC); multimodality is evaluated on pooled cells and within individual samples, to avoid artifacts from between-sample structure |
| **Continuous landscape** | No candidate high-confidence states, **and** unimodal module scores, **and** gradual, overlapping change of ≥ 2 modules along one or more diffusion components (Spearman, FDR < 0.05, effect size reported; the relevant axis is chosen by inspecting the leading components, not assumed to be the first), **and** the same pattern reproduced in ≥ 2 independent biological samples. Diffusion axes and pseudotime derive from the same data and count as supporting, not independent, evidence |
| **Overlapping programs** | Per-module "high" thresholds (> 75th percentile, sample-balanced as in Section 3.3) are fixed in advance. The high/low label of each module is permuted independently across cells **within each sample** (stratified by total-count bin to account for sequencing depth; 1000 permutations). This preserves each module's frequency and the sample structure but breaks the correlation between modules. The observed fraction of cells high in ≥ 2 modules must exceed the permutation distribution (FDR across module pairs) |
| **Inconclusive**         | None of the above, or sample size/cell number too low to evaluate |

The outcomes are not mutually exclusive (e.g. discrete states with overlapping programs) and each criterion is reported separately. A continuous or weakly separated landscape is the interpretation consistent with these observations, not proof of a biological continuum. Absence of stable clusters can also reflect low cell numbers, low sequencing depth or between-sample heterogeneity, which are checked before interpretation. The aim is a fair description of the data structure, not to find a continuum; an inconclusive outcome is an acceptable and informative result.

### 3.6. Defining transcriptional programs (modules, not a composite score)

Modules are kept separate so that a cell with only an interferon program is not scored as "maladaptive". Mouse gene symbols are shown; human orthologs use uppercase symbols.

| Module                                | Genes                                                  | Source                                                      | Caveat                                                       |
| ------------------------------------- | ------------------------------------------------------ | ----------------------------------------------------------- | ------------------------------------------------------------ |
| **ADI-Core**                          | Sprr1a, Krt8, Krt18, Krt19, Cldn4                      | Strunz 2020; Kobayashi 2020; Peng 2026; Lopez-Martinez 2026 | Defines identity only                                        |
| **AT1 differentiation-associated**    | Ager, Pdpn, Aqp5, Hopx, Cav1                           | Kobayashi 2020; Wang 2023                                   | Expression ≠ successful regeneration                         |
| **TEAD-associated candidate targets** | Ccn2 (Ctgf), Ccn1 (Cyr61), Ankrd1                      | Castaldi 2025                                               | Candidate targets, not exclusive to TEAD                     |
| **Interferon-associated**             | Isg15, Oas2, Ifit3, Irf7, Ifi44                        | Canonical interferon-stimulated genes                       | Specifically interferon, not all inflammation. The iABI state of Zhao 2026 is described as inflammatory; whether it carries an interferon signature is tested here, not assumed |
| **Basaloid**                          | Krt17, Trp63, Krt5                                     | Sahasrabudhe 2026; Habermann 2020                           | Krt5 may be absent in mouse; assessed separately             |
| **TGFβ-associated**                   | Itgb6, Mmp7; Smad3 targets via GSEA                    | Sahasrabudhe 2026                                           | Smad3 via pathway activity, not expression                   |
| **IL11**                              | Il11, Il11ra1                                          | Ng 2024                                                     | Separate module                                              |
| **Senescence**                        | Cdkn2a (human), Cdkn1a (shared); Tp53 targets via GSEA | Habermann 2020; Kobayashi 2020                              | Mouse and human signatures defined separately                |

**Scoring rules.** Modules with ≥ 5 detected genes (AT1, interferon, ADI-Core) are scored with `sc.tl.score_genes` (control gene sets matched on expression). Smaller sets (Basaloid, TGFβ-associated, IL11, TEAD candidate targets) are **not** treated as pathway activity scores: their genes are reported individually (e.g. Il11 and Il11ra1 separately, ligand and receptor expression separately), and pathway-level evidence comes from preranked GSEA with broader signatures fixed before analysis. Expression of Il11/Il11ra1, or of Itgb6/Mmp7, does not by itself indicate active signaling.

**Null control (H2a).** Observed ADI-Core, AT1 and interferon module scores are compared with 1000 expression-matched random gene sets of equal size (empirical p-values, FDR-adjusted across modules). Maladaptive remodeling indicators are not pooled into one tested module: each is evaluated separately (the same null for indicators with ≥ 5 genes; individual-gene reporting for smaller sets).

**Primary output: the module co-expression matrix** (cell level and state level). The three profiles below are interpretive patterns, not exclusive categories: a cell can satisfy more than one. Thresholds are fixed before inspecting results and computed with the same sample-balanced approach on the ADI cells of each ADI definition (high ≥ 75th percentile; low ≤ 50th percentile), and sensitivity to these choices is reported. Profiles are reported as the fraction of cells per state and per sample.

- **AT1-associated transcriptional profile:** AT1 module high and interferon module not high. May indicate progression toward AT1; interpretation as regenerative remains provisional.
- **Transitional-state-associated profile:** ADI-Core score high **and** AT1 module low **and** no maladaptive indicator high. Because all cells in this compartment are ADI-Core-positive by selection, the distinguishing feature is the incomplete AT1 program. This is a transcriptional description, not proof of persistence; persistence is assessed at the population level across time.
- **Maladaptive remodeling-associated profile:** ≥ 2 of 4 indicators high (basaloid, TGFβ-associated, IL11 axis, senescence). For small gene sets the indicator is the mean expression of the detected genes and is used descriptively only. Associated with dysplastic or fibrotic remodeling, not definitively pathological without functional evidence; can co-occur with AT1 genes.

### 3.7. Differential expression and pathways (secondary; supports Aim 2)

- Wilcoxon (`sc.tl.rank_genes_groups`) is used **descriptively only**, because states are derived from the same data, which makes cell-level p-values anti-conservative.
- **Inference uses pseudobulk DE** (per sample per state; edgeR/DESeq2) on raw or appropriately normalized counts. Two comparison types are specified: (a) **state versus state within ADI**, as a paired design (`~ sample + state`, using only samples that contain both states); (b) **one state across pre-specified phases** (`~ phase`). Inclusion: ≥ 10 cells per sample-state and ≥ 3 biological samples per compared group. Three samples is an operational minimum, not a guarantee of power; sample sizes and power limitations are reported explicitly. For paired state-versus-state comparisons, only biological samples containing sufficient cells (≥ 10) from both states contribute to the analysis, and the number of eligible paired samples is reported for each contrast.
- **Preranked GSEA** for ranked DE results and **Enrichr** only for selected gene lists, covering AT1 differentiation, EMT, TGFβ, p53, IL11, interferon, senescence, TEAD, NRF2 and UPR pathways.

### 3.8. Temporal dynamics (Aim 3)

- Unit of analysis = biological sample, not cell count.
- **scCODA** (Büttner 2021; Bayesian model, zero counts handled within the model without pseudocounts). The reference cell type is chosen a priori (present in all samples, low relative variance); sensitivity to the reference choice is reported. ANCOM-BC is used as a sensitivity analysis if needed.
- **Two analyses with different denominators:** (a) abundance of the ADI compartment relative to all epithelial cells; (b) composition of states within the ADI compartment (denominator = ADI cells in that sample).
- The number of samples with sufficient cells per state per time point is reported. scCODA tests changes in **relative composition**; results are described as relative abundance, not as absolute increases in cell number. Where replicates are insufficient, time points are grouped into pre-specified biological phases (Section 3.0) rather than for statistical convenience alone, individual time-point patterns are still shown descriptively wherever possible, and otherwise results are presented descriptively.

### 3.9. Cross-species conservation (Aim 4, secondary)

| Level            | Question                                                     | Method                                                       |
| ---------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| **Gene-level**   | Do orthologs change in the same direction?                   | Rank-based DEG comparison; explicit discussion of the 8 genes with contrasting direction (Franzén 2024) |
| **Module-level** | Are AT1-, interferon- and maladaptive-associated modules detectable in both species? | Module scoring of human data (orthologs; rank-based)         |
| **Sample-level** | Are module scores associated with disease status?            | Patient-level association                                    |

- **Human ADI definition:** the same score-based approach (transitional identity score high, AT2 score low) applied to human epithelial cells, with the same percentiles but thresholds computed separately within each species. Modules are scored from orthologous genes detected in both datasets; a module is scored only if ≥ 3 genes and ≥ 60% of its genes are detected, otherwise it is reported as not evaluable. AB1 (KRT8⁺CLDN4⁺) and AB2 (KRT17⁺KRT5⁻) are used as literature-reported populations for comparison unless they can be redefined with explicit criteria in the dataset.
- **Patient-level sample size, not the number of cells, determines the inferential scope** of disease-associated comparisons. Where the number of independent patients is limited, findings are presented descriptively.
- **GSE311198:** EGFP⁺ cells are used for orthogonal molecular support of the module programs (transcriptional convergence), not as independent discovery.

### 3.10. Exploratory analyses (Aim 5)

- **CellChat/NicheNet:** candidate signaling interactions associated with the AT1-associated and maladaptive remodeling-associated profiles (toward fibroblast subpopulations annotated in the datasets or defined from published markers, e.g. populations reported in human IPF such as HAS1^hi fibroblasts, Franzén 2024; mouse counterparts are used only where justified by annotation). These tools predict potential interactions only.
- **Trajectory inference:** Monocle3/Slingshot. Pseudotime does not establish lineage.
- **Spatial context:** compared with published spatial data (Franzén 2024).

These analyses are not guaranteed outputs of the project.

### 3.11. Reproducibility

`random_state=0` with 5 seeds for sensitivity; code on GitHub with a Zenodo DOI; full environment specification.

------

## 4. Expected results and interpretation

| Aim   | Possible outcomes                                            | Interpretation                                               |
| ----- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| **1** | Discrete / continuous / overlapping / inconclusive (Section 3.5) | Informs whether transcriptional organization is separable or graded; does not by itself establish distinct or graded cell-fate decisions |
| **2** | AT1-associated, interferon-associated, basaloid/TGFβ/IL11-associated profiles | Transcriptional profiles, not functional fates               |
| **3** | Maladaptive programs enriched at D10–D14 and AT1-associated at later time points (H3), or a different pattern | Descriptive, not causal                                      |
| **4** | Gene-, module- and sample-level conservation, or limited conservation | Conservation of programs, not functional equivalence         |

If a maladaptive-associated state is not detected, this suggests that its molecular features may be limited or poorly represented in single-dose bleomycin. This is interpreted cautiously in light of dataset composition, time points, depth and detection sensitivity, and would require validation in chronic injury models.

------

## 5. Discussion plan and limitations

### 5.1. Relationship to prior work (to be developed with results)

Overlap of the identified states with Ctgf⁺/Lgals3⁺ PATS (Kobayashi 2020), rare senescent/basaloid cells (Wang 2023), RATPs (Castaldi 2025), IL11-associated cells (Ng 2024), KRT17/SFN dysplasia (Sahasrabudhe 2026), conduit-versus-trap models (Ke & Cardoso 2026), fibrogenic Sprr1a⁺ cells (Peng 2026), the human KRT5⁻/KRT17⁺ and p16 discrepancy (Habermann 2020), the AbBa niche (Franzén 2024), ABI/iABI (Zhao 2026 preprint) and Cdkn1a expression (Lopez-Martinez 2026).

### 5.2. Limitations

1. Single dataset for discovery (GSE141259); marker-based ADI annotation, not lineage labeling.
2. Cluster-based states depend on resolution; addressed with pre-specified stability criteria and a two-feature-set analysis.
3. Biological replicate numbers may limit pseudobulk and compositional inference (Section 3.0).
4. Single-dose bleomycin may under-represent chronic maladaptive states.
5. Intrinsic turnover: ~11.8% of Sprr1a⁺ cells undergo apoptosis by day 15 (Peng 2026).
6. Cross-species differences (KRT17/TP63, CDKN2A/p16; 8 DEGs with contrasting direction, Franzén 2024).
7. The Zhao 2026 preprint uses an Nkx2-1 KO/silicosis model, not bleomycin.
8. scRNA-seq may under-represent digestion-sensitive cells (Lopez-Martinez 2026).
9. GSE311198 is sorted by Sprr1a: orthogonal support, not independent confirmation.
10. Pseudotime does not prove lineage; CellChat/NicheNet predict, not demonstrate, interactions.
11. Transcriptional programs are not cell fates, and AT1-associated expression is not successful regeneration (Section 2.1).
12. Programs found in only one ADI definition are reported as threshold-dependent.

### 5.3. Implications

- **Biological:** how molecular programs associated with cell-fate decisions are organized within the transitional compartment after injury.
- **Clinical:** if a maladaptive-associated state is separable it may generate a potential therapeutic hypothesis, but excessive suppression may impair regeneration or barrier protection (Ke & Cardoso 2026; Sahasrabudhe 2026).
- **Methodological:** pre-specified stability criteria, parallel population definitions and decision rules for describing the organization and overlap of programs over time and across species.

------

## 6. Timeline (16 weeks, conditional on the Week 1–2 feasibility gate)

| Week              | Stage                                                        | Question                                           | Output                           |
| ----------------- | ------------------------------------------------------------ | -------------------------------------------------- | -------------------------------- |
| 1–2               | Metadata audit of all three datasets (feasibility gate); QC of GSE141259 | Is the data suitable for the planned inference?    | Sample table, QC report          |
| 3                 | ADI extraction (three definitions)                           | What is the ADI population?                        | ADI subsets                      |
| 4–6               | Clustering, stability, organization classification           | Discrete, continuous, overlapping or inconclusive? | Candidate states, classification |
| 7                 | Module scoring, co-expression, null controls                 | Which programs define ADI states?                  | Module co-expression matrix      |
| 8–9               | Temporal analysis (descriptive; scCODA where samples suffice) | When do states appear?                             | Temporal pattern                 |
| **End of week 9** | **Core checkpoint**                                          | Are the core results consolidated?                 | Decision on secondary analyses   |
| 10–11             | *Secondary:* pseudobulk DE                                   | Which genes distinguish states?                    | DE tables                        |
| 12–14             | *Secondary:* human analysis (GSE135893) and GSE311198 support | Are programs conserved in human IPF?               | Cross-species comparison         |
| 15–16             | Integration and manuscript completion                        | —                                                  | Draft                            |

## Core sections of the manuscript are drafted in parallel from week 8. If the core analyses take longer than planned, the secondary analyses are reduced to descriptive module scoring or deferred. Aim 5 and other exploratory analyses are outside this timeline and start only if time remains.

## 7. Expected outputs

| Output                                                       | Significance                       | Tier                         |
| ------------------------------------------------------------ | ---------------------------------- | ---------------------------- |
| ADI state map (three definitions) and organization classification | Molecular states of ADI            | Core                         |
| Module co-expression matrix with null controls               | Transcriptional programs           | Core                         |
| Temporal composition pattern (sample-level)                  | Links states to injury progression | Core                         |
| Code and documentation                                       | Reproducibility                    | Core                         |
| Pseudobulk DE tables                                         | Genes distinguishing states        | Secondary                    |
| Cross-species comparison (three levels) and GSE311198 support | Translational relevance            | Secondary                    |
| CellChat/NicheNet; trajectory inference; spatial comparison  | Niche context                      | Exploratory (not guaranteed) |

------

## 8. References

**Biological references**

1. Strunz M, et al. *Nat Commun* 2020;11:3559. DOI: 10.1038/s41467-020-17358-3
2. Kobayashi Y, et al. *Nat Cell Biol* 2020;22:934–946. DOI: 10.1038/s41556-020-0542-8
3. Wang F, et al. *J Clin Invest* 2023;133(22):e165612. DOI: 10.1172/JCI165612
4. Castaldi A, et al. Loss of tight junction protein claudin 18 uncovers alveolar epithelial stem cell plasticity and emergence of non-fibrogenic transitional progenitors. *bioRxiv* 2025. DOI: 10.1101/2025.10.01.679859 (preprint)
5. Sahasrabudhe IR, et al. Chronic TGFβ1 signaling drives aberrant alveolar-basaloid metaplasia through a KRT17-Stratifin migratory complex. *bioRxiv* 2026. DOI: 10.64898/2026.05.17.724675 (preprint)
6. Ke X, Cardoso WV. *Physiol Rev* 2026;106(3):2059–2078. DOI: 10.1152/physrev.00041.2025
7. Peng F, et al. *Nat Commun* 2026;17:1636. DOI: 10.1038/s41467-026-68354-y
8. Habermann AC, et al. *Sci Adv* 2020;6(31):eaba1972. DOI: 10.1126/sciadv.aba1972
9. Franzén L, Olsson Lindvall M, Hühn M, et al. Mapping spatially resolved transcriptomes in human and mouse pulmonary fibrosis. *Nat Genet* 2024;56(8):1725–1736. DOI: 10.1038/s41588-024-01819-2
10. Zhao B, Warheit-Niemi HI, Cook KCS, et al. Alveolar-basal intermediates drive pulmonary fibrosis via coordination of a pro-fibrotic signaling niche in silicosis. *bioRxiv* 2026 (v2). DOI: 10.64898/2026.03.11.711170 (preprint)
11. Lopez-Martinez C, et al. *bioRxiv* 2026. DOI: 10.64898/2026.09.08.750170 
12. Ng B, et al. *Nat Commun* 2024;15:8530. DOI: 10.1038/s41467-024-52810-8

**Methods references**

- Büttner M, et al. scCODA. *Nat Commun* 2021;12:6876.
- Korsunsky I, et al. Harmony. *Nat Methods* 2019;16:1289–1296.
- Lopez R, et al. scVI. *Nat Methods* 2018;15:1053–1058.
- Young MD, Behjati S. SoupX. *GigaScience* 2020;9(12):giaa151.
- Germain PL, Lun A, Garcia Meixide C, et al. scDblFinder. *F1000Research* 2021;10:979.
- Wolf FA, et al. Scanpy. *Genome Biol* 2018;19:15.
- Traag VA, et al. Leiden algorithm. *Sci Rep* 2019;9:5233.
- Jin S, et al. CellChat. *Nat Commun* 2021;12:1088.
- Browaeys R, et al. NicheNet. *Nat Methods* 2020;17:159–162.
- Cao J, et al. Monocle3. *Nature* 2019;566:496–502.
- Street K, et al. Slingshot. *BMC Genomics* 2018;19:477.


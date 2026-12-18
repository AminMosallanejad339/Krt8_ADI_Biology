# Biology of Krt8⁺ Alveolar Differentiation Intermediate States Following Lung Injury

## Organization and Temporal Dynamics of AT1 Differentiation-Associated, Interferon-Associated, and Maladaptive Remodeling-Associated Transcriptional Programs

**Version:** 4.4\
**Date:** December 17, 2026\
**Author:** Amin Mosallanejad\
**Status:** Research proposal for supervisor review\
**Project phase:** Phase II --- Biological characterization\
**Methodological foundation:** Phase I, *Sensitivity Analysis of Krt8⁺
ADI Cell Population Stability in Pulmonary Fibrosis scRNA-seq Data*

------------------------------------------------------------------------

## 1. Executive Summary

Alveolar epithelial injury triggers cellular responses that can support
tissue repair or accompany persistent pathological remodeling. A
transient Krt8-high epithelial state, often discussed within the broader
family of alveolar differentiation intermediate (ADI), pre-alveolar
transitional (PATS), or damage-associated transitional states, has been
described in several experimental and disease contexts. However, the
molecular organization of transcriptional programs within Krt8⁺ ADI-like
cells, their temporal variation after injury, and their relationship to
human fibrotic lung disease remain incompletely resolved.

This project will investigate whether the Krt8⁺ ADI-like compartment is
transcriptionally homogeneous or instead contains distinguishable,
continuous, or overlapping molecular programs. The primary focus is the
organization and temporal behavior of three broad program families: (i)
AT1 differentiation-associated, (ii) interferon-associated, and (iii)
maladaptive remodeling-associated programs. The latter will be examined
through several separately reported indicators, including basaloid,
TGFβ-associated, IL11-associated, and senescence-associated expression
patterns.

The primary discovery resource is the mouse bleomycin-injury time-course
dataset GSE141259. GSE311198, which contains experimentally enriched
Sprr1a-associated EGFP-positive epithelial cells, will provide
supporting molecular evidence in a separately generated dataset.
GSE135893 will be used to examine whether selected transcriptional
programs are detectable in human pulmonary fibrosis samples. These
datasets have different sampling designs and ascertainment strategies;
they will not be treated as interchangeable or as equivalent forms of
independent validation.

The project builds on Phase I, which assessed the computational
sensitivity and robustness of Krt8⁺ ADI-like population identification.
Phase I provides a methodological starting point, not biological proof
that ADI is a discrete cell type or that any particular fate exists.
Phase II moves from the question of whether an ADI-like population can
be identified reproducibly to the biological question of how
transcriptional programs are distributed and co-organized within that
population.

The study is explicitly exploratory and association-based.
Transcriptional programs will not be equated with cell fate, lineage,
successful regeneration, or causal signaling activity. A result
supporting discrete states, a continuous landscape, overlapping
programs, or an inconclusive outcome will all be considered legitimate.
The project will prioritize sample-level replication, transparent
metadata handling, sensitivity analyses, and conservative
interpretation.

------------------------------------------------------------------------

## 2. Background and Rationale

### 2.1 Alveolar epithelial injury and transitional responses

The alveolar epithelium contains specialized epithelial populations,
including alveolar type 2 (AT2) cells that contribute to epithelial
maintenance and repair and alveolar type 1 (AT1) cells that form much of
the gas-exchange surface. Following injury, epithelial cells may enter
transient transcriptional states associated with stress responses,
altered differentiation programs, and tissue remodeling.

Several studies have described Krt8-high or related transitional
epithelial populations following lung injury. Different publications use
terms such as ADI, PATS, damage-associated transient progenitors, or
other context-specific labels. These labels should not be assumed to
denote identical populations. They may differ in species, injury model,
sampling time, cell-selection strategy, marker definition, sequencing
technology, and biological interpretation.

Accordingly, this proposal uses **Krt8⁺ ADI-like cells** as an
operational analytical compartment defined from expression patterns and
epithelial context in the relevant dataset. It does not assume that all
previously reported transitional populations are identical, that Krt8
expression defines a unique lineage, or that a marker-defined population
represents a stable cell type.

### 2.2 The unresolved biological question

Prior work has described transitional epithelial responses and several
disease-associated epithelial phenotypes. Nevertheless, a useful
unresolved question is how multiple transcriptional programs are
organized relative to one another within an operationally defined Krt8⁺
ADI-like compartment across injury and repair.

In particular, it is not yet clear from the datasets proposed here
whether AT1 differentiation-associated, interferon-associated, and
maladaptive remodeling-associated programs are:

-   concentrated in distinguishable cell groups;
-   distributed along continuous transcriptional gradients;
-   co-expressed in partially overlapping combinations within individual
    cells; or
-   insufficiently resolved because of sampling, measurement, or
    biological heterogeneity.

A second question concerns temporal behavior: do the relative abundance
and expression of these programs vary across the sampled injury and
repair time course? A third question is whether selected program-level
signals can also be detected in human pulmonary fibrosis data.

### 2.3 Biological interpretation: repair-associated versus maladaptive remodeling-associated programs

This study will use the terms **AT1 differentiation-associated** and
**maladaptive remodeling-associated** as descriptive labels for
transcriptional patterns, not as demonstrated outcomes.

An AT1-associated expression profile may indicate expression of genes
commonly associated with AT1 identity or differentiation. It does not
prove that a cell will become a mature AT1 cell or contribute to
successful regeneration.

Similarly, expression of basaloid, TGFβ-associated, IL11-associated, or
senescence-associated genes may indicate a remodeling-associated
transcriptional profile. It does not by itself prove irreversible
pathology, persistent fibrosis, cellular senescence, or active pathway
signaling.

The phrase **repair-associated versus maladaptive
remodeling-associated** therefore refers to a conceptual comparison
between transcriptional program families. The project will test
associations in the available data and will avoid assigning definitive
regenerative or pathological fates.

### 2.4 Relationship to Phase I

Phase I, *Sensitivity Analysis of Krt8⁺ ADI Cell Population Stability in
Pulmonary Fibrosis scRNA-seq Data*, investigated how the identification
and clustering of Krt8⁺ ADI-like cells responded to analytical choices,
including clustering resolution and annotation strategy.

Phase II uses that work as a methodological foundation in three ways:

1.  It retains the principle that population identification must be
    tested for sensitivity to operational definitions and analytical
    settings.
2.  It treats computational cluster stability as distinct from
    biological reproducibility across independent samples.
3.  It shifts the primary scientific objective from
    population-identification robustness to biological characterization
    of transcriptional programs within the operationally defined
    compartment.

Phase I does not establish that the compartment is a discrete biological
entity, nor does it validate the program hypotheses in Phase II. The new
project will re-evaluate the relevant population definitions in the
context of its own dataset, metadata, and biological aims.

------------------------------------------------------------------------

## 3. Knowledge Gap, Novelty, and Expected Contribution

### 3.1 Knowledge gap

The relevant literature has identified multiple transitional,
injury-associated, and disease-associated epithelial phenotypes.
However, terminology and operational definitions vary across studies.
Comparisons are complicated by differences in experimental models,
species, injury severity, collection time, enrichment strategy,
sequencing platform, and cell annotation.

The specific gap addressed here is not simply the absence of another
Krt8⁺ cluster. Rather, it is the need for a transparent, sample-aware
analysis of how selected transcriptional program families are
distributed and co-organized within a defined Krt8⁺ ADI-like epithelial
compartment during injury and repair, and whether selected program-level
features are detectable in complementary mouse and human datasets.

The project will distinguish three questions that are often conflated:

1.  **Population definition:** which epithelial cells meet the
    operational ADI-like criteria?
2.  **Program organization:** how are the selected transcriptional
    programs distributed within those cells?
3.  **Biological context:** how do these patterns vary across sampled
    time points and compare with human pulmonary fibrosis data?

### 3.2 Novelty claim

The proposed contribution is a **comparative, sample-aware framework for
characterizing the organization, overlap, and temporal variation of
selected transcriptional programs within Krt8⁺ ADI-like cells**, rather
than a claim that the study will necessarily discover a previously
unknown cell subtype.

The analysis will combine:

-   explicit alternative definitions of the ADI-like compartment;
-   clustering and non-clustering assessments of program organization;
-   controls for marker circularity and expression-related scoring bias;
-   sample-level replication and pseudobulk inference where feasible;
-   temporal analysis that distinguishes cell composition from
    within-compartment expression;
-   cautious program-level comparison with a Sprr1a-enriched mouse
    dataset and human pulmonary fibrosis data.

The novelty claim will be refined after the focused literature review
and after the data-feasibility audit. It will not rely on treating
differently named transitional populations in the literature as
equivalent.

### 3.3 Expected contribution

The project may provide:

-   a reproducible description of the operational Krt8⁺ ADI-like
    compartment in GSE141259;
-   evidence on whether selected program families appear discrete,
    continuous, overlapping, or unresolved;
-   sample-aware estimates of temporal changes in program scores and
    cell-state composition, subject to replicate adequacy;
-   supporting evidence on the detectability of selected programs in
    GSE311198 and GSE135893;
-   a transparent workflow and documented data-processing history that
    can be audited and reproduced.

------------------------------------------------------------------------

## 4. Research Question, Objectives, and Hypotheses

### 4.1 Central research question

**How are AT1 differentiation-associated, interferon-associated, and
maladaptive remodeling-associated transcriptional programs distributed
and co-organized within the Krt8⁺ ADI-like epithelial compartment during
lung injury and repair, and how do these patterns vary across the
sampled time course?**

### 4.2 Secondary research questions

1.  Does the operational Krt8⁺ ADI-like compartment show evidence of
    discrete molecular states, continuous variation, overlapping program
    activity, or an inconclusive organization?
2.  Are AT1 differentiation-associated and maladaptive
    remodeling-associated indicators mutually exclusive, partially
    overlapping, or independently distributed?
3.  Do program scores and the relative composition of program-defined
    profiles vary across the available injury and repair time points?
4.  Are selected program-level features detectable in the
    Sprr1a-enriched mouse dataset GSE311198?
5.  Are selected orthologous program-level features detectable in human
    pulmonary fibrosis data from GSE135893?

### 4.3 Objectives

**Objective 1 --- Define and characterize the ADI-like compartment.**\
Establish transparent epithelial and ADI-like operational definitions,
assess their sensitivity, and quantify their representation across
biological samples.

**Objective 2 --- Characterize transcriptional program organization.**\
Evaluate the distribution and co-expression of AT1
differentiation-associated, interferon-associated, and maladaptive
remodeling-associated programs, using both clustering and
continuous-score approaches.

**Objective 3 --- Assess temporal variation.**\
Determine whether program scores and the composition of program-defined
profiles vary across the sampled injury and repair time course, subject
to sample-level feasibility.

**Objective 4 --- Examine program-level evidence in complementary
datasets.**\
Assess whether selected signatures are detectable in GSE311198 and
GSE135893, accounting for differences in experimental design,
enrichment, species, and disease context.

### 4.4 Working hypotheses

These are testable working hypotheses, not assumptions that determine
the analysis outcome.

-   **H1:** The Krt8⁺ ADI-like compartment contains measurable variation
    in the selected transcriptional program scores beyond variation
    expected from matched random gene sets and technical covariates.
-   **H2:** The selected programs may be organized as discrete states,
    continuous gradients, overlapping combinations, or a mixture; the
    analysis will classify the evidence without forcing a
    discrete-subtype conclusion.
-   **H3:** The distribution of program scores and program-defined
    profiles may vary across sampled injury and repair phases.
-   **H4:** Some program-level features may be detectable in the
    Sprr1a-enriched mouse dataset and in human pulmonary fibrosis data,
    although detection will not imply equivalence of cell identity or
    fate across datasets.

------------------------------------------------------------------------

## 5. Study Design and Datasets

### 5.1 Overall design

This is a secondary analysis of publicly available single-cell
transcriptomic datasets. GSE141259 is the primary discovery dataset.
GSE311198 and GSE135893 are complementary datasets used for supporting
and cross-context analyses.

No dataset will be described as a perfect replication of another.
Differences in biological model, sampling, enrichment, species, and
disease context will be explicitly documented.

### 5.2 Primary discovery dataset: GSE141259

GSE141259 contains mouse lung single-cell data following
bleomycin-induced injury and includes distinct dataset components,
including Whole Lung and High Resolution material. The precise sample
structure relevant to each component must be audited directly from the
associated sample metadata and cell-level annotation files.

**Critical feasibility rule:** replicate counts reported for Whole Lung
must not be transferred to the High Resolution component. The High
Resolution sample/mouse identifiers, collection times, and cell counts
must be independently extracted and verified.

The primary analysis will use the component that provides the most
appropriate epithelial and ADI-like cell resolution, subject to metadata
verification and sufficient biological replication. If the High
Resolution component lacks adequate sample-level replication for a
planned inferential comparison, that comparison will be restricted to
descriptive analysis or re-scoped. Whole Lung and High Resolution data
will not be pooled without a justified design and explicit assessment of
technical and biological compatibility.

### 5.3 Supporting mouse dataset: GSE311198

GSE311198 contains scRNA-seq data involving EGFP-positive and comparator
populations associated with a Sprr1a reporter/enrichment strategy.

This dataset will be described as an **independently generated
Sprr1a-enriched supporting dataset**, not as fully independent
validation of an ADI definition that itself uses Sprr1a. Sprr1a-based
enrichment creates ascertainment dependence: the dataset is useful for
examining molecular features in the enriched population, but it cannot
independently establish the unbiased prevalence or full heterogeneity of
all Krt8⁺ ADI-like cells.

Analyses will therefore: - document the reporter and sorting strategy; -
distinguish EGFP-positive and comparator populations where metadata
permit; - avoid using Sprr1a expression as independent confirmation of a
Sprr1a-based definition; - emphasize program-level evidence that does
not simply restate the enrichment marker; - report limitations arising
from selection and sample design.

### 5.4 Human pulmonary fibrosis dataset: GSE135893

GSE135893 will be used to assess whether selected orthologous
transcriptional program features are detectable in human pulmonary
fibrosis and control lung samples.

The human analysis will not assume one-to-one equivalence between mouse
Krt8⁺ ADI-like cells and human disease-associated epithelial
populations. It will focus on program-level conservation or divergence,
taking account of the original cell annotations, patient-level sample
structure, and gene-detection characteristics.

Program scores calculated within mouse and human datasets will not be
compared as if their numerical magnitudes were directly calibrated.
Within-dataset standardized or rank-based comparisons will be
emphasized, and any cross-species comparison will be interpreted at the
level of direction and relative program patterns.

### 5.5 Dataset inventory and metadata audit

Before biological analysis, a formal audit will record for each dataset:

-   GEO accession and component/subseries;
-   original file names, download source, and retrieval date;
-   sample, animal, patient, library, and cell identifiers as available;
-   condition, injury model, time point, tissue, and processing batch;
-   enrichment, sorting, reporter, or selection strategy;
-   number of biological samples per group;
-   number of cells per sample and cell type;
-   number of candidate epithelial and ADI-like cells per sample;
-   missing, duplicated, ambiguous, or inconsistent metadata fields.

A data dictionary will define each retained metadata column, its
original source, transformation, allowed values, and any uncertainty.
Original metadata will be preserved unchanged; all harmonized metadata
will be generated by scripts and stored separately.

------------------------------------------------------------------------

## 6. Feasibility Gate and Go/No-Go Criteria

The feasibility audit is a formal project checkpoint, not an
administrative formality.

### 6.1 Required per-sample table

At minimum, the GSE141259 audit will produce a table with:

  Field                  Description
  ---------------------- ----------------------------------------------------
  `dataset_component`    Whole Lung or High Resolution
  `sample_id_original`   Original sample/library identifier
  `animal_id`            Biological animal identifier, if available
  `timepoint_original`   Original collection time label
  `condition`            Control or injury condition
  `batch_id`             Processing or sequencing batch, if available
  `n_cells_total`        Total retained cells
  `n_epithelial`         Epithelial cells under the chosen broad definition
  `n_adi_broad`          Broad transitional epithelial candidates
  `n_adi_core`           Stringent ADI-Core candidates
  `n_sprr1a_positive`    Sprr1a-positive candidate cells, if measurable
  `metadata_warnings`    Missing or ambiguous metadata notes

### 6.2 Minimum inferential requirements

For planned group-level pseudobulk or composition inference: -
biological samples, not individual cells, are the independent
replicates; - at least three biological samples per compared group is a
minimum screening criterion, not a guarantee of adequate statistical
power; - sample-level cell counts must be sufficient for the intended
cell population and model; - repeated or paired designs must be
represented correctly in the model; - groups with inadequate replication
will be analyzed descriptively or excluded from inferential claims.

A threshold of ten cells per sample-state may be used as an initial
eligibility floor for pseudobulk aggregation, but it is not a guarantee
that estimates are stable. Sensitivity analyses using stricter
cell-count thresholds will be considered.

### 6.3 Time-point grouping

Adjacent time points may be grouped into biologically motivated phases
only when: - the grouping is defined before inspecting the outcome
patterns; - the biological rationale is documented; - sample numbers and
time-point coverage support the grouping; - the original
time-point-level results remain available for descriptive inspection.

No grouping will be used merely to manufacture adequate replication.

### 6.4 Feasibility outcomes

Each planned analysis will be classified as: - **Inferentially
feasible:** adequate biological replication and metadata for the planned
model; - **Descriptively feasible:** data permit visualization and
descriptive comparison but not defensible inferential testing; - **Not
feasible:** metadata or cell/sample counts are insufficient or
ambiguous.

The project will proceed with the feasible core aims even if selected
temporal or cross-dataset comparisons must be downgraded.

------------------------------------------------------------------------

## 7. Data Processing, Quality Control, and Provenance

### 7.1 Data provenance principles

All original downloaded files will be retained as immutable raw inputs.
No original expression matrix or metadata file will be overwritten.

The repository will distinguish: - `data/raw/`: original downloaded
files; - `data/metadata/original/`: original metadata files; -
`data/metadata/processed/`: harmonized, script-generated metadata; -
`data/processed/`: processed expression objects and derived data; -
`results/`: generated figures, tables, and reports.

Large raw data files will not necessarily be committed to GitHub.
Instead, the repository will document accession numbers, source URLs,
file names, retrieval dates, checksums, and scripts required to
reproduce the local data layout. Any redistribution restrictions or
repository policies will be respected.

### 7.2 Metadata processing

Metadata processing will be scripted and auditable. Each transformation
will preserve the original value and create a clearly named harmonized
field rather than silently replacing source information.

Examples include: - standardized sample identifiers while retaining
original identifiers; - harmonized time-point labels while retaining the
original time string; - explicit condition labels; - mapping of library
and animal identifiers; - batch annotations; - flags for missing or
ambiguous values; - cell-level metadata joins with validation of
one-to-one or many-to-one relationships.

The processing log will record input file, output file, script and
version, transformation, number of rows before and after, and warnings.
Any manual correction will be documented with rationale and source
evidence.

### 7.3 Quality control

Quality-control metrics will include: - total UMI counts; - number of
detected genes; - mitochondrial transcript proportion where available; -
ribosomal and stress-related metrics where relevant; - sample-level
distributions and outlier inspection; - doublet scores; - ambient RNA
assessment.

A median ± 3 median absolute deviations (MAD) rule may be used as an
initial outlier flagging strategy, evaluated within appropriate sample
or library strata rather than applied blindly across heterogeneous
samples. Thresholds will be inspected and documented. No single QC
threshold will be assumed universally appropriate.

Doublet detection will use a primary method selected for the data
structure (for example, Scrublet or scDblFinder, depending on the input
object and available metadata), with an alternative method used as a
sensitivity check where practical. Doublet predictions will be evaluated
alongside expected loading and sample structure.

Ambient RNA correction will be applied only when supported by the raw
data format and appropriate empty-droplet or background information.
SoupX or CellBender may be considered where their input requirements are
met. The choice and impact of correction will be documented; correction
will not be applied mechanically when the required information is
absent.

### 7.4 Normalization and batch handling

Normalization and dimensionality reduction will follow a documented
Scanpy-compatible workflow. Batch correction (for example, Harmony or
scVI) will be considered only after confirming that batch is not
confounded with condition or time point.

A primary integration strategy will be specified after the metadata
audit. Uncorrected or minimally corrected analyses will be retained as
sensitivity comparisons. Corrected embeddings may be used for
visualization and clustering, but corrected expression values will not
automatically be substituted into pseudobulk differential-expression
models.

For pseudobulk inference, raw counts or an appropriately prepared count
matrix will be aggregated by biological sample and cell state, followed
by a count-based statistical model.

------------------------------------------------------------------------

## 8. Operational Definition of the Epithelial and ADI-like Compartments

### 8.1 Epithelial prefilter

Candidate epithelial cells will be identified using a combination of
epithelial markers and exclusion of obvious non-epithelial lineages.
Epcam positivity and/or expression of epithelial keratins such as Krt8
and Krt18 may support inclusion. Ptprc-positive immune cells and
strongly Col1a1/Pdgfra-positive stromal cells will generally be excluded
from the epithelial candidate set.

Epcam-low cells will not be automatically discarded if they retain
coherent epithelial evidence. This is important because transitional or
injured epithelial cells may downregulate canonical epithelial markers.
Annotation will use multiple markers and, where possible,
reference-based or cluster-level context rather than a single-gene gate.

### 8.2 Broad transitional epithelial candidate definition

A broad transitional score will be constructed from a small set of
transitional epithelial markers, including Krt8, Krt18, and Cldn4. A
broad candidate population may be defined using a sample-balanced
threshold, together with a low AT2 identity score.

The proposed initial rule is: - transitional score at or above the 50th
percentile of the sample-balanced epithelial reference distribution;
and - AT2 score below the 50th percentile of that reference
distribution.

This is an operational screening definition, not a universal biological
boundary. Its performance and sensitivity will be evaluated.

### 8.3 Stringent ADI-Core definition

The stringent ADI-Core score will use: - Sprr1a; - Krt8; - Krt18; -
Krt19; - Cldn4.

A stringent candidate may be defined as: - ADI-Core score above the 75th
percentile; and - AT2 score below the 25th percentile.

The ADI-Core genes are used to define an operational identity-enriched
compartment. **The same genes will not be treated as independent
evidence that a novel biological program is enriched within the selected
population.** This distinction addresses marker circularity.

Cdkn1a will be assessed separately and will not be included as a
defining ADI-Core marker.

### 8.4 Sample-balanced thresholds

Thresholds will be estimated using a sample-balanced epithelial
reference subset, for example by sampling up to 1,000 epithelial cells
per biological sample and repeating the procedure 100 times. The median
estimated threshold will be applied consistently to cells in the
relevant analysis.

The exact threshold procedure will be recorded in configuration files
and the analysis log. Sensitivity analyses will include alternative
percentile cutoffs and simpler marker-positive definitions such as
Sprr1a-positive or Krt8-positive cells.

### 8.5 Sensitivity populations

At minimum, the analysis will compare: - broad transitional epithelial
candidates; - stringent ADI-Core candidates; - Sprr1a-positive
epithelial cells; - Krt8-positive epithelial cells; - selected
alternative threshold definitions.

Conclusions about program organization will be considered more robust
when they are not dependent on one narrow operational definition.

### 8.6 Avoiding circular inference

Three safeguards will be applied:

1.  ADI-Core genes will be treated primarily as identity/selection
    markers, not as an independent biological outcome.
2.  Program-level analyses will emphasize gene sets that are distinct
    from the ADI-Core definition.
3.  Where relevant, scores will be compared with matched non-ADI
    epithelial cells and with expression-matched random gene sets.

Expression-matched random gene sets help evaluate score behavior but do
not, by themselves, eliminate selection circularity. The comparison
population and gene-selection logic will therefore be explicit.

------------------------------------------------------------------------

## 9. Transcriptional Program Definitions

Program definitions will be specified before testing the primary
hypotheses. Gene lists will be stored in `config/gene_modules.yaml` with
source references, species, orthology status, and version notes.

### 9.1 ADI-Core identity module

  -----------------------------------------------------------------------
  Module                  Initial genes           Interpretation
  ----------------------- ----------------------- -----------------------
  ADI-Core                Sprr1a, Krt8, Krt18,    Operational
                          Krt19, Cldn4            identity-enrichment
                                                  module; not independent
                                                  evidence of a novel
                                                  state

  -----------------------------------------------------------------------

This module is primarily used for population definition and descriptive
characterization.

### 9.2 AT1 differentiation-associated module

  Module           Initial genes
  ---------------- ------------------------------
  AT1-associated   Ager, Pdpn, Aqp5, Hopx, Cav1

This module reflects expression of genes associated with AT1 identity or
differentiation. It does not prove lineage progression or successful
regeneration.

### 9.3 Interferon-associated module

  Module           Initial genes
  ---------------- ---------------------------------
  IFN-associated   Isg15, Oas2, Ifit3, Irf7, Ifi44

This module is intended to capture an interferon-associated
transcriptional response. It does not establish the upstream stimulus or
identify the producing/responding cell with certainty.

### 9.4 Maladaptive remodeling-associated indicators

The maladaptive remodeling-associated concept will not be represented by
one undifferentiated score alone. Its components will be reported
separately.

  -----------------------------------------------------------------------
  Indicator               Initial genes /         Caution
                          evidence                
  ----------------------- ----------------------- -----------------------
  Basaloid-associated     Krt17, Trp63, Krt5      Expression does not
                                                  establish a fully
                                                  defined basaloid cell
                                                  identity

  TGFβ-associated         Itgb6, Mmp7;            These genes alone do
                          pathway-level evidence  not prove active TGFβ
                          from gene-set analysis  signaling

  IL11-associated         Il11, Il11ra1           Ligand/receptor
                                                  transcript detection
                                                  alone does not prove
                                                  signaling

  Senescence-associated   Cdkn1a; Cdkn2a where    Cdkn1a alone is not
                          appropriate;            sufficient to diagnose
                          p53-related targets by  senescence
                          enrichment              
  -----------------------------------------------------------------------

Each indicator will be presented separately. A composite operational
label may be explored when at least two of the four indicators are high,
but it will be explicitly described as an analysis convention, not a
validated biological state or diagnosis.

### 9.5 TEAD/YAP-associated candidate module

Ccn2/Ctgf, Ccn1/Cyr61, and Ankrd1 may be examined as a candidate
TEAD/YAP-associated expression module. This module is exploratory unless
supported by adequate gene detection and pathway-level evidence. It will
not be conflated with a definitive measure of pathway activity.

### 9.6 Gene detection and score eligibility

Module scores will be calculated only when enough genes from the module
are detected. A provisional minimum of five detected genes may be used
for larger modules. For smaller modules, individual gene expression and
pathway-level enrichment will be reported rather than presenting an
unstable aggregate score.

For every score, the report will include: - number of genes in the
module; - number and proportion detected; - scoring method; -
reference/background gene universe; - sample and cell number; -
sensitivity to alternative scoring settings.

Where appropriate, Scanpy `score_genes` or a comparable method will be
used. Scores will be compared with expression-matched random gene sets
(for example, 1,000 sets) to assess whether the observed signal exceeds
a generic expression/detection expectation. This control is
supplementary and does not replace comparison with non-ADI epithelial
cells.

------------------------------------------------------------------------

## 10. Analysis Aim 1: Characterize the Organization of Programs Within the ADI-like Compartment

### 10.1 Objective

Determine whether the operational ADI-like compartment shows evidence of
discrete transcriptional states, continuous variation, overlapping
programs, or an inconclusive organization.

### 10.2 Clustering strategy

Clustering will be performed as one component of the analysis, not as
the sole definition of biological heterogeneity.

Two feature strategies will be compared: 1. standard highly variable
genes (HVGs); 2. HVGs excluding ADI-Core, AT2 identity genes, and the
genes used in the primary program modules, where feasible.

The second strategy helps evaluate whether the clustering structure is
driven mainly by the markers used to define or interpret the
populations.

Leiden clustering will be examined across a pre-specified resolution
range, initially 0.1--0.8. The range may be revised only with documented
rationale. Dimensionality reduction and neighborhood graph settings will
also be recorded.

### 10.3 Computational stability

Computational stability will be assessed using: - adjusted Rand index
(ARI) between adjacent resolutions or relevant partitions; -
cluster-level Jaccard similarity after matching; - repeated subsampling,
stratified by biological sample where feasible; - recovery of candidate
clusters across subsamples.

Initial operational thresholds may include ARI ≥ 0.7, cluster Jaccard ≥
0.6, and recovery in at least 80% of 100 stratified 80% subsamples.
These are pragmatic analysis thresholds, not universal biological
standards.

A one-to-one Hungarian matching procedure may fail to represent cluster
splits and merges. Therefore, cluster correspondence will also be
examined using overlap-based one-to-many mappings or a
contingency/overlap matrix. Split and merge events will be reported
rather than hidden by forced one-to-one matching.

### 10.4 Biological reproducibility across samples

Computational stability is not equivalent to biological reproducibility.
Candidate states or clusters will be evaluated for recurrence across
independent biological samples.

For each candidate state, report: - number of samples in which it is
detected; - fraction of ADI-like cells per sample assigned to the
state; - sample-level program-score distributions; - whether the
defining pattern is driven by one sample or batch; - sensitivity to
alternative ADI definitions and feature sets.

A cluster found only in one sample will not be described as a
reproducible biological state without additional evidence.

### 10.5 Classification of program organization

The following categories will be assessed. They are not mutually
exclusive in all circumstances; evidence may support more than one
aspect or remain inconclusive.

**A. Evidence consistent with discrete states**

A discrete-state interpretation will require: - at least two candidate
states with adequate cell representation; - reproducible detection
across multiple biological samples where sample structure permits; -
coherent differences in multiple non-defining program features; -
evidence of multimodality in one or more pre-specified program scores,
assessed with a method such as Hartigan's dip test or a two-component
Gaussian mixture model with BIC comparison; - sensitivity to sample
composition and alternative ADI definitions.

Multimodality in pooled cells alone is insufficient because pooling
samples can create artificial modes. The analysis will therefore inspect
within-sample distributions and summarize sample-level support. Any
formal claim will state how many samples support the pattern.

**B. Evidence consistent with continuous variation**

A continuous interpretation will be considered when: - no reproducible
high-confidence discrete states are supported; - program scores show
predominantly unimodal or gradient-like distributions; - at least two
program measures vary gradually along pre-specified diffusion components
or another justified low-dimensional representation; - associations are
reproducible across samples where possible.

The number of components and the testing strategy will be specified
before interpreting the results. To reduce post-selection bias, the
analysis will not select a diffusion component after visually inspecting
all results and then treat a nominal correlation as confirmatory. Where
multiple components are tested, multiplicity will be controlled, or a
permutation/max-statistic strategy will be used. Sample-level
reproducibility will be reported.

Absence of stable clusters does not prove a continuum.

**C. Evidence consistent with overlapping programs**

Overlapping program activity will be assessed by defining high/low
program indicators using pre-specified thresholds (initially the 75th
percentile within an appropriate sample-aware reference). The observed
frequency of cells high in multiple programs will be compared with a
null generated by independently permuting program labels within sample
and, where appropriate, total-count/detection strata.

At least 1,000 permutations will be considered. Multiple testing across
program pairs will be controlled using FDR. The primary endpoint will be
clearly specified as pairwise co-occurrence for each pre-specified pair;
the overall fraction of cells high in two or more programs will be
reported as a descriptive secondary summary.

Cell-level co-occurrence is descriptive unless supported by sample-level
inference. The analysis will report sample-specific co-occurrence and
avoid treating thousands of cells from a small number of animals as
thousands of independent biological replicates.

**D. Inconclusive organization**

The result will be classified as inconclusive if: - sample size or cell
counts are inadequate; - patterns are not reproducible across samples; -
conclusions change substantially across plausible definitions; -
clustering, modality, and continuous-score analyses provide conflicting
evidence; - gene detection is insufficient to evaluate the relevant
programs.

An inconclusive result will be reported transparently rather than
converted into a forced subtype interpretation.

### 10.6 Primary outputs

-   UMAP or equivalent visualizations colored by sample, time point, ADI
    definition, and program scores;
-   clustering stability and sample-recurrence tables;
-   per-sample program-score distributions;
-   modality and continuous-gradient diagnostics;
-   pairwise program co-occurrence matrix;
-   a written classification of the evidence with limitations.

------------------------------------------------------------------------

## 11. Analysis Aim 2: Define Program Profiles and Their Relationships

### 11.1 Objective

Characterize how AT1 differentiation-associated, IFN-associated, and
maladaptive remodeling-associated indicators combine within individual
cells and across biological samples.

### 11.2 Program-score comparisons

The primary program scores will be: - AT1 differentiation-associated; -
IFN-associated; - each maladaptive remodeling indicator separately.

ADI-Core will be retained primarily as an identity/selection measure. It
will not be used as the central independent outcome in tests of program
enrichment within the ADI-defined population.

Scores will be compared: - within the ADI-like compartment; - across
alternative ADI definitions; - against non-ADI epithelial reference
cells where appropriate; - across biological samples; - across time
points when feasible.

### 11.3 Operational profile descriptions

For visualization and descriptive summaries, the following profile
labels may be used:

-   **AT1-associated profile:** AT1 module high and IFN module not high,
    with maladaptive indicators reported separately.
-   **Transitional profile:** ADI identity-enrichment high, AT1 module
    low, and no pre-specified maladaptive indicator meeting its high
    threshold.
-   **Maladaptive remodeling-associated profile:** at least two of the
    four separately defined maladaptive indicators meet their
    pre-specified high criteria.

These labels are operational profile descriptions. They are not
established cell types, fates, or clinical states. Cells may remain
unclassified or belong to overlapping categories. The analysis will not
force every cell into one mutually exclusive category.

### 11.4 Differential expression

Cell-level Wilcoxon tests may be used for exploratory ranking and
visualization but will not be treated as the primary inferential
evidence because cells from the same animal are not independent
biological replicates.

Where sample structure permits, pseudobulk counts will be aggregated by
biological sample and relevant state/profile. Count-based methods such
as edgeR or DESeq2 will be used for differential expression.

Potential model structures include: - within-sample paired state
comparison: `~ sample + state`, only when both states are represented in
the same biological samples and the design is identifiable; -
between-phase comparison: `~ phase`, with additional covariates only
when justified by the design and not confounded.

A minimum of three biological samples per group is a feasibility screen,
not proof of adequate power. A minimum cell count per sample-state will
be specified after examining distributions; ten cells may be treated as
an initial floor, with stricter sensitivity checks. Samples with
inadequate cells will not be silently pooled across animals.

Gene-set enrichment analysis (GSEA) will be applied to ranked pseudobulk
results where appropriate. Enrichment results will be interpreted as
pathway-associated transcriptional evidence, not direct proof of pathway
activation.

### 11.5 Primary outputs

-   program-score distribution plots;
-   profile composition by sample;
-   per-sample pseudobulk count summaries;
-   differential-expression tables with effect sizes and adjusted
    p-values;
-   pathway enrichment results;
-   explicit reporting of which comparisons were inferential versus
    descriptive.

------------------------------------------------------------------------

## 12. Analysis Aim 3: Temporal Variation During Injury and Repair

### 12.1 Objective

Assess whether the abundance of the ADI-like compartment, the
composition of program-defined profiles, and the expression of selected
programs vary across the sampled injury and repair time course.

### 12.2 Separate abundance from within-compartment expression

Two distinct outcomes will be analyzed:

1.  **ADI-like abundance among epithelial cells:** the fraction of
    epithelial cells meeting the operational ADI-like definition.
2.  **Program/profile composition within ADI-like cells:** the fraction
    of ADI-like cells meeting a program/profile criterion.

These are relative proportions, not absolute cell counts. Without
appropriate tissue-level counting or spike-in information, the analysis
will not infer absolute expansion or depletion of a population.

### 12.3 Composition analysis

Where sample size and design permit, compositional methods such as
scCODA may be considered. The reference cell population/category must be
selected a priori and justified. The model will use biological sample as
the unit of replication.

If the number of biological samples or cells per category is
insufficient, composition results will be descriptive. Sensitivity to
the reference category and population definition will be documented.

### 12.4 Temporal program analysis

Program scores will be summarized per biological sample and compared
across time points or pre-defined phases. Pseudobulk differential
expression may be used where replication supports inference.

Time-point grouping will be defined before testing and justified
biologically. The analysis will avoid treating cells as independent
replicates or interpreting a time-associated pattern as a direct lineage
trajectory.

### 12.5 Interpretation

Temporal changes in expression or relative composition do not prove that
individual cells transition from one state to another. The data are
cross-sectional snapshots unless the underlying study design provides
longitudinal tracking of the same cells, which is not assumed here.

### 12.6 Primary outputs

-   per-sample ADI-like fraction among epithelial cells;
-   per-sample program-profile composition within ADI-like cells;
-   sample-level program-score summaries by time point/phase;
-   pseudobulk temporal differential-expression and enrichment results
    where feasible;
-   descriptive plots for time points that do not meet inferential
    criteria.

------------------------------------------------------------------------

## 13. Analysis Aim 4: Supporting and Cross-Species Program-Level Evidence

### 13.1 GSE311198: Sprr1a-enriched mouse dataset

The analysis will first reconstruct the dataset's sample and sorting
structure. It will then evaluate whether selected non-defining program
features are detectable in the EGFP-enriched population and relevant
comparator cells.

The analysis will not claim unbiased validation of the full Krt8⁺ ADI
compartment because Sprr1a-associated selection affects which cells are
included. Findings will be described as supporting molecular evidence in
an independently generated, experimentally enriched dataset.

### 13.2 GSE135893: Human pulmonary fibrosis

Human analysis will: - inspect original annotations and patient/sample
identifiers; - identify epithelial populations using the dataset's
context and documented markers; - map one-to-one orthologs where
appropriate; - calculate program-level scores using human-detectable
orthologs; - compare distributions across patient/control groups and
relevant epithelial compartments when sample structure allows; - use
patient as the biological unit for inference.

The analysis will not assume that a human KRT17-positive or other
disease-associated epithelial population is identical to mouse Krt8⁺
ADI-like cells. Similarity will be discussed at the level of shared
transcriptional programs, not cell identity or fate equivalence.

### 13.3 Cross-species comparison

Cross-species analysis will emphasize: - ortholog mapping quality; -
number of genes retained and detected per module; - direction and
relative pattern of program associations; - consistency across
biological samples/patients; - differences in model, disease context,
and cell ascertainment.

Raw module-score magnitudes from mouse and human data will not be
compared directly when normalization, platform, gene detection, or score
reference differs. Within-dataset standardized scores or rank-based
summaries may be used, with clear documentation.

### 13.4 Interpretation categories

Evidence will be described as: - **program detectable:** sufficient
orthologous genes are measured and show the expected pattern; -
**partially detectable:** only a subset of the program is supported; -
**not detected under the current assay/definition:** no adequate signal
is observed; - **not assessable:** insufficient gene coverage, cell
numbers, or sample metadata.

"Not detected" will not automatically be interpreted as biological
absence.

------------------------------------------------------------------------

## 14. Exploratory Analyses (Not Part of the Core Success Criteria)

The following analyses may be considered after completion and review of
the core aims:

-   trajectory or pseudotime analysis;
-   cell-cell communication analysis using tools such as CellChat or
    NicheNet;
-   integration with spatial transcriptomic data if an appropriate
    dataset is identified;
-   additional pathway analyses;
-   expanded cross-dataset comparisons.

These analyses are hypothesis-generating. Pseudotime does not prove
lineage direction or actual cell fate. Cell-cell communication tools
infer candidate ligand-receptor relationships from expression and do not
demonstrate physical interaction or functional signaling. Exploratory
findings will be clearly separated from primary results.

------------------------------------------------------------------------

## 15. Statistical Principles and Multiple Testing

### 15.1 Biological unit

The biological sample (animal or patient, as appropriate) is the unit of
replication for inferential analyses. Cells are nested observations
within samples.

### 15.2 Effect sizes and uncertainty

Results will report effect sizes, confidence intervals where available,
sample counts, cell counts, and adjusted p-values. Statistical
significance will not substitute for biological magnitude or
reproducibility.

### 15.3 Multiple testing

False discovery rate (FDR) correction will be applied within clearly
defined families of related tests, including gene-level differential
expression, pathway enrichment where appropriate, and multiple
program-pair co-occurrence tests.

The testing family and correction method will be documented before
interpretation.

### 15.4 Missingness and low counts

Missing metadata, low cell counts, and insufficient gene detection will
be reported. Samples or cells will not be excluded without documented
criteria. Sensitivity analyses will evaluate the impact of plausible
alternative thresholds.

------------------------------------------------------------------------

## 16. Reproducibility, Software, and Data Management

### 16.1 Computational environment

The primary analysis will use Python and Scanpy-compatible tools.
Additional tools may include: - AnnData / Scanpy; - pandas and NumPy; -
scikit-learn; - statsmodels and SciPy; - Harmony or scVI where
justified; - R-based edgeR, DESeq2, or scCODA workflows where required.

Exact package versions, operating environment, and random seeds will be
recorded. A lock file or fully versioned environment specification will
be maintained once the software stack is finalized.

### 16.2 Repository structure

The project repository will maintain a transparent separation between
raw inputs, processed data, scripts, notebooks, results, and
documentation. Suggested top-level structure:

``` text
Krt8-ADI-Biology/
├── README.md
├── requirements.txt
├── environment.yml
├── config/
│   ├── analysis_config.yaml
│   └── gene_modules.yaml
├── data/
│   ├── raw/
│   ├── metadata/
│   │   ├── original/
│   │   └── processed/
│   └── processed/
├── notebooks/
│   ├── 01_data_audit.ipynb
│   ├── 02_quality_control.ipynb
│   ├── 03_adi_identification.ipynb
│   ├── 04_transcriptional_programs.ipynb
│   ├── 05_temporal_analysis.ipynb
│   └── 06_cross_dataset_analysis.ipynb
├── scripts/
├── src/
├── results/
│   ├── figures/
│   ├── tables/
│   └── reports/
└── docs/
    ├── project_history.md
    ├── supervisor_alignment.md
    ├── research_rationale.md
    ├── data_provenance.md
    ├── metadata_processing.md
    ├── data_dictionary.md
    ├── preprocessing_log.md
    ├── analysis_decisions.md
    ├── methods.md
    └── reproducibility.md
```

### 16.3 Phase I--Phase II linkage

The Phase II README and documentation will link to the Phase I
repository and state clearly: - what Phase I investigated; - which
methodological lessons are carried forward; - which analyses are new in
Phase II; - which claims are not established by Phase I; - how data
files and metadata are independently audited in Phase II.

Phase II will not silently reuse processed objects from Phase I. Any
reused file or result must have a documented source, version,
transformation history, and compatibility assessment.

### 16.4 GitHub data policy

Raw expression matrices and large intermediate objects will generally be
excluded from ordinary Git commits. The repository will include: - data
accession and source documentation; - file inventory and checksums where
feasible; - scripts to download or reconstruct data; - metadata
dictionaries and processing logs; - small illustrative or synthetic test
data only when appropriate and clearly labeled.

No patient-identifiable or restricted information will be uploaded.
Publicly available de-identified data will be handled in accordance with
source terms and repository policies.

------------------------------------------------------------------------

## 17. Limitations

1.  **Single primary discovery dataset:** core findings may depend on
    the GSE141259 design and sampling structure.
2.  **Sampling and replication constraints:** some time points or
    dataset components may have too few biological samples for robust
    inference.
3.  **Operational marker definitions:** Krt8, Sprr1a, and other markers
    do not define lineage or fate by themselves.
4.  **Selection circularity:** Sprr1a-based enrichment in GSE311198
    limits its independence for validating Sprr1a-based ADI definitions.
5.  **Cross-species differences:** mouse bleomycin injury and human
    pulmonary fibrosis differ in disease context, time scale, cell
    composition, and assay.
6.  **Single-cell measurement limitations:** dropout, ambient RNA,
    dissociation bias, and technical effects may affect detection of
    fragile or low-abundance populations.
7.  **Clustering limitations:** clustering depends on feature selection,
    representation, and resolution; stable clusters are not
    automatically biological cell types.
8.  **Program-score limitations:** scores depend on gene-set definition,
    detection, normalization, and background selection.
9.  **Association rather than causation:** transcriptional patterns do
    not establish causal mechanisms, active signaling, or functional
    outcomes.
10. **Temporal inference:** cross-sectional time-course data do not
    track the same cells over time and cannot prove lineage transitions.
11. **Maladaptive indicators:** individual genes such as Cdkn1a, Itgb6,
    Mmp7, Il11, or Il11ra1 are insufficient alone to establish
    senescence, TGFβ pathway activation, IL11 signaling, or irreversible
    pathology.

------------------------------------------------------------------------

## 18. Risks and Mitigation

  -----------------------------------------------------------------------
  Risk                                Mitigation
  ----------------------------------- -----------------------------------
  Insufficient High Resolution        Complete sample-level feasibility
  biological replicates               audit before inferential analysis;
                                      downgrade unsupported comparisons
                                      to descriptive

  ADI definition depends on one       Use broad and stringent
  marker set                          definitions, alternative
                                      marker-positive populations, and
                                      non-ADI epithelial comparisons

  Circularity between selection and   Treat ADI-Core as identity;
  scoring                             emphasize independent program
                                      modules and matched controls

  Clusters driven by one sample or    Stratified subsampling, per-sample
  batch                               recurrence, batch-aware
                                      diagnostics, uncorrected
                                      sensitivity analyses

  Cluster splits/merges obscured by   Use overlap matrices and
  one-to-one matching                 one-to-many correspondence analyses

  False continuous-state conclusion   Pre-specify component/testing
  after component selection           strategy and use multiplicity or
                                      permutation controls

  False co-occurrence due to pooled   Permute within sample/detection
  cells                               strata and report sample-level
                                      summaries

  GSE311198 overinterpreted as        Describe as Sprr1a-enriched
  independent validation              supporting evidence and avoid
                                      validation claims dependent on
                                      Sprr1a

  Cross-species score mismatch        Compare within-dataset patterns and
                                      ortholog-supported direction, not
                                      raw score magnitude

  Scope exceeds available time        Protect core Aims 1--3; treat Aim 4
                                      as conditional and Aim 5 as
                                      exploratory
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 19. Work Plan and Milestones

A 16-week plan is provisional and depends on data availability, metadata
quality, and feasibility outcomes.

  -------------------------------------------------------------------------
  Period                  Work package            Deliverable / checkpoint
  ----------------------- ----------------------- -------------------------
  Weeks 1--2              Dataset inventory,      Audited metadata,
                          metadata audit,         per-sample cell table,
                          sample-level            feasibility report
                          feasibility             

  Weeks 3--4              QC, preprocessing,      QC report, documented
                          batch assessment        processed object

  Weeks 5--6              Epithelial and ADI-like Definition comparison,
                          operational definitions sample-level ADI counts

  Weeks 7--9              Program scoring,        Core Aim 1 results and
                          clustering, stability   decision checkpoint
                          and organization        
                          analysis                

  Weeks 10--11            Program profiles and    Aim 2 tables and figures
                          pseudobulk analysis     where feasible

  Weeks 12--13            Temporal composition    Aim 3 results,
                          and program analysis    inferential/descriptive
                                                  separation

  Weeks 14--15            GSE311198 and GSE135893 Conditional Aim 4 results
                          supporting analyses     

  Week 16                 Synthesis,              Reproducible report and
                          documentation, figures, manuscript-oriented
                          supervisor report       outline
  -------------------------------------------------------------------------

### Week 9 core checkpoint

At the end of Week 9, the project will review: - whether the ADI-like
definition is sufficiently robust for the biological questions; -
whether candidate patterns recur across samples; - whether the
organization classification is supported; - whether the remaining scope
is realistic.

If the core analysis is not sufficiently supported, the project will
narrow rather than add exploratory methods.

------------------------------------------------------------------------

## 20. Supervisor Recommendations and Proposal Alignment

The proposal was revised in response to the supervisor's recommendation
to move from a primarily methodological sensitivity analysis toward a
biologically focused question about heterogeneity within Krt8⁺ ADI-like
cells.

  ----------------------------------------------------------------------------
  Supervisor              Response in Version 4.4      Proposal location
  recommendation                                       
  ----------------------- ---------------------------- -----------------------
  Move beyond clustering  Central question focuses on  Sections 1, 2, 4
  robustness toward a     organization and temporal    
  biological question     variation of transcriptional 
                          programs                     

  Ask whether Krt8⁺ ADI   Discrete, continuous,        Sections 10--11
  is homogeneous or       overlapping, and             
  contains distinct       inconclusive outcomes are    
  molecular states        explicitly evaluated         

  Examine molecular       AT1                          Sections 2--3, 9, 11
  programs associated     differentiation-associated   
  with repair versus      and separately reported      
  persistent fibrosis     maladaptive                  
                          remodeling-associated        
                          indicators are assessed as   
                          associations, not fates      

  Consider temporal       Sample-aware temporal        Section 12
  changes after injury    composition and program      
                          analyses are included,       
                          conditional on feasibility   

  Use independent mouse   GSE311198 is carefully       Sections 5, 13
  and human datasets      framed as Sprr1a-enriched    
                          supporting evidence;         
                          GSE135893 is used for human  
                          program-level comparison     

  Conduct focused         Knowledge gap and novelty    Section 3
  literature review to    are framed around program    
  establish a specific    organization, overlap, and   
  unresolved question     temporal variation; final    
                          claims remain subject to     
                          literature review            

  Retain the initial      Phase I--Phase II            Sections 2.4, 16.3
  sensitivity analysis as relationship is explicitly   
  a methodological        described without treating   
  foundation              Phase I as biological        
                          validation                   
  ----------------------------------------------------------------------------

This alignment table describes how the proposal responds to the
supervisor's stated direction. It does not imply that the supervisor has
approved the revised proposal or that all proposed analyses are already
feasible.

------------------------------------------------------------------------

## 21. Expected Results and Interpretation Framework

The study is not designed to guarantee discovery of a new cell subtype.
Several outcomes are possible:

### Outcome A: Evidence consistent with discrete program-associated states

If multiple program-associated states are reproducible across samples
and supported by non-defining genes, the study may describe candidate
transcriptional states within the operational ADI-like compartment.
These will remain candidate states until supported by independent
functional or lineage evidence.

### Outcome B: Evidence consistent with continuous variation

If program scores vary gradually without reproducible discrete
boundaries, the study may support a continuum-like organization. This
will not be interpreted as proof of a developmental trajectory.

### Outcome C: Evidence of overlapping programs

If cells frequently express multiple program families beyond an
appropriate null expectation, the study may support overlapping
transcriptional programs rather than mutually exclusive states.

### Outcome D: Mixed organization

Different program families may show different organizational patterns.
For example, one program may be concentrated in a subset while another
varies continuously or overlaps with it. The analysis will allow such
mixed conclusions.

### Outcome E: Inconclusive evidence

If sample size, gene detection, metadata, or reproducibility are
inadequate, the study will report the limits of inference and identify
the additional data needed.

Across all outcomes, transcriptional association will not be equated
with cell fate, functional regeneration, irreversible pathology, or
causal signaling.

------------------------------------------------------------------------

## 22. Conclusion

This project builds on a prior methodological assessment of Krt8⁺
ADI-like population identification and advances to a biologically
focused analysis of transcriptional program organization during lung
injury and repair.

Its central contribution is not a predetermined claim of new ADI
subtypes. Rather, it is a reproducible and sample-aware assessment of
whether AT1 differentiation-associated, interferon-associated, and
maladaptive remodeling-associated transcriptional programs are organized
as discrete states, continuous gradients, overlapping patterns, or
remain unresolved within an operationally defined Krt8⁺ ADI-like
epithelial compartment.

By explicitly addressing marker circularity, biological replication,
metadata provenance, dataset ascertainment, temporal inference, and
cross-species limitations, the project aims to produce a defensible
analysis that responds to the supervisor's biological direction while
preserving the methodological rigor established in Phase I.

------------------------------------------------------------------------

## Selected References and Literature Review Note

The final bibliography should be verified against the original
publications and updated during the focused literature review. The
following studies and concepts are relevant starting points identified
during proposal development; their populations and terminology must not
be treated as interchangeable without direct comparison.

-   Strunz et al. (2020): transitional alveolar epithelial states during
    lung regeneration.
-   Kobayashi et al. (2020): alveolar epithelial transitional responses
    following injury.
-   Wang et al. (2023): Krt8-associated transitional epithelial programs
    in lung injury/repair contexts.
-   Franzén et al. (2024): AbBa-related epithelial/niche observations.
-   Castaldi et al. (2025): regenerative alveolar transitional
    populations (RATPs).
-   Peng et al. (2026): Sprr1a reporter/enrichment-related ADI study and
    GSE311198.
-   Sahasrabudhe et al. (2026, preprint): ETC/DTC-related epithelial
    states.
-   Ke and Cardoso (2026): AB1/AB2-related human pulmonary fibrosis
    epithelial observations.
-   Zhao et al. (2026, preprint): ABI/iABI-related epithelial states.

**Bibliographic verification required:** confirm exact titles, author
lists, journal/preprint status, DOI or stable identifier, and the
precise experimental definition of each reported population before
submission. The proposal should cite primary sources for every gene
module and biological interpretation. Preprints should be labeled as
preprints and not presented as peer-reviewed evidence.

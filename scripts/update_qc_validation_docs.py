from pathlib import Path

sections = {
    "docs/decision_log.md": r"""
## D05 — Raw counts and H5AD gene-set reconciliation

**Status: Confirmed**

- The raw Matrix Market matrix contains 32,559 cells × 24,051 genes.
- The existing H5AD contains the same 32,559 cells but 18,952 genes.
- All 18,952 H5AD genes are present in the raw matrix; there are no H5AD-only genes.
- The H5AD therefore represents a subset of the raw gene universe, with 5,099 raw genes absent.
- Raw row sums restricted to the 18,952 shared genes exactly reproduce H5AD `total_counts` for all 32,559 cells.
- Raw detected-gene counts restricted to the shared genes exactly reproduce H5AD `n_genes_by_counts` for all cells.

**Decision:** Use the complete 24,051-gene raw count matrix as the primary Phase II count source. Treat the existing H5AD as a processed, gene-filtered auxiliary object, not as the primary count matrix.

## D06 — QC metric provenance

**Status: Confirmed with qualifications**

- Raw matrix-derived detected-gene counts exactly match metadata `n_genes` for all cells.
- The H5AD `total_counts_mt` exactly matches mitochondrial counts recalculated from the raw matrix using the 25 genes marked mitochondrial in H5AD `var`.
- Metadata `percent_mito` agrees with the raw mitochondrial fraction to within a maximum absolute difference of approximately 0.000139 (fraction units).
- H5AD `pct_counts_mt` is highly correlated with the raw calculation, with small numerical differences.
- Metadata `n_counts` does not represent raw library size: its correlation with raw row sums is weak (Pearson r approximately -0.0533).

**Decision:** Derive library size, detected genes, and mitochondrial fraction directly from the complete raw count matrix for Phase II. Preserve original metadata QC columns for provenance, but do not use `n_counts` as library size.

## D07 — Existing H5AD expression representation

**Status: Confirmed**

- Existing H5AD has 18,952 genes, no `.raw`, and no layers.
- Its `X` contains non-integer values and is not a raw count matrix.
- The exact transformation history of `X` is not fully established by the available H5AD metadata.

**Decision:** Do not use existing H5AD `X` as raw counts or as the primary expression input for count-based analyses. Retain the file as an auxiliary reference for prior annotations and processing history.
""",

    "docs/methods.md": r"""
## Raw count and H5AD validation

The original Matrix Market file was verified to contain 32,559 cells and 24,051 genes. Barcode and metadata identifiers matched exactly across the raw inputs and the existing H5AD.

The existing H5AD contains 18,952 genes, all of which are present in the raw gene set. The 5,099 remaining raw genes are absent from this processed object. Restricting the raw matrix to the H5AD gene set reproduces H5AD `total_counts` and `n_genes_by_counts` exactly for every cell.

The H5AD expression matrix contains non-integer values and has neither `.raw` nor layers. Its transformation provenance is not fully established. It is therefore not used as the primary raw-count source.

### QC metric derivation

Phase II QC metrics will be derived from the complete raw count matrix:

- Library size: sum of raw counts across all 24,051 genes per cell.
- Detected genes: number of genes with a count greater than zero per cell.
- Mitochondrial counts: sum of counts across the 25 mitochondrial genes identified by the existing H5AD gene annotation, after matching gene identifiers to the raw matrix.
- Mitochondrial fraction: mitochondrial counts divided by total raw counts.

Raw-derived detected-gene counts exactly match metadata `n_genes`. Raw-derived mitochondrial fraction agrees with metadata `percent_mito` within a maximum absolute difference of approximately 0.000139 in fraction units. H5AD `total_counts_mt` matches raw-derived mitochondrial counts exactly.

Metadata `n_counts` does not agree with raw library size and must not be used as a library-size measure. Original metadata columns will be preserved for traceability.

No cell filtering threshold has been selected or applied at this stage.
""",

    "docs/analysis_plan.md": r"""
## Completed: raw count and QC provenance audit

The raw count matrix, barcode file, cell metadata, and existing H5AD have been reconciled.

Key findings:

1. All 32,559 cells match across raw inputs and H5AD.
2. The raw matrix contains 24,051 genes; the existing H5AD contains a subset of 18,952 genes.
3. Raw counts restricted to the H5AD gene set reproduce H5AD `total_counts` and `n_genes_by_counts` exactly.
4. Raw-derived detected-gene counts match metadata `n_genes` exactly.
5. Raw-derived mitochondrial fraction agrees closely with metadata `percent_mito`; H5AD `total_counts_mt` matches exactly.
6. Metadata `n_counts` is not a valid substitute for raw library size.
7. Existing H5AD `X` is non-integer and is not suitable as the primary raw-count input.

### Updated implementation plan

- Build the Phase II primary AnnData object from the complete 24,051-gene raw count matrix.
- Preserve all original cell metadata and add explicitly named raw-derived QC columns.
- Keep the existing H5AD as an auxiliary processed reference.
- Do not apply QC exclusions until distributions, sample-level patterns, and biological implications have been reviewed.
"""
}

for filename, content in sections.items():
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)

    marker = content.strip().splitlines()[0]

    old = path.read_text(encoding="utf-8") if path.exists() else ""

    if marker in old:
        print(f"SKIPPED (already documented): {filename}")
        continue

    with path.open("a", encoding="utf-8") as f:
        f.write("\n\n" + content.strip() + "\n")

    print(f"UPDATED: {filename}")

print("\nDocumentation update complete.")

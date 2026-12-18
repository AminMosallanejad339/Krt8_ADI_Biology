from pathlib import Path
import gzip
import pandas as pd

BASE = Path("/mnt/e/Projection/Krt8-ADI-Biology")
RAW = BASE / "data/raw/GSE135893"
OUTDIR = BASE / "results/tables/GSE135893_metadata_audit"
OUTDIR.mkdir(parents=True, exist_ok=True)

barcode_file = RAW / "GSE135893_barcodes.tsv.gz"
metadata_file = RAW / "GSE135893_IPF_metadata.csv.gz"

with gzip.open(barcode_file, "rt") as f:
    barcodes = [line.strip() for line in f if line.strip()]

metadata = pd.read_csv(
    metadata_file,
    compression="gzip",
    sep=None,
    engine="python",
    dtype=str
)

metadata_id_col = metadata.columns[0]

# Prefix is the part before the first underscore.
barcode_df = pd.DataFrame({"barcode_id": barcodes})
barcode_df["prefix"] = barcode_df["barcode_id"].str.split("_", n=1).str[0]

metadata["barcode_id"] = metadata[metadata_id_col].astype(str)
metadata["prefix"] = metadata["barcode_id"].str.split("_", n=1).str[0]

# Verify that every metadata barcode is present in the matrix barcode list.
barcode_set = set(barcodes)
metadata["present_in_matrix"] = metadata["barcode_id"].isin(barcode_set)

# Counts by barcode prefix in the full matrix and annotated metadata.
raw_counts = (
    barcode_df.groupby("prefix")
    .size()
    .rename("raw_matrix_cells")
)

meta_counts = (
    metadata.groupby("prefix")
    .size()
    .rename("metadata_cells")
)

prefix_summary = pd.concat([raw_counts, meta_counts], axis=1).fillna(0).astype(int)
prefix_summary["unannotated_matrix_cells"] = (
    prefix_summary["raw_matrix_cells"] - prefix_summary["metadata_cells"]
)
prefix_summary = prefix_summary.sort_values(
    "raw_matrix_cells", ascending=False
)
prefix_summary.to_csv(OUTDIR / "barcode_prefix_counts.csv")

# Compare barcode prefix and orig.ident.
if "orig.ident" in metadata.columns:
    mapping = (
        metadata.groupby(["prefix", "orig.ident"], dropna=False)
        .size()
        .reset_index(name="cell_count")
        .sort_values(["prefix", "cell_count"], ascending=[True, False])
    )
    mapping.to_csv(OUTDIR / "barcode_prefix_vs_orig_ident.csv", index=False)

    metadata["prefix_matches_orig_ident"] = (
        metadata["prefix"] == metadata["orig.ident"]
    )
else:
    metadata["prefix_matches_orig_ident"] = False

# Sample-level inventory for the annotated subset.
sample_cols = [
    c for c in ["Sample_Name", "Diagnosis", "Sample_Source", "Status"]
    if c in metadata.columns
]
if sample_cols:
    sample_summary = (
        metadata.groupby(sample_cols, dropna=False)
        .agg(
            metadata_cells=("barcode_id", "size"),
            unique_orig_ident=("orig.ident", "nunique")
            if "orig.ident" in metadata.columns
            else ("barcode_id", "nunique"),
            all_barcodes_in_matrix=("present_in_matrix", "all"),
            prefix_match_fraction=("prefix_matches_orig_ident", "mean"),
        )
        .reset_index()
    )
    sample_summary.to_csv(
        OUTDIR / "sample_annotation_coverage.csv", index=False
    )

# Summary
print("=== BARCODE / SAMPLE MAPPING AUDIT ===")
print(f"Raw matrix barcodes: {len(barcodes):,}")
print(f"Metadata rows: {len(metadata):,}")
print(f"Metadata barcodes found in matrix: {metadata['present_in_matrix'].sum():,}")
print(f"Metadata barcodes absent from matrix: {(~metadata['present_in_matrix']).sum():,}")
print(f"Unique raw barcode prefixes: {barcode_df['prefix'].nunique():,}")
print(f"Unique metadata barcode prefixes: {metadata['prefix'].nunique():,}")

if "orig.ident" in metadata.columns:
    print(
        "Prefix == orig.ident: "
        f"{metadata['prefix_matches_orig_ident'].sum():,} / {len(metadata):,} "
        f"({metadata['prefix_matches_orig_ident'].mean():.1%})"
    )
    print("Unique orig.ident:", metadata["orig.ident"].nunique())

print("\n=== LARGEST PREFIX GROUPS ===")
print(prefix_summary.head(25).to_string())

print("\nSaved:")
print(OUTDIR / "barcode_prefix_counts.csv")
print(OUTDIR / "barcode_prefix_vs_orig_ident.csv")
print(OUTDIR / "sample_annotation_coverage.csv")

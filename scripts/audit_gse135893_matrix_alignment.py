from pathlib import Path
import gzip
import pandas as pd

BASE = Path("/mnt/e/Projection/Krt8-ADI-Biology")
RAW = BASE / "data/raw/GSE135893"
OUT = BASE / "results/reports/GSE135893_matrix_alignment_audit.txt"

genes_file = RAW / "GSE135893_genes.tsv.gz"
barcodes_file = RAW / "GSE135893_barcodes.tsv.gz"
matrix_file = RAW / "GSE135893_matrix.mtx.gz"
metadata_file = RAW / "GSE135893_IPF_metadata.csv.gz"

def read_lines(path):
    with gzip.open(path, "rt") as f:
        return [line.rstrip("\r\n") for line in f]

def unique_audit(values):
    values = [x for x in values if x != ""]
    return len(values), len(set(values)), len(values) - len(set(values))

report = []

# 1. Inspect file previews
for label, path in [
    ("GENES", genes_file),
    ("BARCODES", barcodes_file),
    ("MATRIX", matrix_file),
]:
    report.append(f"\n[{label} FILE PREVIEW]")
    with gzip.open(path, "rt") as f:
        for i, line in enumerate(f):
            report.append(line.rstrip("\r\n"))
            if i >= 7:
                break

# 2. Read gene and barcode identifiers
genes = read_lines(genes_file)
barcodes = read_lines(barcodes_file)

gene_n, gene_unique, gene_dup = unique_audit(genes)
barcode_n, barcode_unique, barcode_dup = unique_audit(barcodes)

report.append("\n[GENE/BARCODE INVENTORY]")
report.append(f"Gene rows: {gene_n}")
report.append(f"Unique gene rows: {gene_unique}")
report.append(f"Duplicate gene rows: {gene_dup}")
report.append(f"Barcode rows: {barcode_n}")
report.append(f"Unique barcodes: {barcode_unique}")
report.append(f"Duplicate barcodes: {barcode_dup}")

# 3. Read Matrix Market dimensions without loading matrix values
with gzip.open(matrix_file, "rt") as f:
    header = f.readline().strip()
    dimension_line = None
    for line in f:
        line = line.strip()
        if line and not line.startswith("%"):
            dimension_line = line
            break

if dimension_line is None:
    raise RuntimeError("Could not find Matrix Market dimensions.")

dims = [int(x) for x in dimension_line.split()]
if len(dims) != 3:
    raise RuntimeError(f"Unexpected Matrix Market dimension line: {dimension_line}")

n_rows, n_cols, nnz = dims
report.append("\n[MATRIX MARKET]")
report.append(f"Header: {header}")
report.append(f"Dimension line: {dimension_line}")
report.append(f"Rows: {n_rows}")
report.append(f"Columns: {n_cols}")
report.append(f"Nonzero entries: {nnz}")

# 4. Read metadata and inspect likely barcode column
metadata = pd.read_csv(
    metadata_file,
    compression="gzip",
    sep=None,
    engine="python",
    dtype=str
)

report.append("\n[METADATA]")
report.append(f"Rows: {len(metadata)}")
report.append(f"Columns: {list(metadata.columns)}")
report.append("First 5 values in first column:")
report.extend(metadata.iloc[:5, 0].astype(str).tolist())

# GEO cell metadata commonly stores cell barcodes in its first column.
metadata_ids = metadata.iloc[:, 0].astype(str).tolist()
meta_n, meta_unique, meta_dup = unique_audit(metadata_ids)

report.append(f"First-column rows: {meta_n}")
report.append(f"First-column unique values: {meta_unique}")
report.append(f"First-column duplicates: {meta_dup}")

# 5. Exact barcode comparison
barcode_set = set(barcodes)
metadata_set = set(metadata_ids)

report.append("\n[BARCODE ALIGNMENT]")
report.append(f"Metadata IDs exactly equal barcode list in order: {metadata_ids == barcodes}")
report.append(f"Same barcode sets: {metadata_set == barcode_set}")
report.append(f"Metadata IDs absent from barcode file: {len(metadata_set - barcode_set)}")
report.append(f"Barcodes absent from metadata: {len(barcode_set - metadata_set)}")

if metadata_set - barcode_set:
    report.append("Examples metadata-only: " + repr(list(metadata_set - barcode_set)[:10]))
if barcode_set - metadata_set:
    report.append("Examples barcode-only: " + repr(list(barcode_set - metadata_set)[:10]))

# 6. Dimension consistency
report.append("\n[DIMENSION CONSISTENCY]")
report.append(f"Matrix rows == gene rows: {n_rows == gene_n}")
report.append(f"Matrix columns == barcode rows: {n_cols == barcode_n}")
report.append(f"Matrix columns == metadata rows: {n_cols == len(metadata)}")
report.append(f"Matrix rows == barcode rows: {n_rows == barcode_n}")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(report) + "\n", encoding="utf-8")

print("\n".join(report))
print(f"\nReport saved: {OUT}")

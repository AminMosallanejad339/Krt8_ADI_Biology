
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

sections = {
    "decision_log.md": (
        "D13 — Official GEO source-file verification",
        """
### D13 — Official GEO source-file verification

**Decision:** The Phase II primary raw-count source is verified against the official GSE141259 GEO supplementary files.

Evidence:
- SHA-256 hashes of the raw count matrix, barcode file, and gene file are identical between the official GEO downloads and the Phase I source files.
- Matrix dimensions are 32,559 cells × 24,051 genes.
- Matrix rows correspond to barcodes; matrix columns correspond to genes.
- Barcode and gene identifiers are unique.
- Matrix dimensions match the corresponding barcode and gene counts.

The GEO series/sample description reports 34,068 High Resolution cells, but the official downloadable matrix and barcode file contain 32,559 cells. The discrepancy is therefore in the GEO descriptive metadata, not evidence of cell loss during transfer to Phase II.

Five sample records differ by one cell between the GEO `number of cells` characteristic and the actual local barcode count. The largest discrepancy is muc9297: GEO descriptive metadata reports 1,552 cells, whereas the official matrix contains 48 cells for this identifier.

**Decision:** Retain the verified 32,559-cell matrix without adding, removing, or reconstructing cells. Use actual matrix/barcode contents as the authoritative source for cell counts. Preserve GEO descriptive discrepancies as documented metadata limitations.

Biological independence at the animal level remains unconfirmed and must be investigated separately before inferential sample-level analyses.
"""
    ),
    "methods.md": (
        "Official GEO source-file verification",
        """
### Official GEO source-file verification

The three official GSE141259 High Resolution supplementary files (raw count matrix, barcodes, and genes) were downloaded independently and compared with the Phase I source files using SHA-256 checksums. All three file hashes were identical.

The official matrix was independently inspected. Its shape was 32,559 × 24,051, corresponding to 32,559 cell barcodes and 24,051 gene identifiers. Matrix rows matched barcodes, columns matched genes, and both identifier lists contained unique entries.

The GEO descriptive metadata reports 34,068 cells, which does not agree with the official downloadable matrix. Per-sample comparison identified a major discrepancy for muc9297 (1,552 reported versus 48 observed) and one-cell discrepancies for muc9269, muc9277, muc9281, muc9292, and muc9295.

For all downstream analyses, actual matrix contents and barcode records are authoritative for cell counts. GEO descriptive cell-count fields are retained as source metadata but are not used to reconstruct or modify the count matrix.
"""
    ),
    "analysis_plan.md": (
        "Official GEO source verification completed",
        """
### Official GEO source verification completed

- [x] Download official High Resolution matrix, barcode, and gene files.
- [x] Compare SHA-256 hashes against Phase I source files.
- [x] Verify matrix orientation and dimensions.
- [x] Verify barcode and gene uniqueness.
- [x] Compare GEO descriptive cell counts with observed local sample counts.

**Outcome:** The official GEO files are byte-identical to the Phase I source files. The verified primary dataset contains 32,559 cells and 24,051 genes. The GEO descriptive metadata discrepancy (34,068 reported cells) is documented; no cells will be added, removed, or reconstructed on this basis.

**Remaining feasibility item:** Establish whether GEO samples represent independent animals. Distinct GSM/BioSample accessions alone are not sufficient evidence of animal-level biological replication. Inferential sample-level analysis remains on hold until this is clarified.
"""
    )
}

for filename, (heading, body) in sections.items():
    path = DOCS / filename

    if not path.exists():
        raise FileNotFoundError(f"Required documentation file not found: {path}")

    current = path.read_text(encoding="utf-8")

    if heading in current:
        print(f"ALREADY RECORDED: {filename}")
        continue

    with path.open("a", encoding="utf-8") as f:
        f.write("\n\n" + body.strip() + "\n")

    print(f"UPDATED: {filename}")

print("\nD13 GEO source verification documentation complete.")

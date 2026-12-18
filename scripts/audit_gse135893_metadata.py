from pathlib import Path
import pandas as pd
import gzip
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/raw/GSE135893"
REPORT = ROOT / "results/reports/GSE135893_metadata_audit.txt"
TABLES = ROOT / "results/tables/GSE135893_metadata_audit"

META = DATA / "GSE135893_IPF_metadata.csv.gz"
SOFT = DATA / "GSE135893_family.soft.gz"

if not META.exists() or not SOFT.exists():
    raise FileNotFoundError("Required GSE135893 metadata files are missing.")

TABLES.mkdir(parents=True, exist_ok=True)
REPORT.parent.mkdir(parents=True, exist_ok=True)

# Read metadata without modifying the source.
df = pd.read_csv(
    META,
    compression="gzip",
    sep=None,
    engine="python"
)

lines = []
def add(text=""):
    lines.append(str(text))

add("GSE135893 METADATA AUDIT")
add("=" * 70)
add(f"Metadata dimensions: {df.shape[0]} rows x {df.shape[1]} columns")
add(f"Duplicate rows: {df.duplicated().sum()}")
add()

add("COLUMN INVENTORY")
add("-" * 70)
inventory = pd.DataFrame({
    "column": df.columns,
    "dtype": [str(df[c].dtype) for c in df.columns],
    "missing_n": [int(df[c].isna().sum()) for c in df.columns],
    "missing_pct": [round(float(df[c].isna().mean() * 100), 3) for c in df.columns],
    "unique_n": [int(df[c].nunique(dropna=True)) for c in df.columns],
})
add(inventory.to_string(index=False))
inventory.to_csv(TABLES / "column_inventory.csv", index=False)
add()

# Candidate fields are identified by names only, not assumed to be definitive.
patterns = {
    "patient_or_subject": r"patient|subject|donor|individual|case",
    "diagnosis_or_condition": r"diagnos|disease|condition|status|group|phenotype",
    "sample_or_library": r"sample|specimen|library|orig.ident|gsm|accession",
    "cell_identity": r"cell.?type|cluster|annotation|class",
    "treatment_or_exposure": r"treat|exposure|therapy|bleo",
    "tissue": r"tissue|organ|source",
}

add("CANDIDATE METADATA FIELDS")
add("-" * 70)
for label, pattern in patterns.items():
    matches = [c for c in df.columns if re.search(pattern, str(c), re.I)]
    add(f"{label}: {matches if matches else 'NONE FOUND'}")
add()

# Summarize all low-cardinality columns, preserving original labels.
add("LOW-CARDINALITY COLUMN VALUE COUNTS")
add("-" * 70)
for c in df.columns:
    nunique = df[c].nunique(dropna=True)
    if 1 <= nunique <= 40:
        add(f"\n[{c}] unique={nunique}, missing={df[c].isna().sum()}")
        vc = df[c].astype("string").fillna("<NA>").value_counts(dropna=False)
        add(vc.head(40).to_string())

# Save candidate frequency tables for relevant columns.
for label, pattern in patterns.items():
    matches = [c for c in df.columns if re.search(pattern, str(c), re.I)]
    for c in matches:
        if df[c].nunique(dropna=True) <= 500:
            safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(c))
            counts = (
                df[c].astype("string").fillna("<NA>")
                .value_counts(dropna=False)
                .rename_axis("value")
                .reset_index(name="cell_count")
            )
            counts.to_csv(TABLES / f"value_counts_{safe}.csv", index=False)

# Parse GEO SOFT GSM blocks and retain all characteristics.
add("\nGEO SOFT GSM RECORDS")
add("-" * 70)
gsm_records = []
current = None

with gzip.open(SOFT, "rt", encoding="utf-8", errors="replace") as f:
    for raw in f:
        line = raw.rstrip("\n")
        if line.startswith("^SAMPLE = "):
            if current:
                gsm_records.append(current)
            current = {"gsm": line.split("=", 1)[1].strip(),
                       "characteristics": []}
        elif current is not None:
            if line.startswith("!Sample_title = "):
                current["title"] = line.split("=", 1)[1].strip()
            elif line.startswith("!Sample_source_name_ch1 = "):
                current["source"] = line.split("=", 1)[1].strip()
            elif line.startswith("!Sample_organism_ch1 = "):
                current["organism"] = line.split("=", 1)[1].strip()
            elif line.startswith("!Sample_platform_id = "):
                current["platform"] = line.split("=", 1)[1].strip()
            elif line.startswith("!Sample_characteristics_ch1 = "):
                current["characteristics"].append(
                    line.split("=", 1)[1].strip()
                )
    if current:
        gsm_records.append(current)

add(f"GSM record count: {len(gsm_records)}")
for rec in gsm_records:
    add(f"\n{rec.get('gsm', '')} | {rec.get('title', '')}")
    add(f"  source: {rec.get('source', '')}")
    add(f"  organism: {rec.get('organism', '')}")
    add(f"  platform: {rec.get('platform', '')}")
    for ch in rec.get("characteristics", []):
        add(f"  characteristic: {ch}")

gsm_df = pd.DataFrame([
    {
        "gsm": r.get("gsm"),
        "title": r.get("title"),
        "source": r.get("source"),
        "organism": r.get("organism"),
        "platform": r.get("platform"),
        "characteristics": " | ".join(r.get("characteristics", [])),
    }
    for r in gsm_records
])
gsm_df.to_csv(TABLES / "GEO_GSM_inventory.csv", index=False)

add("\nAUDIT LIMITATIONS")
add("-" * 70)
add("- Column names and value distributions are descriptive; they do not prove patient identity.")
add("- A sample/library identifier is not automatically an independent patient.")
add("- GEO GSM count is not automatically the biological replicate count.")
add("- No cells were filtered and no expression analysis was performed.")
add("- Raw metadata and SOFT files were not modified.")

REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

print(f"Metadata shape: {df.shape}")
print(f"GSM records parsed: {len(gsm_records)}")
print(f"Report: {REPORT}")
print(f"Tables: {TABLES}")
print("\nAudit completed. No raw data modified.")

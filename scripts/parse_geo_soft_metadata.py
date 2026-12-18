
from pathlib import Path
import gzip
import re
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

SOFT = ROOT / "data/metadata/external/GSE141259_family.soft.gz"
OUT = ROOT / "results/tables/replicate_audit"
REPORT = ROOT / "results/reports"

OUT.mkdir(parents=True, exist_ok=True)
REPORT.mkdir(parents=True, exist_ok=True)

if not SOFT.exists():
    raise FileNotFoundError(SOFT)

records = []
current = None

with gzip.open(SOFT, "rt", encoding="utf-8", errors="replace") as f:
    for line in f:
        line = line.rstrip("\n")

        if line.startswith("^SAMPLE = "):
            if current is not None:
                records.append(current)

            current = {
                "geo_accession": line.split("=", 1)[1].strip()
            }
            continue

        if current is None or not line.startswith("!Sample_"):
            continue

        key, value = line.split("=", 1)
        key = key.replace("!Sample_", "").strip()
        value = value.strip().strip('"')

        if key in current:
            current[key] += " | " + value
        else:
            current[key] = value

if current is not None:
    records.append(current)

df = pd.DataFrame(records)

if df.empty:
    raise RuntimeError("No GEO sample records were parsed.")

# Identify High Resolution samples using title/source/description.
search_columns = [
    c for c in [
        "title", "source_name_ch1", "description",
        "characteristics_ch1"
    ] if c in df.columns
]

text = df[search_columns].fillna("").astype(str).agg(
    " ".join, axis=1
)

high_resolution = text.str.contains(
    r"high.?resolution|hires",
    case=False,
    regex=True
)

hr = df.loc[high_resolution].copy()

# Extract muc identifiers where available.
hr["muc_identifier"] = text.loc[high_resolution].str.extract(
    r"(muc\d+)", flags=re.IGNORECASE
)

# Save all GEO sample records and High Resolution subset.
df.to_csv(
    OUT / "GSE141259_all_GEO_samples.csv",
    index=False
)

hr.to_csv(
    OUT / "GSE141259_high_resolution_GEO_samples.csv",
    index=False
)

# Compact report with the fields needed for replicate assessment.
preferred = [
    "geo_accession",
    "title",
    "muc_identifier",
    "source_name_ch1",
    "characteristics_ch1",
    "description",
    "biosample",
    "relation"
]

available = [c for c in preferred if c in hr.columns]
compact = hr[available].copy()

compact.to_csv(
    OUT / "GSE141259_high_resolution_sample_details.csv",
    index=False
)

report_path = REPORT / "GEO_sample_metadata_report.txt"

with report_path.open("w", encoding="utf-8") as f:
    f.write("GSE141259 GEO SAMPLE METADATA AUDIT\n")
    f.write("=" * 65 + "\n\n")
    f.write(f"Total GEO sample records: {len(df)}\n")
    f.write(f"High Resolution records detected: {len(hr)}\n\n")
    f.write("AVAILABLE FIELDS:\n")
    f.write("\n".join(df.columns.astype(str)))
    f.write("\n\nHIGH RESOLUTION SAMPLE DETAILS:\n")
    f.write(compact.to_string(index=False))
    f.write(
        "\n\nLIMITATION:\n"
        "A distinct GEO sample accession or library title does not "
        "by itself prove that samples came from independent animals.\n"
        "Animal-level independence must be supported by explicit "
        "study metadata or the original experimental documentation.\n"
    )

print("GEO metadata parsing completed.")
print("Total GEO samples:", len(df))
print("High Resolution samples:", len(hr))
print("Outputs:", OUT)
print("Report:", report_path)

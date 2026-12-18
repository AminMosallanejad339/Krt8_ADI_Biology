
from pathlib import Path
import pandas as pd
import scanpy as sc
import csv

# --------------------------------------------------
# Paths
# --------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
PHASE_I_ROOT = Path("/mnt/e/Projection/scRNAseq-egfp-krt8-adi")

H5AD_PATH = (
    PROJECT_ROOT
    / "data/processed/GSE141259_primary_raw.h5ad"
)

OUTPUT_DIR = PROJECT_ROOT / "results/tables/replicate_audit"
REPORT_DIR = PROJECT_ROOT / "results/reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 1. Load AnnData metadata only
# --------------------------------------------------
print("=== BIOLOGICAL REPLICATE AUDIT ===")

if not H5AD_PATH.exists():
    raise FileNotFoundError(H5AD_PATH)

adata = sc.read_h5ad(H5AD_PATH, backed="r")

required = ["sample_id", "identifier", "time_point"]

missing = [x for x in required if x not in adata.obs.columns]
if missing:
    raise ValueError(f"Missing required obs columns: {missing}")

obs = adata.obs[required].copy()

for col in required:
    obs[col] = obs[col].astype("string").str.strip()

print(f"Cells: {adata.n_obs}")
print(f"Samples: {obs['sample_id'].nunique()}")
print(f"Identifiers: {obs['identifier'].nunique()}")
print(f"Time points: {obs['time_point'].nunique()}")

adata.file.close()

# --------------------------------------------------
# 2. Sample-level mapping
# --------------------------------------------------
mapping = (
    obs.groupby("sample_id", observed=True, dropna=False)
    .agg(
        n_cells=("sample_id", "size"),
        n_identifiers=("identifier", "nunique"),
        n_time_points=("time_point", "nunique"),
        identifiers=("identifier", lambda x: "; ".join(
            sorted(x.dropna().unique().tolist())
        )),
        time_points=("time_point", lambda x: "; ".join(
            sorted(x.dropna().unique().tolist())
        )),
    )
    .reset_index()
)

mapping.to_csv(
    OUTPUT_DIR / "sample_identifier_mapping.csv",
    index=False
)

# --------------------------------------------------
# 3. Identifier-to-sample mapping
# --------------------------------------------------
identifier_mapping = (
    obs.groupby("identifier", observed=True, dropna=False)
    .agg(
        n_cells=("identifier", "size"),
        n_samples=("sample_id", "nunique"),
        n_time_points=("time_point", "nunique"),
        sample_ids=("sample_id", lambda x: "; ".join(
            sorted(x.dropna().unique().tolist())
        )),
        time_points=("time_point", lambda x: "; ".join(
            sorted(x.dropna().unique().tolist())
        )),
    )
    .reset_index()
)

identifier_mapping.to_csv(
    OUTPUT_DIR / "identifier_sample_mapping.csv",
    index=False
)

# --------------------------------------------------
# 4. Replicate counts per time point
# --------------------------------------------------
time_summary = (
    obs.groupby("time_point", observed=True, dropna=False)
    .agg(
        n_cells=("sample_id", "size"),
        n_samples=("sample_id", "nunique"),
        n_identifiers=("identifier", "nunique"),
    )
    .reset_index()
    .sort_values("time_point")
)

time_summary.to_csv(
    OUTPUT_DIR / "replicate_counts_by_timepoint.csv",
    index=False
)

# --------------------------------------------------
# 5. Sample x time x identifier table
# --------------------------------------------------
sample_time = (
    obs.groupby(
        ["time_point", "sample_id", "identifier"],
        observed=True,
        dropna=False
    )
    .size()
    .reset_index(name="n_cells")
    .sort_values(["time_point", "sample_id"])
)

sample_time.to_csv(
    OUTPUT_DIR / "sample_time_identifier_cells.csv",
    index=False
)

# --------------------------------------------------
# 6. Check one-to-one relationships
# --------------------------------------------------
sample_identifier_pairs = (
    obs[["sample_id", "identifier"]]
    .drop_duplicates()
)

identifier_sample_pairs = (
    obs[["identifier", "sample_id"]]
    .drop_duplicates()
)

sample_to_identifier_counts = (
    sample_identifier_pairs.groupby("sample_id", dropna=False)
    .size()
)

identifier_to_sample_counts = (
    identifier_sample_pairs.groupby("identifier", dropna=False)
    .size()
)

sample_to_identifier_one_to_one = bool(
    (sample_to_identifier_counts <= 1).all()
)

identifier_to_sample_one_to_one = bool(
    (identifier_to_sample_counts <= 1).all()
)

# --------------------------------------------------
# 7. Search for study metadata/documentation files
# --------------------------------------------------
candidate_extensions = {
    ".csv", ".tsv", ".txt", ".xlsx", ".xls",
    ".md", ".pdf", ".json", ".yaml", ".yml"
}

compressed_text_extensions = {".csv", ".tsv", ".txt"}

keywords = [
    "metadata", "sample", "supplement",
    "series", "characteristic", "gse141259",
    "design", "experiment"
]

excluded_dirs = {
    ".git", "__pycache__", "processed",
    "outputs", "results", "figures"
}

inventory = []

for path in PHASE_I_ROOT.rglob("*"):
    if not path.is_file():
        continue

    if any(part in excluded_dirs for part in path.parts):
        continue

    suffixes = [s.lower() for s in path.suffixes]
    is_compressed_text = (
        len(suffixes) >= 2
        and suffixes[-1] == ".gz"
        and suffixes[-2] in compressed_text_extensions
    )

    if path.suffix.lower() not in candidate_extensions and not is_compressed_text:
        continue

    if not any(k in path.name.lower() for k in keywords):
        continue

    try:
        size = path.stat().st_size
    except OSError:
        size = None

    inventory.append({
        "file": str(path.relative_to(PHASE_I_ROOT)),
        "extension": "".join(path.suffixes[-2:]).lower()
        if is_compressed_text else path.suffix.lower(),
        "size_bytes": size,
    })

inventory_df = pd.DataFrame(
    inventory,
    columns=["file", "extension", "size_bytes"]
)

if not inventory_df.empty:
    inventory_df = inventory_df.sort_values("file")

inventory_df.to_csv(
    OUTPUT_DIR / "study_metadata_file_inventory.csv",
    index=False
)

# --------------------------------------------------
# 8. Preview candidate text metadata files
# --------------------------------------------------
previews = []

for item in inventory:
    path = PHASE_I_ROOT / item["file"]

    suffixes = [s.lower() for s in path.suffixes]
    is_compressed_text = (
        len(suffixes) >= 2
        and suffixes[-1] == ".gz"
        and suffixes[-2] in {".csv", ".tsv", ".txt"}
    )

    if path.suffix.lower() not in {
        ".csv", ".tsv", ".txt", ".md", ".json"
    } and not is_compressed_text:
        continue

    try:
        if path.name.lower().endswith(
            (".csv.gz", ".tsv.gz", ".txt.gz")
        ):
            df = pd.read_csv(
                path, compression="gzip",
                sep=None, engine="python", nrows=5
            )
            preview = " | ".join(map(str, df.columns.tolist()))
        elif path.suffix.lower() in {".csv", ".tsv"}:
            df = pd.read_csv(
                path, sep=None, engine="python", nrows=5
            )
            preview = " | ".join(map(str, df.columns.tolist()))
        else:
            with path.open(
                "r", encoding="utf-8", errors="replace"
            ) as f:
                preview = " || ".join(
                    line.strip() for _, line in zip(range(8), f)
                )

        previews.append({
            "file": item["file"],
            "preview": preview[:2000]
        })

    except Exception as exc:
        previews.append({
            "file": item["file"],
            "preview": f"READ ERROR: {exc}"
        })

pd.DataFrame(
    previews,
    columns=["file", "preview"]
).to_csv(
    OUTPUT_DIR / "study_metadata_file_previews.csv",
    index=False
)

# --------------------------------------------------
# 9. Generate report
# --------------------------------------------------
report_path = REPORT_DIR / "biological_replicate_audit.txt"

with report_path.open("w", encoding="utf-8") as f:
    f.write("BIOLOGICAL REPLICATE AUDIT\n")
    f.write("=" * 60 + "\n\n")

    f.write(f"Cells: {len(obs)}\n")
    f.write(f"Samples: {obs['sample_id'].nunique()}\n")
    f.write(f"Identifiers: {obs['identifier'].nunique()}\n")
    f.write(f"Time points: {obs['time_point'].nunique()}\n\n")

    f.write("SAMPLE TO IDENTIFIER ONE-TO-ONE:\n")
    f.write(f"{sample_to_identifier_one_to_one}\n")

    f.write("IDENTIFIER TO SAMPLE ONE-TO-ONE:\n")
    f.write(f"{identifier_to_sample_one_to_one}\n\n")

    f.write("SAMPLE-LEVEL MAPPING:\n")
    f.write(mapping.to_string(index=False))
    f.write("\n\nIDENTIFIER-LEVEL MAPPING:\n")
    f.write(identifier_mapping.to_string(index=False))
    f.write("\n\nREPLICATE COUNTS BY TIME POINT:\n")
    f.write(time_summary.to_string(index=False))

    f.write("\n\nMETADATA FILE INVENTORY:\n")
    if inventory_df.empty:
        f.write("No candidate files found using filename filters.\n")
    else:
        f.write(inventory_df.to_string(index=False))

    f.write(
        "\n\nIMPORTANT LIMITATION:\n"
        "Unique sample_id or identifier values do not prove "
        "independent biological replication.\n"
        "The biological meaning of these fields must be verified "
        "from the original study documentation.\n"
        "No samples or cells were removed.\n"
        "No statistical inference was performed.\n"
    )

# --------------------------------------------------
# 10. Summary
# --------------------------------------------------
print("\n=== TIME POINT SUMMARY ===")
print(time_summary.to_string(index=False))

print("\n=== MAPPING CHECKS ===")
print("Sample -> Identifier one-to-one:",
      sample_to_identifier_one_to_one)
print("Identifier -> Sample one-to-one:",
      identifier_to_sample_one_to_one)

print("\n=== OUTPUTS ===")
print(OUTPUT_DIR)
print(report_path)

print("\nAUDIT COMPLETED.")

from pathlib import Path
import pandas as pd
import scanpy as sc
import csv

# --------------------------------------------------
# Paths
# --------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
PHASE_I_ROOT = Path("/mnt/e/Projection/scRNAseq-egfp-krt8-adi")

H5AD_PATH = (
    PROJECT_ROOT
    / "data/processed/GSE141259_primary_raw.h5ad"
)

OUTPUT_DIR = PROJECT_ROOT / "results/tables/replicate_audit"
REPORT_DIR = PROJECT_ROOT / "results/reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 1. Load AnnData metadata only
# --------------------------------------------------
print("=== BIOLOGICAL REPLICATE AUDIT ===")

if not H5AD_PATH.exists():
    raise FileNotFoundError(H5AD_PATH)

adata = sc.read_h5ad(H5AD_PATH, backed="r")

required = ["sample_id", "identifier", "time_point"]

missing = [x for x in required if x not in adata.obs.columns]
if missing:
    raise ValueError(f"Missing required obs columns: {missing}")

obs = adata.obs[required].copy()

for col in required:
    obs[col] = obs[col].astype("string").str.strip()

print(f"Cells: {adata.n_obs}")
print(f"Samples: {obs['sample_id'].nunique()}")
print(f"Identifiers: {obs['identifier'].nunique()}")
print(f"Time points: {obs['time_point'].nunique()}")

adata.file.close()

# --------------------------------------------------
# 2. Sample-level mapping
# --------------------------------------------------
mapping = (
    obs.groupby("sample_id", observed=True, dropna=False)
    .agg(
        n_cells=("sample_id", "size"),
        n_identifiers=("identifier", "nunique"),
        n_time_points=("time_point", "nunique"),
        identifiers=("identifier", lambda x: "; ".join(
            sorted(x.dropna().unique().tolist())
        )),
        time_points=("time_point", lambda x: "; ".join(
            sorted(x.dropna().unique().tolist())
        )),
    )
    .reset_index()
)

mapping.to_csv(
    OUTPUT_DIR / "sample_identifier_mapping.csv",
    index=False
)

# --------------------------------------------------
# 3. Identifier-to-sample mapping
# --------------------------------------------------
identifier_mapping = (
    obs.groupby("identifier", observed=True, dropna=False)
    .agg(
        n_cells=("identifier", "size"),
        n_samples=("sample_id", "nunique"),
        n_time_points=("time_point", "nunique"),
        sample_ids=("sample_id", lambda x: "; ".join(
            sorted(x.dropna().unique().tolist())
        )),
        time_points=("time_point", lambda x: "; ".join(
            sorted(x.dropna().unique().tolist())
        )),
    )
    .reset_index()
)

identifier_mapping.to_csv(
    OUTPUT_DIR / "identifier_sample_mapping.csv",
    index=False
)

# --------------------------------------------------
# 4. Replicate counts per time point
# --------------------------------------------------
time_summary = (
    obs.groupby("time_point", observed=True, dropna=False)
    .agg(
        n_cells=("sample_id", "size"),
        n_samples=("sample_id", "nunique"),
        n_identifiers=("identifier", "nunique"),
    )
    .reset_index()
    .sort_values("time_point")
)

time_summary.to_csv(
    OUTPUT_DIR / "replicate_counts_by_timepoint.csv",
    index=False
)

# --------------------------------------------------
# 5. Sample x time x identifier table
# --------------------------------------------------
sample_time = (
    obs.groupby(
        ["time_point", "sample_id", "identifier"],
        observed=True,
        dropna=False
    )
    .size()
    .reset_index(name="n_cells")
    .sort_values(["time_point", "sample_id"])
)

sample_time.to_csv(
    OUTPUT_DIR / "sample_time_identifier_cells.csv",
    index=False
)

# --------------------------------------------------
# 6. Check one-to-one relationships
# --------------------------------------------------
sample_identifier_pairs = (
    obs[["sample_id", "identifier"]]
    .drop_duplicates()
)

identifier_sample_pairs = (
    obs[["identifier", "sample_id"]]
    .drop_duplicates()
)

sample_to_identifier_counts = (
    sample_identifier_pairs.groupby("sample_id", dropna=False)
    .size()
)

identifier_to_sample_counts = (
    identifier_sample_pairs.groupby("identifier", dropna=False)
    .size()
)

sample_to_identifier_one_to_one = bool(
    (sample_to_identifier_counts <= 1).all()
)

identifier_to_sample_one_to_one = bool(
    (identifier_to_sample_counts <= 1).all()
)

# --------------------------------------------------
# 7. Search for study metadata/documentation files
# --------------------------------------------------
candidate_extensions = {
    ".csv", ".tsv", ".txt", ".xlsx", ".xls",
    ".md", ".pdf", ".json", ".yaml", ".yml"
}

compressed_text_extensions = {".csv", ".tsv", ".txt"}

keywords = [
    "metadata", "sample", "supplement",
    "series", "characteristic", "gse141259",
    "design", "experiment"
]

excluded_dirs = {
    ".git", "__pycache__", "processed",
    "outputs", "results", "figures"
}

inventory = []

for path in PHASE_I_ROOT.rglob("*"):
    if not path.is_file():
        continue

    if any(part in excluded_dirs for part in path.parts):
        continue

    suffixes = [s.lower() for s in path.suffixes]
    is_compressed_text = (
        len(suffixes) >= 2
        and suffixes[-1] == ".gz"
        and suffixes[-2] in compressed_text_extensions
    )

    if path.suffix.lower() not in candidate_extensions and not is_compressed_text:
        continue

    if not any(k in path.name.lower() for k in keywords):
        continue

    try:
        size = path.stat().st_size
    except OSError:
        size = None

    inventory.append({
        "file": str(path.relative_to(PHASE_I_ROOT)),
        "extension": "".join(path.suffixes[-2:]).lower()
        if is_compressed_text else path.suffix.lower(),
        "size_bytes": size,
    })

inventory_df = pd.DataFrame(
    inventory,
    columns=["file", "extension", "size_bytes"]
)

if not inventory_df.empty:
    inventory_df = inventory_df.sort_values("file")

inventory_df.to_csv(
    OUTPUT_DIR / "study_metadata_file_inventory.csv",
    index=False
)

# --------------------------------------------------
# 8. Preview candidate text metadata files
# --------------------------------------------------
previews = []

for item in inventory:
    path = PHASE_I_ROOT / item["file"]

    suffixes = [s.lower() for s in path.suffixes]
    is_compressed_text = (
        len(suffixes) >= 2
        and suffixes[-1] == ".gz"
        and suffixes[-2] in {".csv", ".tsv", ".txt"}
    )

    if path.suffix.lower() not in {
        ".csv", ".tsv", ".txt", ".md", ".json"
    } and not is_compressed_text:
        continue

    try:
        if path.name.lower().endswith(
            (".csv.gz", ".tsv.gz", ".txt.gz")
        ):
            df = pd.read_csv(
                path, compression="gzip",
                sep=None, engine="python", nrows=5
            )
            preview = " | ".join(map(str, df.columns.tolist()))
        elif path.suffix.lower() in {".csv", ".tsv"}:
            df = pd.read_csv(
                path, sep=None, engine="python", nrows=5
            )
            preview = " | ".join(map(str, df.columns.tolist()))
        else:
            with path.open(
                "r", encoding="utf-8", errors="replace"
            ) as f:
                preview = " || ".join(
                    line.strip() for _, line in zip(range(8), f)
                )

        previews.append({
            "file": item["file"],
            "preview": preview[:2000]
        })

    except Exception as exc:
        previews.append({
            "file": item["file"],
            "preview": f"READ ERROR: {exc}"
        })

pd.DataFrame(
    previews,
    columns=["file", "preview"]
).to_csv(
    OUTPUT_DIR / "study_metadata_file_previews.csv",
    index=False
)

# --------------------------------------------------
# 9. Generate report
# --------------------------------------------------
report_path = REPORT_DIR / "biological_replicate_audit.txt"

with report_path.open("w", encoding="utf-8") as f:
    f.write("BIOLOGICAL REPLICATE AUDIT\n")
    f.write("=" * 60 + "\n\n")

    f.write(f"Cells: {len(obs)}\n")
    f.write(f"Samples: {obs['sample_id'].nunique()}\n")
    f.write(f"Identifiers: {obs['identifier'].nunique()}\n")
    f.write(f"Time points: {obs['time_point'].nunique()}\n\n")

    f.write("SAMPLE TO IDENTIFIER ONE-TO-ONE:\n")
    f.write(f"{sample_to_identifier_one_to_one}\n")

    f.write("IDENTIFIER TO SAMPLE ONE-TO-ONE:\n")
    f.write(f"{identifier_to_sample_one_to_one}\n\n")

    f.write("SAMPLE-LEVEL MAPPING:\n")
    f.write(mapping.to_string(index=False))
    f.write("\n\nIDENTIFIER-LEVEL MAPPING:\n")
    f.write(identifier_mapping.to_string(index=False))
    f.write("\n\nREPLICATE COUNTS BY TIME POINT:\n")
    f.write(time_summary.to_string(index=False))

    f.write("\n\nMETADATA FILE INVENTORY:\n")
    if inventory_df.empty:
        f.write("No candidate files found using filename filters.\n")
    else:
        f.write(inventory_df.to_string(index=False))

    f.write(
        "\n\nIMPORTANT LIMITATION:\n"
        "Unique sample_id or identifier values do not prove "
        "independent biological replication.\n"
        "The biological meaning of these fields must be verified "
        "from the original study documentation.\n"
        "No samples or cells were removed.\n"
        "No statistical inference was performed.\n"
    )

# --------------------------------------------------
# 10. Summary
# --------------------------------------------------
print("\n=== TIME POINT SUMMARY ===")
print(time_summary.to_string(index=False))

print("\n=== MAPPING CHECKS ===")
print("Sample -> Identifier one-to-one:",
      sample_to_identifier_one_to_one)
print("Identifier -> Sample one-to-one:",
      identifier_to_sample_one_to_one)

print("\n=== OUTPUTS ===")
print(OUTPUT_DIR)
print(report_path)

print("\nAUDIT COMPLETED.")

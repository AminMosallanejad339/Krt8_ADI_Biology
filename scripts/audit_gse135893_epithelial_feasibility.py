from pathlib import Path
import pandas as pd
import anndata as ad

BASE = Path("/mnt/e/Projection/Krt8-ADI-Biology")
H5AD = BASE / "data/processed/GSE135893_annotated_raw_counts.h5ad"
OUTDIR = BASE / "results/tables/GSE135893_epithelial_feasibility"
REPORT = BASE / "results/reports/GSE135893_epithelial_feasibility.txt"

OUTDIR.mkdir(parents=True, exist_ok=True)
REPORT.parent.mkdir(parents=True, exist_ok=True)

adata = ad.read_h5ad(H5AD, backed="r")
obs = adata.obs.copy()

required = [
    "Sample_Name", "Diagnosis", "Sample_Source",
    "population", "celltype", "orig.ident"
]
missing = [c for c in required if c not in obs.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}")

# Convert grouping columns to strings to avoid unobserved categorical combinations.
for col in required:
    obs[col] = obs[col].astype("string")

keys = ["Sample_Name", "Diagnosis", "Sample_Source"]

# Validate one diagnosis and one source per patient.
consistency = (
    obs.groupby("Sample_Name", observed=True)
    .agg(
        diagnosis_n=("Diagnosis", "nunique"),
        source_n=("Sample_Source", "nunique"),
        orig_ident_n=("orig.ident", "nunique"),
        total_cells=("celltype", "size")
    )
    .reset_index()
)

if (consistency["diagnosis_n"] != 1).any():
    raise ValueError("A Sample_Name maps to multiple diagnoses.")
if (consistency["source_n"] != 1).any():
    raise ValueError("A Sample_Name maps to multiple sources.")

# Patient-level counts using only observed patient/source/diagnosis groups.
patient = (
    obs.groupby(keys, observed=True)
    .agg(
        total_cells=("celltype", "size"),
        epithelial_cells=("population", lambda x: (x == "Epithelial").sum()),
        unique_libraries=("orig.ident", "nunique")
    )
    .reset_index()
)

# Count annotated cell types per observed patient.
ct = (
    obs.groupby(keys + ["celltype"], observed=True)
    .size()
    .unstack("celltype", fill_value=0)
    .reset_index()
)

key_labels = [
    "Transitional AT2", "AT2", "AT1",
    "KRT5-/KRT17+", "Basal",
    "Proliferating Epithelial Cells"
]

for label in key_labels:
    if label not in ct.columns:
        ct[label] = 0

patient = patient.merge(
    ct[keys + key_labels],
    on=keys,
    how="left",
    validate="one_to_one"
)

patient["transitional_AT2_fraction_of_epithelial"] = (
    patient["Transitional AT2"] /
    patient["epithelial_cells"].where(patient["epithelial_cells"] > 0)
)
patient["AT2_fraction_of_epithelial"] = (
    patient["AT2"] /
    patient["epithelial_cells"].where(patient["epithelial_cells"] > 0)
)
patient["AT1_fraction_of_epithelial"] = (
    patient["AT1"] /
    patient["epithelial_cells"].where(patient["epithelial_cells"] > 0)
)

# Sanity checks: no artificial zero-cell patient rows.
assert (patient["total_cells"] > 0).all()
assert patient["Sample_Name"].nunique() == obs["Sample_Name"].nunique()
assert len(patient) == obs["Sample_Name"].nunique()

patient.to_csv(OUTDIR / "patient_epithelial_counts.csv", index=False)
ct.to_csv(OUTDIR / "patient_celltype_counts.csv", index=False)
consistency.to_csv(OUTDIR / "sample_metadata_consistency.csv", index=False)

primary = patient[patient["Diagnosis"].isin(["IPF", "Control"])].copy()

group_summary = (
    primary.groupby(["Diagnosis", "Sample_Source"], observed=True)
    .agg(
        patients=("Sample_Name", "nunique"),
        total_cells=("total_cells", "sum"),
        epithelial_cells=("epithelial_cells", "sum"),
        patients_with_epithelial=("epithelial_cells", lambda x: (x > 0).sum()),
        patients_with_transitional_AT2=("Transitional AT2", lambda x: (x > 0).sum()),
        transitional_AT2_cells=("Transitional AT2", "sum"),
        AT2_cells=("AT2", "sum"),
        AT1_cells=("AT1", "sum")
    )
    .reset_index()
)

group_summary.to_csv(
    OUTDIR / "IPF_control_epithelial_summary.csv", index=False
)
primary.to_csv(OUTDIR / "IPF_control_patient_counts.csv", index=False)

lines = [
    "GSE135893 epithelial feasibility audit (corrected grouping)",
    "===========================================================",
    f"Total annotated cells: {len(obs):,}",
    f"Unique patients: {obs['Sample_Name'].nunique()}",
    f"Unique libraries: {obs['orig.ident'].nunique()}",
    f"Patient rows in output: {len(patient)}",
    f"All patient rows have positive cell counts: {(patient['total_cells'] > 0).all()}",
    f"Total epithelial cells: {(obs['population'] == 'Epithelial').sum():,}",
    "",
    "[Diagnosis x source summary]",
    group_summary.to_string(index=False),
    "",
    "[Observed IPF/control patients]",
    primary[
        [
            "Sample_Name", "Diagnosis", "Sample_Source",
            "total_cells", "epithelial_cells", "unique_libraries",
            "Transitional AT2", "AT2", "AT1",
            "KRT5-/KRT17+", "Basal",
            "Proliferating Epithelial Cells",
            "transitional_AT2_fraction_of_epithelial"
        ]
    ].sort_values(["Diagnosis", "Sample_Source", "Sample_Name"]).to_string(index=False),
    "",
    "[Sample metadata consistency]",
    f"Samples with multiple diagnoses: {(consistency['diagnosis_n'] > 1).sum()}",
    f"Samples with multiple sources: {(consistency['source_n'] > 1).sum()}",
    f"Samples with multiple libraries: {(consistency['orig_ident_n'] > 1).sum()}",
    "",
    "No cells were filtered.",
    "No normalization or gene-level scoring was performed."
]

REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
print(f"\nReport: {REPORT}")

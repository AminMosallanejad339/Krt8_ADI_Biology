from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "results/D21K_human_epithelial_scoring/cell_level_program_scores.csv"
OUT = ROOT / "results/D21K_human_epithelial_scoring/sensitivity"
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT)

programs = [
    "AT1_core_score",
    "IFN_core_score",
    "Remodeling_core_score",
]

required = {"Sample_Name", "Diagnosis", *programs}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing columns: {sorted(missing)}")

sample = (
    df.groupby(["Sample_Name", "Diagnosis"], observed=True)
    .agg(
        n_epithelial_cells=("Sample_Name", "size"),
        **{
            f"{p}_median": (p, "median")
            for p in programs
        }
    )
    .reset_index()
)

scenarios = {
    "Baseline": [],
    "Exclude_VUILD59": ["VUILD59"],
    "Exclude_VUHD69": ["VUHD69"],
    "Exclude_both": ["VUILD59", "VUHD69"],
}

rows = []
sample_outputs = []

for scenario, excluded in scenarios.items():
    current = sample[
        ~sample["Sample_Name"].isin(excluded)
    ].copy()
    current["scenario"] = scenario
    sample_outputs.append(current)

    for program in programs:
        col = f"{program}_median"

        for diagnosis in ["Control", "IPF"]:
            values = current.loc[
                current["Diagnosis"] == diagnosis, col
            ].dropna()

            rows.append({
                "scenario": scenario,
                "program": program,
                "Diagnosis": diagnosis,
                "n_samples": len(values),
                "median_of_sample_medians": values.median(),
                "mean_of_sample_medians": values.mean(),
                "min_sample_median": values.min(),
                "max_sample_median": values.max(),
            })

summary = pd.DataFrame(rows)
sample_detail = pd.concat(sample_outputs, ignore_index=True)

summary.to_csv(OUT / "group_sensitivity_summary.csv", index=False)
sample_detail.to_csv(OUT / "sample_level_sensitivity.csv", index=False)

print("\n[Group sensitivity summary]")
print(summary.to_string(index=False))

print("\n[Sample counts]")
print(
    sample_detail.groupby(
        ["scenario", "Diagnosis"], observed=True
    ).size().to_string()
)

print(f"\nOutputs written to: {OUT}")

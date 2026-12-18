from __future__ import annotations
import argparse
from pathlib import Path
import sys
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.io_utils import read_metadata
from src.feasibility import summarize_cells_per_sample, summarize_group_replicates

def main():
    parser = argparse.ArgumentParser(description="GSE141259 metadata feasibility audit")
    parser.add_argument("--metadata", required=True, help="Path to cell-level CSV/TSV metadata")
    parser.add_argument("--config", default="config/analysis_config.yaml")
    parser.add_argument("--outdir", default="results/reports")
    args = parser.parse_args()

    with open(args.config, encoding="utf-8") as handle:
        cfg = yaml.safe_load(handle)
    meta = read_metadata(args.metadata)
    mcfg = cfg.get("metadata", {})
    sample_col = mcfg.get("sample_id_column", "sample_id")
    time_col = mcfg.get("timepoint_column", "timepoint")
    condition_col = mcfg.get("condition_column", "condition")

    print(f"Rows: {len(meta):,}")
    print("Columns:", ", ".join(map(str, meta.columns)))
    sample_table = summarize_cells_per_sample(meta, sample_col, time_col, condition_col)

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    sample_table.to_csv(outdir / "cells_per_sample.csv", index=False)

    if "condition" in sample_table.columns:
        reps = summarize_group_replicates(sample_table, "condition")
        reps.to_csv(outdir / "biological_replicates_by_condition.csv", index=False)
    elif "timepoint" in sample_table.columns:
        reps = summarize_group_replicates(sample_table, "timepoint")
        reps.to_csv(outdir / "biological_replicates_by_timepoint.csv", index=False)

    print("\nSample-level summary:")
    print(sample_table.to_string(index=False))
    print(f"\nSaved report(s) to: {outdir.resolve()}")
    print("\nCAUTION: Confirm that each metadata row is one cell and that sample IDs identify biological replicates.")

if __name__ == "__main__":
    main()

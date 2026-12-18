from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKER = "D21-K-FINAL-HUMAN-SENSITIVITY"

section = """
## D21-K — Human epithelial program scoring and preprocessing sensitivity

### Analysis design
The primary human comparison used Vanderbilt epithelial cells from IPF
and Control samples (7 Sample_Name units per group). Sample_Name was
treated as a provisional sample-level unit; patient-level independence
has not been independently established.

Raw counts were independently normalized in each sensitivity scenario
using normalize_total(target_sum=10000), followed by log1p and
Scanpy score_genes. Scoring parameters were ctrl_size=50, n_bins=25,
and random_state=42026.

Three core programs were scored:
- AT1-associated: AGER, PDPN, HOPX, AQP5, CAV1
- IFN-associated: ISG15, IFIT1, IFIT3, MX2, STAT1, IRF7
- Remodeling-associated: CTGF, ITGB6, AREG, HBEGF, EDN1, LGALS3

### Preprocessing sensitivity
Four scenarios were evaluated:
Baseline; exclusion of VUILD59; exclusion of VUHD69; and exclusion
of both samples. Exclusions were applied before normalization and
scoring, rather than only during sample-level aggregation.

The baseline results reproduced the original D21-K group summaries.

IPF-minus-Control differences in median sample-level scores:

| Program | Baseline | Exclude VUILD59 | Exclude VUHD69 | Exclude both |
|---|---:|---:|---:|---:|
| AT1 core | -0.0929 | -0.1565 | -0.1474 | -0.2439 |
| IFN core | 0.0003 | 0.0044 | 0.0012 | 0.0079 |
| Remodeling core | 0.0442 | 0.0363 | 0.0330 | 0.0359 |

### Interpretation and limitations
- AT1 core scores were descriptively lower in IPF in all scenarios,
  but the magnitude of the group difference was sensitive to sample
  composition.
- IFN core scores showed very small descriptive differences between
  IPF and Control across scenarios.
- Remodeling core scores were descriptively higher in IPF, with a
  relatively stable positive group difference across the tested
  exclusions.
- Each scenario independently recalculated normalization and
  score_genes control-gene selection. Absolute scores across scenarios
  are therefore not directly comparable; interpretation focuses on
  within-scenario IPF-versus-Control differences.
- No cell-level inferential testing was performed. No inferential
  conclusion about patient populations is justified by these
  descriptive summaries.
- Transcriptional scores do not directly establish pathway activity,
  cell fate, successful regeneration, or maladaptive pathology.
- The human analysis is exploratory cross-species program-level
  comparison, not independent validation of mouse ADI identity or fate.

### Recorded decision
Retain AT1 core, IFN core, and Remodeling core as separate exploratory
human program summaries. Report their distinct robustness profiles.
Do not combine them into a single score or interpret them as direct
measures of cell fate.

Outputs:
- results/D21K_human_epithelial_scoring/preprocessing_sensitivity/
  cell_level_scores_by_scenario.csv
- results/D21K_human_epithelial_scoring/preprocessing_sensitivity/
  sample_level_scores_by_scenario.csv
- results/D21K_human_epithelial_scoring/preprocessing_sensitivity/
  group_summary_by_scenario.csv
- results/D21K_human_epithelial_scoring/preprocessing_sensitivity/
  preprocessing_sensitivity_report.txt
"""

targets = [
    ROOT / "docs/decision_log.md",
    ROOT / "docs/methods.md",
    ROOT / "docs/analysis_plan.md",
]

for path in targets:
    if not path.is_file():
        raise FileNotFoundError(f"Required document not found: {path}")

for path in targets:
    old = path.read_text(encoding="utf-8")
    if MARKER in old:
        print(f"Already recorded; unchanged: {path.relative_to(ROOT)}")
        continue

    addition = f"\n\n<!-- {MARKER} -->\n" + section
    path.write_text(old.rstrip() + addition + "\n", encoding="utf-8")
    print(f"Updated: {path.relative_to(ROOT)}")

print("D21-K sensitivity documentation update complete.")

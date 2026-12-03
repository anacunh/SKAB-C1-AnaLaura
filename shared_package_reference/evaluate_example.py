"""Example: evaluate previously generated predictions.

Run from the package root:

python evaluate_example.py predictions.csv B validation

For final test evaluation, use test only after freezing
model parameters and threshold.
"""

from pathlib import Path
import sys
import json

import pandas as pd

ROOT = Path(__file__).resolve().parent

sys.path.insert(
    0, str(ROOT / "03_Evaluation")
)

from SKAB_V1_evaluation import evaluate_predictions

if len(sys.argv) != 4:
    raise SystemExit(
        "Usage: python evaluate_example.py "
        "predictions.csv A|B validation|test"
    )

predictions = pd.read_csv(sys.argv[1])

scenario = sys.argv[2]
split = sys.argv[3]

manifest = pd.read_csv(
    ROOT / "02_Protocol" / "SKAB_V1_split_manifest.csv"
)

pooled, per_experiment, evaluated = evaluate_predictions(
    predictions=predictions,
    data_dir=ROOT / "01_Data" / "data",
    manifest=manifest,
    scenario=scenario,
    split=split,
    require_full_coverage=True
)

print(pd.Series(pooled).to_string())
print(per_experiment.to_string(index=False))

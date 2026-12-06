# SKAB_02 — Supervised Machine Learning

## Author

Ana Laura Ribeiro da Cunha

## Dataset and experimental protocol

- Dataset: Skoltech Anomaly Benchmark (SKAB).
- Protocol: SKAB_V1.
- Main experimental scenario: B.
- Training experiments: 20.
- Validation experiments: 7.
- Reserved test experiments: 7.
- Training observations: 21,805.
- Validation observations: 7,661.
- Reserved test observations: 7,935.
- Random seed: 42.

## Methodology

The supervised anomaly detection experiments include:

- Temporal gap segmentation.
- Causal feature engineering.
- Instantaneous and temporal sensor representations.
- Training-only preprocessing.
- Baseline classifiers.
- Logistic Regression.
- K-Nearest Neighbors.
- Random Forest.
- XGBoost.
- Grouped cross-validation.
- Hyperparameter and decision threshold investigation.
- Preliminary multicriteria model selection.

## Validation results

| Metric | Result |
|---|---:|
| Consolidated configurations | 343 |
| Eligible configurations | 341 |
| Excluded configurations | 2 |
| Best baseline F1 | 0.772664 |
| Best classical ML F1 | 0.901636 |
| Best optimized F1 | 0.897609 |
| FAR (%) | 0.902346 |
| MAR (%) | 16.529544 |

## Preliminary classical candidate

`ML_GAP02_FE09_PP01_RF_unweighted`

The Random Forest configuration obtained the highest
pooled validation F1 and was retained as the primary
classical candidate.

The optimization experiments did not improve the
maximum validation F1. Their results were retained
for scientific transparency and alternative
operating-point analysis.

## Integrity and reproducibility

- 1,437 registered product references audited.
- 1,437 hashes verified.
- 22/22 final checks approved.
- No missing registered products.
- No divergent hashes.

The published notebook contains scientific source code
without execution outputs. Historical recovery cells
may remain where necessary.

The notebook has not been independently re-executed
from a clean environment during publication.

Personal records and publication administration
cells are excluded from the public notebook.

Serialized models, intermediate feature matrices,
individual prediction files and personal progress
registers remain in the original project storage.

Historical manifests describe the original
computational archive and may reference files
not included in this public export.

## Limitations

The reported results correspond to validation
under Scenario B and are not directly comparable
to the original SKAB benchmark leaderboard.

Previous global exploratory analysis included
information from the reserved experiments.
Therefore, the test partition is not entirely blind.

The final model and test evaluation remain pending.

## Next computational stage

SKAB_03 — Supervised Deep Learning.

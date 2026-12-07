# SKAB_04 — Complementary development

Session 20/21 — Completed.

## Scope

Complementary development of supervised multivariate
time-series anomaly detection models using the
Skoltech Anomaly Benchmark (SKAB), Scenario B.

## Experimental design

- Protocol: SKAB_V1.
- Training: 20 experiments, 21,805 observations.
- Validation: 7 experiments, 7,661 observations.
- Reserved testing: 7 experiments, 7,935 observations.
- No final test evaluation was conducted in this session.

## Experimental procedures

1. Recovery and scientific audit.
2. Complementary feature extraction with tsfresh.
3. Dimensionality reduction with PCA and UMAP.
4. Random versus experiment-grouped partitioning.
5. Complementary LSTM optimization.
6. Probabilistic calibration.
7. Supervised ensembles.
8. Robustness and uncertainty quantification.
9. SHAP interpretability.
10. Scientific consolidation and closure.

## Main validation results

| Metric | Configuration | Result |
|---|---|---:|
| Anomaly F1 | Random Forest | 0.901636 |
| Macro F1 | Random Forest | 0.927339 |
| Mean experiment F1 | Isotonic LSTM | 0.858528 |
| Minimum experiment F1 | CNN1D DL034 | 0.446344 |
| FAR (%) | Random Forest | 0.902346 |
| MAR (%) | Optimized LSTM | 13.500374 |
| Brier score | Random Forest | 0.058249 |
| Log loss | ENS02 | 0.218287 |
| ECE | Isotonic Random Forest | 0.022696 |

## Scientific consolidation

- Completed tasks: 10/10.
- Approved checks: 208/208.
- Previous products audited: 235.
- Total registered session products: 253.
- Historical candidate inventory: 34.
- Complementary configurations: 37.
- Complementary priority configurations: 10.
- Pareto-nondominated configurations: 18.
- Grouped bootstrap repetitions: 5,000.
- SHAP features: 552.
- SHAP values: 243,984.

Volume Flow RateRMS accounted for approximately
44.10% of the aggregated absolute SHAP importance.

## Reproducibility

The notebook is distributed without execution outputs.

Scientific tables, figures, experimental configurations,
audit records and closure documents are included.

Large checkpoints, prepared feature matrices,
individual predictions and sample-level products
remain in the original research environment.

Original scientific records may reference local
products that are not included in this publication.

The public repository is therefore a scientific
documentation package, not a fully self-contained
execution environment.

The publication manifest identifies the distributed
files and their SHA-256 checksums.

No credentials or personal research diary are published.

## Methodological limitations

The development validation partition was repeatedly
used during model comparison and selection.

Global labels were inspected during the initial
exploratory analysis. Consequently, the reserved
test partition is not a pristine blind holdout.

Bootstrap intervals are exploratory and conditional
on fixed development predictions.

SHAP attributions describe model behavior and do not
establish physical causality.

All reported results refer to development validation.
They must not be interpreted as final test estimates.

## Next stage

SKAB_05 — Final evaluation and scientific consolidation.

The evaluation roster and decision rules must be frozen
before opening the reserved test partition.

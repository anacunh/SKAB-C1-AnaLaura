# SKAB_03 — Supervised deep learning

Session 19/21 — Completed.

## Scope

Supervised multivariate time-series anomaly detection using
the Skoltech Anomaly Benchmark (SKAB), Scenario B.

The session evaluates CNN 1D, LSTM and an adapted
InceptionTime architecture, using causal temporal windows
and experiment-independent validation.

## Experimental design

- Training: 20 experiments, 21,805 observations.
- Validation: 7 experiments, 7,661 observations.
- Final testing was not conducted in this session.
- Initial neural configurations: 102.
- Optimized neural configurations: 12.
- Consolidated classical and neural configurations: 457.
- Eligible configurations: 455.

## Main validation results

| Model | Anomaly F1 | Macro F1 |
|---|---:|---:|
| Random Forest | 0.901636 | 0.927339 |
| XGBoost | 0.894127 | 0.922018 |
| LSTM | 0.859412 | 0.895290 |
| CNN 1D | 0.836692 | 0.881502 |
| InceptionTime | 0.812267 | 0.859480 |

The best classical model currently outperforms
the best neural model in pooled validation F1.

Different neural configurations achieve higher maximum
mean and minimum experiment-level F1.

These are development validation results, not final
test estimates or protocol-compatible benchmark claims.

## Reproducibility

The notebook is provided without execution outputs.

Scientific tables, figures, architecture definitions,
experimental settings, audit records and closure documents
are included.

Large checkpoints, prepared tensors and individual
prediction files are retained in the original research
environment and are not included in this publication.

Original scientific manifests may reference these
non-distributed local products.

The publication manifest records only distributed files.

The notebook uses the original research directory structure.
Paths and missing local products must be reconstructed
before reproducing the complete workflow elsewhere.

No personal research diary or credentials are published.

## Next stage

SKAB_04 — Complementary improvement, robustness,
calibration, ensembles and interpretability.

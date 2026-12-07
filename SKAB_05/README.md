# SKAB_05 — Final Supervised Evaluation and Scientific Closure

## Overview

This session concludes the individual C1 computational
workflow for supervised anomaly detection.

- Author: Ana Laura Ribeiro da Cunha
- Session: 21 of 21
- Dataset: SKAB
- Protocol: SKAB_V1
- Final evaluation: Scenario B
- Scientific completion: December 7, 2026

## Experimental partition

| Partition | Experiments | Observations |
|---|---:|---:|
| Training | 20 | 21805 |
| Validation | 7 | 7661 |
| Reserved test | 7 | 7935 |

The reserved test contains 2764 anomalous observations,
5171 normal observations and 27 changepoints.

Seventeen frozen configurations were evaluated,
producing 134895 prediction records.

## Main results

| Configuration | Test F1 |
|---|---:|
| Optimized CNN1D | 0.801594 |
| ENS04 | 0.776230 |
| ENS09 | 0.714390 |
| Isotonic LSTM | 0.699552 |
| Random Forest | 0.630775 |

Random Forest remains the prespecified primary candidate.
Optimized CNN1D obtained the highest observed test F1,
without retrospective model reselection.

Weighted LSTM achieved the best observed probabilistic
quality, with Brier score 0.115849 and ECE 0.037177.

## Scientific auditing

- 10 completed tasks in SKAB_05
- 385 approved scientific checks
- 262 distinct scientific products in the local archive
- 5000 experiment-level bootstrap draws
- 85000 candidate-bootstrap evaluations
- 119 confidence intervals
- 112 paired metric comparisons
- 340 contextual benchmark comparisons

## Reproducibility

The public notebook contains the scientific workflow
without original cell outputs. The approved corrected
T10 source is included.

Some intermediate matrices, individual predictions,
binary checkpoints and bootstrap distributions remain
in the original local research archive.

The public package is therefore a documented scientific
release, not a completely standalone executable
reproduction environment.

Published scientific records retain original SHA-256
hashes. Some records reference files that are retained
locally rather than included in this repository.

## Methodological limitations

- Only seven reserved experiments were evaluated.
- The reserved partition was inspected during initial EDA.
- Bootstrap intervals are conditional on fixed predictions.
- Paired comparisons are exploratory and unadjusted for
  multiple comparisons.
- Temporal alarms were derived from binary anomaly-state
  predictions.
- External benchmark protocol equivalence was not established.
- No external statistical superiority is claimed.
- Joint supervised-unsupervised comparison remains separate.

## External benchmark

The published SKAB leaderboard was used for contextual
comparison only.

https://github.com/waico/SKAB

Dataset DOI:
https://doi.org/10.34740/KAGGLE/DSV/1693952

## Repository organization

- `01_Auditoria/`: scientific audits.
- `05_Resultados/`: consolidated scientific results.
- `06_Figuras/`: scientific figures in PNG and SVG.
- `07_Documentacao/`: records, reports and configurations.
- `Notebooks/`: public scientific notebook.
- `PUBLICATION_MANIFEST.json`: public artifact inventory.


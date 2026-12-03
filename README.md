# SKAB — Supervised Anomaly Detection

## Research context

This project investigates supervised machine learning
and deep learning methods for multivariate time-series
anomaly detection using the Skoltech Anomaly Benchmark.

The experimental protocol is shared with the
unsupervised learning component of Block C.

Previous experiments using the Petrobras 3W dataset
are preserved as a separate research stage.

## Dataset

Official repository:
https://github.com/waico/SKAB

Pinned commit:
b2c0d46c2971dcbfe71e26087b6d231998bb91c2

The dataset contains 35 CSV files, 34 labeled
experiments and eight sensor variables.

## Experimental protocol

### Scenario A — Official chronological split

The first 400 observations of each labeled experiment
are assigned to training, with the remaining
observations assigned to testing.

### Scenario B — Grouped experimental split

- Training: 20 experiments.
- Validation: 7 experiments.
- Testing: 7 experiments.

Experiments are mutually exclusive across splits.

Scenario B supports comparison between supervised
and unsupervised approaches under shared evaluation
partitions and different label-access conditions.

## Evaluation

Primary metrics:

- Anomaly-class F1.
- False Alarm Rate (FAR).
- Missing Alarm Rate (MAR).

Complementary and temporal metrics are documented
in the shared evaluation specification.

The proposed official leaderboard provides an
F1 reference of 0.78.

Scenario B is not directly equivalent to that leaderboard.

## Reproducibility

Partitions and evaluation products are frozen
and verified through SHA-256 checksums.

The original dataset should be retrieved from
the pinned official repository.

Global labels were inspected during exploratory
analysis and stratification. Consequently, the
test partition is not a pristine blind holdout.

## Current status

Dataset characterization and protocol development
are computationally complete.

No model performance results are reported yet.

## Next stage

Supervised preprocessing and machine learning.

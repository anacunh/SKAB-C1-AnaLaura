# SKAB_V1 — Experimental Protocol

## Scenario A — Official Benchmark

The official chronological split is preserved:
400 training observations per labeled experiment,
followed by the remaining test observations.

The experiment other/2.csv contains 296 anomalous
training observations. This exception is preserved.

Supervised adaptations must be reported separately
from strict official benchmark reproductions.

## Scenario B — Grouped Experimental Benchmark

20 training, 7 validation and 7 test experiments.

Experiments are mutually exclusive across splits.

The partition was selected using class prevalence,
family representation and observation counts,
without model performance information.

C1 and C2 share validation and test experiments,
but their permitted access to labels differs.

## Evaluation integrity

Scenario B models must be selected and frozen before
analyzing Scenario A test performance.

Results from one scenario must not guide optimization
in the other scenario.

Global labels were inspected during exploratory analysis
and stratified partitioning. Therefore, the test set
is not a pristine blind holdout.

No test-based model selection, threshold calibration,
feature selection or preprocessing fitting is permitted.

Unsupervised methods must not use labels for model
fitting or strict unsupervised hyperparameter selection.

Label-based calibration or normal-only selection using
ground-truth labels must be reported as a separate
label-assisted experimental setting.

## Temporal processing

Windows must remain inside individual experiments
and assigned partitions.

Gap handling, prediction alignment and evaluation
coverage must be explicitly documented.

Online detection claims require causal processing.
Methods using future observations must be identified
as offline detection methods.

## Reserved data

The anomaly-free file is excluded from both main
scenarios and reserved for separately documented
complementary experiments.

## Status

Experimental partitions frozen.

Official metric implementation and standardized
evaluation remain pending Task 08.

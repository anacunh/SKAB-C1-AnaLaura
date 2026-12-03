# SKAB_V1 — Evaluation specification

The primary task is binary anomaly detection.

F1 = 2TP / (2TP + FP + FN)
FAR = 100 FP / (FP + TN)
MAR = 100 FN / (FN + TP)

The primary aggregation pools confusion counts across
experiments before calculating metrics.

Full-precision values are retained. Official leaderboard
presentation uses two decimal places.

Undefined ratios are reported as NaN.

Predictions must contain experiment, row_id and y_pred.
row_id is the zero-based position in the original CSV.

Optional y_score must be finite, with higher values
indicating greater anomaly likelihood or severity.

The evaluator retrieves ground-truth labels from the
original dataset and validates prediction membership.

Full coverage is required by default. Partial coverage
must be explicitly declared and reported separately.

Missing predictions must never be removed based on labels.
A predefined warm-up policy or common evaluation mask
must be documented before final evaluation.

Average precision is reported as AP, not trapezoidal PR-AUC.

No point adjustment, test-based threshold calibration
or test-based model selection is permitted.

Temporal metrics use the official SKAB implementation
with a 60-second right-sided detection window.

Changepoint predictions must be aligned to timestamps.
Any conversion from anomaly predictions to changepoint
predictions must be predefined and documented.

The official source is preserved under its original license.

Scenario B is not directly equivalent to the official
leaderboard. C1 and C2 share evaluation partitions but
have different permitted access to training labels.

The official benchmark reference is F1 = 0.78.
This is a performance target, not a guaranteed result.

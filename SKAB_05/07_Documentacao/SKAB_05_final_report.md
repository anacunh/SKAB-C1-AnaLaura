# SKAB_05 — Final scientific report

## Supervised anomaly detection — C1

### Protocol and scope

Protocol: SKAB_V1.

Final evaluation: Scenario B.

The supervised computational workflow comprises
21 planned sessions, including five SKAB sessions.

The present task closes SKAB_05 and the planned
individual computational workflow.

### Experimental partition

- Training: 20 experiments and 21,805 observations.
- Development validation: 7 experiments and 7,661 observations.
- Reserved test: 7 experiments and 7,935 observations.
- Test anomalies: 2,764.
- Test normal observations: 5,171.
- Test changepoints: 27.
- Observed anomaly episodes: 7.

The final evaluation included 17 frozen configurations
and 134,895 prediction records.

### Prespecified primary candidate

The Random Forest remained the prespecified primary
candidate throughout final evaluation.

Validation F1: 0.901636.

Test F1: 0.630775.

Experiment-level bootstrap 95% CI:
[0.429742,
0.794322].

No retrospective candidate replacement was performed.

### Highest observed test performance

The optimized CNN1D achieved the highest observed
test F1 among the frozen configurations.

Validation F1: 0.836692.

Test F1: 0.801594.

FAR: 4.718623%.

MAR: 27.206946%.

Experiment-level bootstrap 95% CI:
[0.724989,
0.870691].

The exploratory paired F1 difference relative to
Random Forest was
0.170819,
with a 95% interval of
[0.044940,
0.317203].

These comparisons are conditional on the fitted
models and are unadjusted for multiplicity.

### Ensemble performance

ENS04 achieved F1=0.776230.

The ensemble improved upon both constituent
classifiers in the reserved test.

Its exploratory paired interval relative to RF
included zero, indicating substantial uncertainty
in the estimated performance improvement.

### Probabilistic and temporal performance

Weighted LSTM achieved the best observed Brier
score among the evaluated configurations.

Brier: 0.115849.

LogLoss: 0.370694.

ECE: 0.037177.

The optimized CNN1D obtained the highest observed
internal NAB Standard score:
24.69.

### External benchmark

The published SKAB leaderboard was used exclusively
for contextual comparison.

The highest reported external F1 was
0.78.

The highest reported external NAB Standard score
was 32.42.

Identical experimental partitions, training
supervision and alarm-generation rules were not
established.

No external competitive or statistical superiority
is inferred.

### Reproducibility and auditing

All nine previous SKAB_05 tasks were recovered.

Previous verification count:
338.

Closure verification count:
47.

Accumulated SKAB_05 verification count:
385.

Distinct previous registered products:
222.

All registered SKAB_05 source products were verified
using SHA-256 hashes.

Historical evidence from five SKAB sessions was recovered.
SKAB_01 was verified through its pinned historical publication.
SKAB_02–05 were recovered through local scientific records.
Historical external delivery of SKAB_01 products was not independently verified. This does not constitute
a new full product-level re-audit of every earlier
session.

No new model training, inference, calibration
or threshold optimization was performed.

### Main scientific findings

**F01 — Generalization**

The prespecified Random Forest obtained validation F1=0.901636 and test F1=0.630775. Its reduction demonstrates limited transfer across independent experiments.

**F02 — Neural performance**

The optimized CNN1D achieved the highest observed test F1=0.801594, while the prespecified primary candidate remained Random Forest.

**F03 — Paired uncertainty**

The CNN1D minus RF F1 difference was 0.170819, with exploratory paired cluster-bootstrap 95% CI [0.044940, 0.317203]. No multiplicity adjustment was applied.

**F04 — Experimental robustness**

The optimized CNN1D maintained a pooled F1 range after individual experiment exclusion of 0.044885.

**F05 — Ensemble complementarity**

ENS04 achieved F1=0.776230, exceeding both constituent classifiers on the same test partition. Its paired comparison with RF remained uncertain, with a 95% interval including zero.

**F06 — Probability calibration**

Isotonic calibration did not improve test Brier score, LogLoss or ECE for either RF or LSTM. Changes in binary classification performance depended on the resulting operating point.

**F07 — Probabilistic quality**

Weighted LSTM achieved Brier=0.115849, LogLoss=0.370694 and ECE=0.037177.

**F08 — Temporal performance**

The optimized CNN1D obtained NAB Standard=24.69 using rising edges of anomaly predictions and a 60-second right-sided window.

**F09 — Event detection**

ENS04 detected all seven observed anomaly episodes within 60 seconds. This episode-level result is distinct from changepoint detection performance.

**F10 — Predictive uncertainty**

Predictive entropy was generally higher for incorrect predictions among trained configurations, but error discrimination varied substantially across models.

**F11 — External benchmark**

The highest observed internal test F1 was numerically above the highest reported external leaderboard F1 by 2.16 pp. No competitive superiority is inferred because protocol equivalence was not established.

**F12 — Protocol preservation**

All 17 frozen configurations and their 134895 predictions were preserved without test-based reselection or threshold optimization.

### Methodological limitations

- **L01 — Experimental sample:** Only seven reserved experiments were available for final evaluation.
- **L02 — Exploratory data analysis:** The reserved experiment files were inspected during initial descriptive EDA. The evaluation is therefore not strictly blind.
- **L03 — Validation reuse:** The development-validation partition was reused for multiple model comparisons and improvements.
- **L04 — Model selection:** The highest observed test score must not be interpreted as retrospective authorization to replace the prespecified primary candidate.
- **L05 — Bootstrap uncertainty:** Cluster-bootstrap intervals are conditional on the fitted models and their fixed predictions.
- **L06 — Multiple comparisons:** Paired bootstrap comparisons are exploratory and were not adjusted for multiplicity.
- **L07 — Training variability:** Uncertainty from repeated neural initialization and model retraining is not fully characterized.
- **L08 — Calibration:** Probability calibration may fail to transfer across independent experiments.
- **L09 — Temporal detection:** Changepoint alarms were derived from rising edges of binary anomaly-state predictions.
- **L10 — Episode detection:** Episode detection delay is conditional on detected episodes and must be interpreted alongside the number of missed episodes.
- **L11 — Predictive uncertainty:** Binary predictive entropy does not isolate epistemic uncertainty.
- **L12 — Selective prediction:** Risk-coverage analysis is retrospective and does not define a deployed rejection rule.
- **L13 — Interpretability:** SHAP explanations are model-specific, depend on the background distribution and do not establish physical causality.
- **L14 — Robustness scope:** Experimental robustness does not constitute a complete sensor-noise, missing-sensor or distribution-shift stress test.
- **L15 — External benchmark:** External algorithms were not reproduced under the same experimental partition and supervision.
- **L16 — External source version:** Published benchmark values were archived, but the upstream Git commit was not pinned.
- **L17 — Application domain:** SKAB experimental results do not independently establish performance in field-scale petroleum production systems.
- **L18 — Joint C1-C2 analysis:** A direct supervised-unsupervised comparison requires the verified C2 results under the common experimental protocol.
- **L19 — Scenario scope:** The final C1 results consolidated here refer to Scenario B; they do not constitute an independent final evaluation of Scenario A.


### Final conclusion

The results demonstrate heterogeneous generalization
across classical, neural, calibrated and ensemble
supervised anomaly detection approaches.

The prespecified Random Forest obtained strong
development-validation performance but experienced
a substantial reduction on independent experiments.

The optimized CNN1D exhibited the highest observed
test F1 and promising experimental robustness.

The ENS04 ensemble demonstrated complementary
behavior between classical and neural classifiers.

Different configurations offered different trade-offs
among false alarms, missed anomalies, probabilistic
quality and temporal detection.

The planned individual computational workflow is
closed without retrospective test-based model selection.

Final GitHub publication, manuscript preparation and
the harmonized joint comparison with C2 remain
separate deliverables.

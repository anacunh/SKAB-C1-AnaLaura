# SKAB_05 — Task 09
## Contextual comparison with the published SKAB benchmark

### Experimental setting

The supervised study evaluated 17 frozen configurations
on seven reserved experiments containing 7,935 observations,
including 2,764 anomalous observations and 27 changepoints.

The prespecified primary candidate remains C01
(Random Forest). No model selection, threshold adjustment,
calibrator refitting, or ensemble redesign was performed
using test results.

### External reference

Source: https://github.com/waico/SKAB

Section: Proposed Leaderboard

Access date: 2026-12-07

Dataset DOI: https://doi.org/10.34740/KAGGLE/DSV/1693952

The published pointwise and temporal tables were
transcribed and archived. The legacy v0.9 leaderboard
was not used. The upstream commit was not pinned.

### Pointwise comparison

Random Forest achieved F1 = 0.630775.

The optimized CNN1D achieved the highest observed
internal test F1, equal to 0.801594.

ENS04 achieved F1 = 0.776230.

The highest reported F1 among actual algorithms in
the external leaderboard is 0.78,
reported for Conv-AE and MSET.

The optimized CNN1D therefore presents an approximate
numerical difference of +2.16
percentage points relative to the highest published
external F1.

This difference is contextual and does not establish
competitive or statistical superiority because
experimental equivalence has not been demonstrated.

### Temporal comparison

Both the internal evaluation and the published temporal
leaderboard employ a 60-second window to the right of
the true changepoint.

The optimized CNN1D achieved NAB Standard =
24.69.

Random Forest achieved NAB Standard =
9.90.

The external MSCRED algorithm presents a reported
NAB Standard score of 32.42.

Internal changepoint predictions were derived from
rising edges of frozen binary anomaly predictions.
This alarm-generation procedure may differ from
the published external methods.

Absolute counts of missed changepoints and false
alarms must not be directly compared across
unmatched experimental partitions.

### Internal uncertainty analysis

The optimized CNN1D obtained an experiment-level
bootstrap 95% confidence interval for F1 of
[0.724989,
0.870691].

The paired F1 difference relative to the prespecified
Random Forest was 0.170819,
with exploratory bootstrap 95% confidence interval
[0.044940,
0.317203].

These intervals characterize internal experimental
variation conditional on the fitted models and their
fixed predictions. They cannot be used to infer
statistical superiority over external methods.

### Limitations

- External experimental partition equivalence was
  not established.
- Training supervision and label access may differ.
- External prediction files were not evaluated.
- Published scores have limited numerical precision.
- The benchmark results were transcribed, not reproduced.
- No upstream Git commit was pinned.
- Only seven reserved experiments were evaluated internally.
- The reserved partition was previously inspected during
  descriptive exploratory data analysis.
- Internal bootstrap comparisons are exploratory and
  unadjusted for multiple comparisons.
- The primary candidate was not retrospectively changed.

### Conclusion

The results provide external scientific context for
the observed supervised performance. The optimized
CNN1D demonstrated promising numerical performance
and stronger internal experimental robustness than
the prespecified Random Forest. ENS04 demonstrated
complementarity between classical and neural models.

A definitive cross-method competitive benchmark
would require harmonized partitions, supervision
rules, alarm generation and evaluation procedures.

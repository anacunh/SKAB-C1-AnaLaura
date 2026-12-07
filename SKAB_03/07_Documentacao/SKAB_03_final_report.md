# SKAB_03 — Supervised deep learning

## Session closure

- Session: 19/21
- Tasks completed: 10/10
- Scenario: B
- Status: completed
- Final test used: no
- Final model selected: no

## Experimental consolidation

- Classical nominal configurations: 343
- Eligible classical and baseline configurations: 341
- Initial neural configurations: 102
- Optimized neural configurations: 12
- Total nominal configurations: 457
- Eligible configurations: 455
- Excluded configurations: 2
- Global Pareto configurations: 45
- Preliminary candidates: 34
- Priority candidates: 4

## Main validation results

- Best classical model: ML_GAP02_FE09_PP01_RF_unweighted
- Classical anomaly F1: 0.901636
- Classical macro F1: 0.927339
- Best neural model: LSTM_DL014
- Neural anomaly F1: 0.859412
- Neural macro F1: 0.895290
- Neural minus classical F1: -4.222380 pp
- Neural minus classical macro F1: -3.204868 pp

The best classical configuration currently outperforms the best neural configuration in pooled validation anomaly F1 and macro F1.

Different neural configurations attain higher maximum mean and minimum experiment-level F1. These results do not demonstrate simultaneous superiority of a single neural model.

## Priority candidates

- ML_GAP02_FE09_PP01_RF_unweighted: F1=0.901636; macro F1=0.927339; minimum experiment F1=0.144144; FAR=0.902346%.
- LSTM_DL014: F1=0.859412; macro F1=0.895290; minimum experiment F1=0.152577; FAR=3.970323%.
- OPT_LSTM_DL014_LR02_oof_global: F1=0.836831; macro F1=0.872367; minimum experiment F1=0.419258; FAR=10.848205%.
- CNN1D_DL034: F1=0.652750; macro F1=0.682392; minimum experiment F1=0.446344; FAR=40.204532%.

## Methodological limitations

- The present results are validation results, not final test estimates.
- The classical and neural searches used different effective training budgets.
- Nominal configurations are not independent training repetitions.
- The initial neural screening used three epochs and refined only eight configurations per architecture.
- T08 investigated two learning rates and fixed ten-epoch optimization runs.
- T08 representations were selected using prior development validation results.
- Some high pooled-F1 models perform poorly on individual experiments.
- A high minimum experiment F1 alone does not establish operational robustness.
- Original standard-deviation conventions are not uniform across all prior tasks.
- The global descriptive EDA included labels from experiments subsequently reserved for testing.
- The official SKAB benchmark has not yet been reproduced under a comparable protocol.
- No statistical superiority claim is supported by the current selection alone.

## Next session

SKAB_04 — Complementary improvement, robustness and interpretability.

The final comparison and benchmark evaluation remain reserved for SKAB_05.

No conclusion of definitive model superiority is established at this stage.

## Audit

- Previous records audited: 10
- Product references audited: 758
- Distinct immutable products: 758
- Closure checks: 27/27
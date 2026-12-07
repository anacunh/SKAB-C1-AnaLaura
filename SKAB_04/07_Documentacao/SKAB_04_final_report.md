# SKAB_04 — Complementary development

## Session closure

- Session: 20/21
- Tasks completed: 10/10
- Protocol: SKAB_V1
- Scenario: B
- Status: completed
- Final test used during development: no
- Final model selected: no

## Experimental procedures

- T01: Recuperação e auditoria
- T02: Engenharia complementar com tsfresh
- T03: Redução dimensional — PCA e UMAP
- T04: Particionamento aleatório versus agrupado
- T05: Otimização complementar das redes neurais
- T06: Calibração probabilística
- T07: Ensembles supervisionados
- T08: Robustez e quantificação das incertezas
- T09: SHAP e interpretação física
- T10: Consolidação, auditoria e encerramento

## Consolidation

- Historical candidate inventory: 34
- Historical priority candidates: 4
- Complementary configurations: 37
- Complementary priority candidates: 10
- Pareto configurations: 18
- The historical and complementary inventories overlap.

## Main validation results

- F1: RF_FE09::original = 0.901636
- F1_macro: RF_FE09::original = 0.927339
- experiment_F1_mean: LSTM_DL014::isotonic = 0.858528
- experiment_F1_min: CNN1D_DL034::original = 0.446344
- FAR_pct: RF_FE09::original = 0.902346
- MAR_pct: OPT_LSTM_DL014_LR02_oof_global::original = 13.500374
- Brier: RF_FE09::original = 0.058249
- LogLoss: ENS02 = 0.218287
- ECE: RF_FE09::isotonic = 0.022696

## Robustness and uncertainty

- Cluster bootstrap repetitions: 5,000
- Confidence intervals: 259
- Paired comparisons: 252
- RF F1 CI95: [0.7428003972194638, 0.9739478957915831]
- ENS02 minus RF F1 CI95: [-0.0525896916584297, 0.008377260493257044]

## Interpretability

- Global SHAP sample: 420
- Local cases: 23
- Unique explained observations: 442
- Features: 552
- SHAP values: 243,984
- Most important sensor: Volume Flow RateRMS
- Sensor importance share: 44.100412%
- Most important feature: volume_flow_raterms__w20__min
- Maximum additivity error: 7.8685592486e-09

## Methodological limitations

- The initial descriptive EDA included labels from experiments subsequently reserved for testing.
- The development validation partition was repeatedly used for model comparison and selection.
- Only seven validation experiments are available.
- The historical and complementary configurations are overlapping inventories, not independent models.
- Random observation-level splitting was investigated for diagnostic purposes only.
- Random splitting does not isolate temporal overlap from changes in validation composition.
- The T02 Random Forest decision-rule discrepancy was corrected in T03 without overwriting T02.
- Complementary neural configurations used one seed per training configuration.
- Calibration and stacking were evaluated by experiment-level cross-fitting.
- Cross-fitting does not remove prior validation selection bias.
- Grouped bootstrap intervals are exploratory and conditional on fixed validation predictions.
- Paired bootstrap intervals are not formal multiple-comparison tests.
- Predictive entropy is not an isolated estimate of epistemic uncertainty.
- SHAP explanations were restricted to Random Forest.
- SHAP attribution does not establish physical causality.
- SHAP importance can be affected by correlated predictors and the selected background sample.
- No independent final test performance has yet been estimated.
- No definitive superiority between supervised and unsupervised approaches has been established.

## Audit

- Previous records audited: 9
- Previous checks approved: 182
- Product references audited: 235
- Distinct previous products verified: 235
- Closure checks: 26/26
- Development signature: ba23c444ad7480250efd80cbdcc12ccf7a3933f07c179772814efd6342e4292f

## Next session

SKAB_05 — Final evaluation and scientific consolidation.

The evaluation roster, decision rules and model dependencies must be frozen before opening the reserved test partition.

No model may be selected or optimized using final test results.

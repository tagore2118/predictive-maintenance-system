# FD001 Unsupervised Anomaly Detection — Independent Verification Report

- **Overall Status:** **PASS** (`15/15` passed, `0` failed)
- **Healthy Reference:** `2,400` rows (`80` training engines × cycles `1..30`, experimental assumption)
- **Feature Count:** `28` pre-scaled anomaly features (`anomaly_pipeline.joblib` fitted strictly on 2,400 healthy rows)
- **Best Strategy A (Unsupervised `train_p99`):** `Isolation Forest` (`thr=0.5277`)
- **Best Strategy B (Val-selected `val_opt_f1`):** `Isolation Forest` (`thr=0.6500`)
- **Final Selected Detector:** **`Isolation Forest`** (primary threshold: `val_opt_f1=0.6500`; companion `train_p99=0.5277`)
- **Selected Bundle SHA-256:** `2d482db8c40b65b2c33dbda042dcbf4252f24f6b073fe81cf98d9dece650c8b4`

## Validation Metrics (20 Unseen Engines, 4,070 Rows)
- **`val_opt_f1`:** PR-AUC=`0.9426`, ROC-AUC=`0.9890`, F1=`0.8625`, Recall=`0.9306`, Precision=`0.8036`, BalAcc=`0.9449`, Healthy-ref FAR=`0.00%`, Val Early-30 FAR=`0.00%`
- **`train_p99`:** PR-AUC=`0.9426`, ROC-AUC=`0.9890`, F1=`0.6034`, Recall=`1.0000`, Precision=`0.4321`, BalAcc=`0.8819`, Healthy-ref FAR=`1.00%`, Val Early-30 FAR=`2.17%`

## Official FD001 Test Metrics (Frozen Detector)
- **Cycle-level (13,096 rows) | `val_opt_f1` (`thr=0.6500`):** PR-AUC=`0.7517`, ROC-AUC=`0.9884`, F1=`0.6667`, Recall=`0.7199`, Precision=`0.6208`, BalAcc=`0.8542`, ADR=`2.94%`, Neg-FAR=`1.14%`, CM=`TN=12618, FP=146, FN=93, TP=239`
- **Final-cycle-per-engine (100 engines) | `val_opt_f1` (`thr=0.6500`):** PR-AUC=`0.9425`, ROC-AUC=`0.9781`, F1=`0.8000`, Recall=`0.7200`, Precision=`0.9000`, BalAcc=`0.8467`, ADR=`20.00%`, Neg-FAR=`2.67%`, CM=`TN=73, FP=2, FN=7, TP=18`
- **Cycle-level (13,096 rows) | `train_p99` (`thr=0.5277`):** PR-AUC=`0.7517`, ROC-AUC=`0.9884`, F1=`0.3563`, Recall=`0.9910`, Precision=`0.2172`, BalAcc=`0.9490`, ADR=`11.57%`, Neg-FAR=`9.29%`, CM=`TN=11578, FP=1186, FN=3, TP=329`
- **Final-cycle-per-engine (100 engines) | `train_p99` (`thr=0.5277`):** PR-AUC=`0.9425`, ROC-AUC=`0.9781`, F1=`0.7463`, Recall=`1.0000`, Precision=`0.5952`, BalAcc=`0.8867`, ADR=`42.00%`, Neg-FAR=`22.67%`, CM=`TN=58, FP=17, FN=0, TP=25`

## Verification Checks (15/15)
- `[PASS]` 1. Healthy-reference count (2,400) & train-only membership
- `[PASS]` 2. Exact 28 anomaly features & order across all splits
- `[PASS]` 3. Zero NaN or Inf values in inputs and scores
- `[PASS]` 4. Zero RUL, label, unit, or time_cycles in model inputs
- `[PASS]` 5. Zero overlap between 80 train and 20 val engines
- `[PASS]` 6. Detectors fitted exclusively on 2,400 healthy-ref rows (LOF novelty=True)
- `[PASS]` 7. Scaler/imputer fitted strictly on healthy-ref train data
- `[PASS]` 8. Upstream FD001 preprocessing artifacts unchanged (SHA-256)
- `[PASS]` 9. Raw NASA FD001 files unchanged vs baseline & preprocessing_config
- `[PASS]` 10. Official test untouched during model & threshold selection
- `[PASS]` 11. Correct anomaly score direction (near-fail > healthy) for all 5 detectors
- `[PASS]` 12. Independent metric recomputation matches (diff < 1e-12)
- `[PASS]` 13. Repeated predictions deterministic (diff == 0.0)
- `[PASS]` 14. Saved detector reload reproduces scores & predictions (diff < 1e-12)
- `[PASS]` 15. Selected model bundle SHA-256 recorded & verified

- `metric_diff=0.000e+00` | `repro_diff=0.000e+00` | `reload_diff=0.000e+00`

## Methodological Limitations
- First 30 operating cycles per training engine are an experimental healthy-reference assumption, not NASA-certified healthy data.
- `failure_within_30` (`RUL <= 30`) is an engineered near-failure proxy, not certified anomaly ground truth.
- False positives in mid-life cycles may represent genuine early degradation rather than false alarms.
- Validation final-cycle evaluation (`20` complete run-to-failure engines) has only 1 class (`RUL = 0`), so AUC/PR-AUC are undefined there.

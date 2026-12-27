# NASA C-MAPSS FD003 — Classification Verification Report

- **Overall Status:** **PASS** (`15/15` passed, `0` failed)
- **Selected Model:** **`Gradient Boosting`** (threshold: **`0.430`**, `max F1 s.t. Recall >= 0.95`)
- **Model Bundle SHA-256:** `3b74248619415b173425962eb6849a242bbebf6cf3925133f162f2fb67046d78`
- **Hyperparameters:** `default untuned`

## Validation Metrics (20 Unseen Engines, 4,708 Rows)
- PR-AUC=`0.9919`, ROC-AUC=`0.9987`, F1=`0.9537`, Precision=`0.9446`, Recall=`0.9629`, BalAcc=`0.9772`, Accuracy=`0.9877`, CM=`TN=4053, FP=35, FN=23, TP=597`

## Official FD003 Test Results (Frozen Model & Threshold)
- **Cycle-level (16,596 rows):** Acc=`0.9954`, Prec=`0.8452`, Rec=`0.9003`, F1=`0.8719`, ROC-AUC=`0.9992`, PR-AUC=`0.9597`, BalAcc=`0.9487`, CM=`TN=16257, FP=48, FN=29, TP=262`
- **Final-cycle-per-engine (100 engines):** Acc=`0.9700`, Prec=`0.9048`, Rec=`0.9500`, F1=`0.9268`, ROC-AUC=`0.9969`, PR-AUC=`0.9883`, BalAcc=`0.9625`, CM=`TN=78, FP=2, FN=1, TP=19`

## Verification Checklist (15/15)

- **`[PASS]`** 1. Correct FD003 classification data loaded (20012 / 4708 / 16596)
- **`[PASS]`** 2. Exact 82-feature schema & ordering preserved
- **`[PASS]`** 3. Zero target/RUL leakage in MODEL_FEATURES
- **`[PASS]`** 4. Zero unit identifier in model inputs
- **`[PASS]`** 5. Zero official test data used during training or tuning
- **`[PASS]`** 6. Engine-wise validation split preserved (80 / 20, zero overlap)
- **`[PASS]`** 7. Group-aware CV used engine IDs as groups (GroupKFold 3)
- **`[PASS]`** 8. Preprocessing fitted strictly on training data only
- **`[PASS]`** 9. Threshold selected using validation data only
- **`[PASS]`** 10. Selected model bundle saved with SHA-256 recorded
- **`[PASS]`** 11. Independent metric recomputation matches (diff < 1e-12)
- **`[PASS]`** 12. Predictions are deterministic (diff == 0.0)
- **`[PASS]`** 13. Reloaded saved model reproduces predictions (diff < 1e-12)
- **`[PASS]`** 14. Official RUL alignment verified (1..100 vs RUL_FD003.txt)
- **`[PASS]`** 15. Raw NASA files & FD003 preprocessing artifacts unchanged (SHA-256)

- `metric_diff=0.000e+00` | `repro_diff=0.000e+00` | `reload_diff=0.000e+00`

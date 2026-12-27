# FD002 Anomaly Detection — Independent Verification Report

- **Overall Status:** **PASS** (`13/13` passed, `0` failed)
- **Selected Algorithm:** **`Isolation Forest`** (`-score_samples(X)`, higher = more anomalous)
- **Primary Threshold (`val_opt`):** `0.5942` | Unsupervised ref (`train_p99`): `0.5317`
- **Bundle SHA-256:** `4f6ea378deaabf0440dc6478b04d0b19dc1e3176f24d281b37c47afbfc123010`

## Methodological Limitations
- The first 30 cycles of each training engine (6,240 rows) are an **experimental healthy-reference assumption**, NOT NASA-certified healthy labels.
- Evaluation labels (`failure_within_30`: `RUL ≤ 30`) are engineered near-failure labels; moderate mid-life degradation (e.g., `RUL = 35–60`) counts as FP under this label.
- Upstream per-regime z-score parameters in `04_FD002_Preprocessing.ipynb` were computed on full trajectories of the 208 training engines (zero val/test leakage).

## Validation Metrics (52 Unseen Engines, `val_opt`)
- PR-AUC=`0.9111`, ROC-AUC=`0.9828`, Recall=`0.9132`, Precision=`0.7619`, F1=`0.8307`, BalAcc=`0.9301`, Healthy-ref FAR=`0.02%`, Val early-30 FAR=`0.00%`

## Official FD002 Test Metrics (Frozen, `val_opt`)
- **Final-cycle-per-engine (259 engines, 61 pos):** PR-AUC=`0.9367`, ROC-AUC=`0.9751`, Recall=`0.9508`, Precision=`0.7250`, F1=`0.8227` (`TN=176, FP=22, FN=3, TP=58`)
- **Cycle-level (33,991 rows, 1,087 pos):** PR-AUC=`0.7210`, ROC-AUC=`0.9818`, Recall=`0.8804`, Precision=`0.4588`, F1=`0.6032`, Test early-30 FAR=`0.03%` (`TN=31775, FP=1129, FN=130, TP=957`)

## Verification Checks
- `[PASS]` Healthy-reference count exact (6,240 rows, 208 engines)
- `[PASS]` Exact 28 anomaly features & order across all splits
- `[PASS]` Zero NaN/Inf in features and anomaly scores
- `[PASS]` Zero RUL/labels/unit/time_cycles in anomaly inputs
- `[PASS]` Zero train/validation engine overlap
- `[PASS]` Scaler fitted strictly on 6,240 healthy-reference rows
- `[PASS]` All 5 detectors fitted strictly on healthy-reference training rows
- `[PASS]` Upstream regime artifacts & raw NASA files unchanged (SHA-256)
- `[PASS]` Official test set untouched until after model & threshold selection
- `[PASS]` Anomaly score direction verified (near-failure median > healthy median)
- `[PASS]` Independent validation metric recomputation matches (diff < 1e-12)
- `[PASS]` Repeated prediction deterministic (max |diff| == 0.0)
- `[PASS]` Reloaded saved bundle matches live scores & preds (diff < 1e-12)
- metric_diff=`1.110e-16`, repro_diff=`0.000e+00`, reload_diff=`0.000e+00`

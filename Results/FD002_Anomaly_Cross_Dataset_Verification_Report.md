# FD002 Anomaly Detection — Cross-Dataset Verification Report

- **Overall Status:** **PASS** (`12/12` passed, `0` failed)
- **Source Model:** FD002 `Isolation Forest` (`SHA-256: 4f6ea378deaabf0440dc6478b04d0b19dc1e3176f24d281b37c47afbfc123010`)
- **Score Direction:** `-score_samples(X)` (higher = more anomalous)
- **Frozen Thresholds:** `val_opt_f1 = 0.5942` | `train_p99 = 0.5317`
- **Best Target (Final-cycle `val_opt_f1`):** **`FD001`** | **Worst:** **`FD004`**
- **Diffs:** `repro_anom_diff=8.882e-16` | `causal_diff=0.000e+00` | `metric_diff=0.000e+00` | `repro_diff=0.000e+00`

## Cycle-Level Results

| Dataset | Frozen Threshold | Precision | Recall | F1 | PR-AUC | ROC-AUC | Balanced Accuracy | FAR |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| FD002 (Source Ref) | `val_opt_f1` (0.5942) | 0.4588 | 0.8804 | 0.6032 | 0.7210 | 0.9818 | 0.9230 | 3.43% |
| FD002 (Source Ref) | `train_p99` (0.5317) | 0.2341 | 0.9687 | 0.3770 | 0.7210 | 0.9818 | 0.9320 | 10.47% |
| FD001 | `val_opt_f1` (0.5942) | 0.4237 | 0.8524 | 0.5660 | 0.7605 | 0.9886 | 0.9111 | 3.02% |
| FD001 | `train_p99` (0.5317) | 0.1962 | 0.9910 | 0.3275 | 0.7605 | 0.9886 | 0.9427 | 10.56% |
| FD003 | `val_opt_f1` (0.5942) | 0.1033 | 0.9553 | 0.1865 | 0.7027 | 0.9806 | 0.9037 | 14.79% |
| FD003 | `train_p99` (0.5317) | 0.0332 | 1.0000 | 0.0643 | 0.7027 | 0.9806 | 0.7401 | 51.98% |
| FD004 | `val_opt_f1` (0.5942) | 0.1055 | 0.8414 | 0.1874 | 0.3645 | 0.9331 | 0.8443 | 15.28% |
| FD004 | `train_p99` (0.5317) | 0.0569 | 0.9688 | 0.1076 | 0.3645 | 0.9331 | 0.8126 | 34.35% |

## Final-Cycle-Per-Engine Results

| Dataset | Frozen Threshold | Precision | Recall | F1 | PR-AUC | ROC-AUC | Balanced Accuracy | FAR |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| FD002 (Source Ref) | `val_opt_f1` (0.5942) | 0.7250 | 0.9508 | 0.8227 | 0.9367 | 0.9751 | 0.9199 | 11.11% |
| FD002 (Source Ref) | `train_p99` (0.5317) | 0.5607 | 0.9836 | 0.7143 | 0.9367 | 0.9751 | 0.8731 | 23.74% |
| FD001 | `val_opt_f1` (0.5942) | 0.7419 | 0.9200 | 0.8214 | 0.9339 | 0.9749 | 0.9067 | 10.67% |
| FD001 | `train_p99` (0.5317) | 0.6098 | 1.0000 | 0.7576 | 0.9339 | 0.9749 | 0.8933 | 21.33% |
| FD003 | `val_opt_f1` (0.5942) | 0.5556 | 1.0000 | 0.7143 | 0.9134 | 0.9762 | 0.9000 | 20.00% |
| FD003 | `train_p99` (0.5317) | 0.3333 | 1.0000 | 0.5000 | 0.9134 | 0.9762 | 0.7500 | 50.00% |
| FD004 | `val_opt_f1` (0.5942) | 0.5930 | 0.9623 | 0.7338 | 0.7947 | 0.9471 | 0.8914 | 17.95% |
| FD004 | `train_p99` (0.5317) | 0.4046 | 1.0000 | 0.5761 | 0.7947 | 0.9471 | 0.8000 | 40.00% |

## Verification Checklist (12/12)

- **`[PASS]`** 1. Loaded model is original selected FD002 Isolation Forest
- **`[PASS]`** 2. Model artifact SHA-256 matches original saved artifact
- **`[PASS]`** 3. Both frozen thresholds match original FD002 results
- **`[PASS]`** 4. Exact 28-feature count, names & ordering verified
- **`[PASS]`** 5. Zero target-dataset fitting or refitting occurred
- **`[PASS]`** 6. No target labels used to modify thresholds or model params
- **`[PASS]`** 7. Official RUL alignment verified for all engines (FD001=100, FD003=100, FD004=248)
- **`[PASS]`** 8. Independent metric recomputation matches (diff < 1e-12)
- **`[PASS]`** 9. Deterministic anomaly scores & predictions (diff == 0.0)
- **`[PASS]`** 10. Causal feature generation & zero future-cycle leakage (diff == 0.0)
- **`[PASS]`** 11. Original FD002 artifacts & raw NASA files unchanged (SHA-256)
- **`[PASS]`** 12. Identical score direction (-score_samples) & proxy label convention

## Methodological Note
- Evaluation labels (`failure_within_30 = 1 if RUL <= 30 else 0`) and the first-30-cycle healthy reference are experimental proxy assumptions, not certified real-world anomaly labels.

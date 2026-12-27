# NASA C-MAPSS FD003 — Anomaly Detection Improvements Verification Report (`15B`)

1. **Overall Status:** **PASS** (`11/11` passed, `0` failed)
2. **GroupKFold Configuration:** `GroupKFold(n_splits=3)` grouped strictly by engine ID (`unit`) on the **80 training engines only** (`22` configs × `3` folds = `66` unsupervised fits).

### 3 & 4. Per-Fold Engine Separation & Healthy-Reference Audit

| Fold | Train Eng | Held-Out Eng | Overlap | Healthy-Ref Rows | Scaler `n_samples_seen_` | Held-Out Rows | Held-Out Pos (`RUL<=30`) | Pos in Healthy-Ref |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 53 | 27 | 0 | 1590 | 1590 | 6719 | 837 (12.46%) | 0 |
| 2 | 54 | 26 | 0 | 1620 | 1620 | 6576 | 806 (12.26%) | 0 |
| 3 | 53 | 27 | 0 | 1590 | 1590 | 6717 | 837 (12.46%) | 0 |

### 5 & 6. Scaler & Unsupervised Fitting Proofs
- Every fold scaler (`SimpleImputer('median') + StandardScaler()`) matched `healthy_ref_rows` exactly (`n_samples_seen_` verified). Final scaler `n_samples_seen_ = 2400` and matches preprocessing artifact (`max |diff| = 3.252e-10`).
- Zero proxy labels (`failure_within_30`) exist in any fold's healthy reference or enter any detector's `.fit()` call. Proxy labels were used strictly for **research-based hyperparameter ranking** and `val_opt_f1` calibration.

### 7. GroupKFold(3) Best Hyperparameters by Family

| Model Family | Selected Config | Hyperparameters | CV PR-AUC | CV ROC-AUC | CV F1 (`fold_p99`) | CV Prec | CV Rec |
|---|---|---|---:|---:|---:|---:|---:|
| Isolation Forest | `n=100, ms=512` | `{"n_estimators": 100, "max_samples": 512, "contamination": "auto", "random_state": 42}` | 0.7715±0.0299 | 0.9626±0.0077 | 0.5982±0.0167 | 0.429 | 0.987 |
| One-Class SVM | `nu=0.01, g=0.01` | `{"kernel": "rbf", "nu": 0.01, "gamma": 0.01}` | 0.5348±0.0256 | 0.9344±0.0065 | 0.5048±0.0068 | 0.338 | 0.999 |
| LOF (Novelty) | `k=25` | `{"n_neighbors": 25, "novelty": true, "contamination": "auto"}` | 0.6857±0.0179 | 0.9372±0.0035 | 0.5889±0.0203 | 0.426 | 0.958 |

### 8 & 9. Validation Comparison vs Original (`15`) & Frozen Thresholds

| Experiment | Model | Config | Strategy | Threshold | PR-AUC | ROC-AUC | F1 | Precision | Recall | BalAcc | FAR (`RUL>30`) | Val Early-30 FAR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Improved (GroupKFold) | Isolation Forest | `n=100, ms=512` | `train_p99` | 0.5630 | 0.7191 | 0.9522 | 0.6244 | 0.4553 | 0.9935 | 0.9066 | 18.03% | 1.67% |
| Original (15) | Isolation Forest | `ms=auto, c=auto` | `train_p99` | 0.5842 | 0.7788 | 0.9642 | 0.6495 | 0.4820 | 0.9952 | 0.9165 | 16.22% | 1.17% |
| Improved (GroupKFold) | Isolation Forest | `n=100, ms=512` | `val_opt_f1` | 0.6191 | 0.7191 | 0.9522 | 0.7158 | 0.5874 | 0.9161 | 0.9093 | 9.76% | 0.00% |
| Original (15) | Isolation Forest | `ms=auto, c=auto` | `val_opt_f1` | 0.6246 | 0.7788 | 0.9642 | 0.7418 | 0.6085 | 0.9500 | 0.9286 | 9.27% | 0.17% |
| Improved (GroupKFold) | LOF (Novelty) | `k=25` | `train_p99` | -0.0563 | 0.7308 | 0.9492 | 0.6008 | 0.4312 | 0.9903 | 0.8961 | 19.81% | 0.50% |
| Original (15) | LOF (Novelty) | `k=25` | `train_p99` | -0.0563 | 0.7308 | 0.9492 | 0.6008 | 0.4312 | 0.9903 | 0.8961 | 19.81% | 0.50% |
| Improved (GroupKFold) | LOF (Novelty) | `k=25` | `val_opt_f1` | 1.1123 | 0.7308 | 0.9492 | 0.7106 | 0.5892 | 0.8952 | 0.9002 | 9.47% | 0.17% |
| Original (15) | LOF (Novelty) | `k=25` | `val_opt_f1` | 1.1123 | 0.7308 | 0.9492 | 0.7106 | 0.5892 | 0.8952 | 0.9002 | 9.47% | 0.17% |
| Improved (GroupKFold) | One-Class SVM | `nu=0.01, g=0.01` | `train_p99` | 0.0000 | 0.6147 | 0.9479 | 0.5465 | 0.3760 | 1.0000 | 0.8741 | 25.17% | 3.17% |
| Original (15) | One-Class SVM | `nu=0.01, g=0.01` | `train_p99` | 0.0000 | 0.6147 | 0.9479 | 0.5465 | 0.3760 | 1.0000 | 0.8741 | 25.17% | 3.17% |
| Improved (GroupKFold) | One-Class SVM | `nu=0.01, g=0.01` | `val_opt_f1` | 1.8464 | 0.6147 | 0.9479 | 0.7210 | 0.5785 | 0.9565 | 0.9254 | 10.57% | 0.17% |
| Original (15) | One-Class SVM | `nu=0.01, g=0.01` | `val_opt_f1` | 1.8464 | 0.6147 | 0.9479 | 0.7210 | 0.5785 | 0.9565 | 0.9254 | 10.57% | 0.17% |

- **Preferred model (GroupKFold + Validation):** **`LOF (Novelty)`** (`k=25`)

### 10 & 11. Early-Warning & Proxy False-Alarm Metrics (Retrospective Test: 100 Engines | Validation: 20 Engines)

> **Note:** Official FD003 test results are a **retrospective secondary analysis**, NOT a fresh independent holdout (already evaluated in `15_FD003_Anomaly_Detection.ipynb`).

| Dataset | Experiment | Model | Strategy | Alerted | Never | `>=10` cyc | `>=20` cyc | `>=30` cyc | Mean Lead | Med Lead | Premature (`RUL>30`) | NF Med Lead | FA Engines (`>30`) | `% >30` Cyc Flagged |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Val (20 eng) | Improved (GroupKFold) | Isolation Forest | `val_opt_f1` | 20/20 | 0 | 100.0% | 100.0% | 85.0% | 67.9 | 41.5 | 17 | 30.0 | 17 (85.0%) | 9.76% |
| Val (20 eng) | Improved (GroupKFold) | Isolation Forest | `train_p99` | 20/20 | 0 | 100.0% | 100.0% | 95.0% | 87.8 | 58.5 | 19 | 30.0 | 19 (95.0%) | 18.03% |
| Val (20 eng) | Improved (GroupKFold) | One-Class SVM | `val_opt_f1` | 20/20 | 0 | 100.0% | 95.0% | 90.0% | 69.6 | 41.5 | 18 | 30.0 | 18 (90.0%) | 10.57% |
| Val (20 eng) | Improved (GroupKFold) | One-Class SVM | `train_p99` | 20/20 | 0 | 100.0% | 100.0% | 100.0% | 116.1 | 84.5 | 20 | 30.0 | 20 (100.0%) | 25.17% |
| Val (20 eng) | Improved (GroupKFold) | LOF (Novelty) | `val_opt_f1` | 20/20 | 0 | 100.0% | 90.0% | 70.0% | 65.0 | 41.0 | 14 | 30.0 | 14 (70.0%) | 9.47% |
| Val (20 eng) | Improved (GroupKFold) | LOF (Novelty) | `train_p99` | 20/20 | 0 | 100.0% | 100.0% | 100.0% | 101.8 | 73.5 | 20 | 30.0 | 20 (100.0%) | 19.81% |
| Test (100 eng, retro) | Improved (GroupKFold) | Isolation Forest | `val_opt_f1` | 32/100 | 68 | 32.0% | 32.0% | 29.0% | 109.5 | 77.0 | 29 | 30.0 | 29 (29.0%) | 5.30% |
| Test (100 eng, retro) | Improved (GroupKFold) | Isolation Forest | `train_p99` | 51/100 | 49 | 51.0% | 51.0% | 49.0% | 131.1 | 88.0 | 49 | 30.0 | 49 (49.0%) | 10.10% |
| Test (100 eng, retro) | Improved (GroupKFold) | One-Class SVM | `val_opt_f1` | 35/100 | 65 | 35.0% | 34.0% | 32.0% | 107.6 | 66.0 | 32 | 30.0 | 32 (32.0%) | 4.91% |
| Test (100 eng, retro) | Improved (GroupKFold) | One-Class SVM | `train_p99` | 63/100 | 37 | 63.0% | 63.0% | 62.0% | 143.2 | 102.0 | 62 | 30.0 | 62 (62.0%) | 13.89% |
| Test (100 eng, retro) | Improved (GroupKFold) | LOF (Novelty) | `val_opt_f1` | 32/100 | 68 | 32.0% | 30.0% | 30.0% | 113.4 | 71.5 | 30 | 30.0 | 30 (30.0%) | 4.85% |
| Test (100 eng, retro) | Improved (GroupKFold) | LOF (Novelty) | `train_p99` | 55/100 | 45 | 55.0% | 55.0% | 54.0% | 163.0 | 110.0 | 54 | 30.0 | 54 (54.0%) | 9.87% |
| Test (100 eng, retro) | Original Baseline (15) | Isolation Forest | `val_opt_f1` | 31/100 | 69 | 31.0% | 31.0% | 28.0% | 92.8 | 69.0 | 28 | 30.0 | 28 (28.0%) | 4.59% |
| Test (100 eng, retro) | Original Baseline (15) | Isolation Forest | `train_p99` | 48/100 | 52 | 48.0% | 48.0% | 46.0% | 126.5 | 84.0 | 46 | 30.0 | 46 (46.0%) | 8.24% |

### 12 & 13. Verification Checklist & Integrity Checks

- **`[PASS]`** 1. Exact 32-feature schema & order preserved
- **`[PASS]`** 2. GroupKFold(3) zero engine overlap across all 3 folds
- **`[PASS]`** 3. Fold healthy-reference strictly fold-train cycles 1..30 (zero proxy labels)
- **`[PASS]`** 4. Fold & final scalers fitted strictly on healthy-ref training rows
- **`[PASS]`** 5. Unsupervised model fitting uses zero proxy labels (X_healthy only)
- **`[PASS]`** 6. Original 20-engine validation set excluded from GroupKFold search
- **`[PASS]`** 7. Thresholds computed strictly from permitted data (train_p99 & val_opt_f1)
- **`[PASS]`** 8. All 100 test engines & 20 val engines accounted for in early-warning denominator
- **`[PASS]`** 9. Saved model reload reproduces predictions deterministically (diff < 1e-12)
- **`[PASS]`** 10. Raw NASA files & FD003 preprocessing artifacts unchanged (SHA-256)
- **`[PASS]`** 11. Original 15_FD003_Anomaly_Detection artifacts & IF bundle unchanged (SHA-256)
- `final_scaler_diff=3.252e-10` | `reload_diff=0.000e+00`

### 14. Model Hashes (SHA-256)
- Improved preferred bundle (`fd003_improved_preferred_bundle.joblib`): `3701abfb7d8568f5b4447af8014031bafe8b4b132254e50b5d1aebdc9d106abc`
- Improved all-models bundle (`fd003_improved_all_models_bundle.joblib`): `1a03f3cb592cec1f9b7071f26f7937bf45c2bc9c703cddccb55ffadde00b54d8`
- Improved scaler pipeline (`fd003_improved_scaler_pipeline.joblib`): `e08612a0e91b20ef21389e1bad66897de0327562cb01a12ddceee62fbb3c348e`
- **Original `15` Isolation Forest bundle (preserved unchanged):** `6d73505e1b8b9aa531506ada7371e4448403212bf361d12baf4ee2c72ef2af67`

### 15. Limitations and Warnings
- Official FD003 test evaluation is a **retrospective secondary analysis**, not a fresh independent holdout.
- Both the 30-cycle healthy reference and `RUL <= 30` proxy labels are experimental assumptions, not certified real-world anomaly labels.
- Proxy-based false alarms (`RUL > 30`) are **not** certified real-world false alarms; early alerts at `RUL > 30` inflate raw `first_alert_cycle` lead times (hence near-failure `nf_median_lead_time` is reported separately!).
- The validation set contains only `20` engines (`5%` step per engine), so validation early-warning percentages carry substantial uncertainty.
- No fault-mode labels were invented and no separate fault-mode detection claim is made.
- In scikit-learn `IsolationForest`, `max_samples='auto'` evaluates to `min(256, n_samples) = 256` on this dataset.

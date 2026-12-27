# NASA C-MAPSS FD003 — Anomaly Detection Verification Report

- **Overall Status:** **PASS** (`12/12` passed, `0` failed)
- **Dataset:** NASA C-MAPSS **FD003** (`80` train / `20` val / `100` official test engines, `32` anomaly features, `1` operating condition, `2` NASA-documented fault modes)
- **Healthy Reference:** First `30` cycles of `80` training engines (`2,400` rows) — **experimental assumption**, not NASA-certified healthy labelling
- **Proxy Evaluation Label:** `failure_within_30 = 1 if RUL <= 30 else 0` — **NOT** independently verified real-world anomaly ground truth
- **Selected Primary Model:** **`Isolation Forest`** (`ms=auto, c=auto`)
- **Hyperparameters:** `{'n_estimators': 200, 'max_samples': 'auto', 'contamination': 'auto', 'random_state': 42}`
- **Frozen Thresholds:** `val_opt_f1 = 0.6246` (primary) | `train_p99 = 0.5842` (companion unsupervised)
- **Selection Assessment:** CLEAR SEPARATION: Isolation Forest leads One-Class SVM meaningfully on validation (dPR-AUC=+0.1641, dF1=+0.0208).
- **Best Model Bundle SHA-256:** `6d73505e1b8b9aa531506ada7371e4448403212bf361d12baf4ee2c72ef2af67`

## Validation Cycle-Level Results (20 Unseen Engines, 4,708 Rows)

| Model | Config | Strategy | Threshold | PR-AUC | ROC-AUC | F1 | Precision | Recall | BalAcc | Val Early-30 FAR | Healthy-ref FAR | RUL>30 FAR |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Isolation Forest | `ms=auto, c=auto` | `train_p99` | 0.5842 | 0.7788 | 0.9642 | 0.6495 | 0.4820 | 0.9952 | 0.9165 | 1.17% | 1.00% | 16.22% |
| Isolation Forest | `ms=auto, c=auto` | `val_opt_f1` | 0.6246 | 0.7788 | 0.9642 | 0.7418 | 0.6085 | 0.9500 | 0.9286 | 0.17% | 0.00% | 9.27% |
| One-Class SVM | `nu=0.01, g=0.01` | `train_p99` | 0.0000 | 0.6147 | 0.9479 | 0.5465 | 0.3760 | 1.0000 | 0.8741 | 3.17% | 1.00% | 25.17% |
| One-Class SVM | `nu=0.01, g=0.01` | `val_opt_f1` | 1.8464 | 0.6147 | 0.9479 | 0.7210 | 0.5785 | 0.9565 | 0.9254 | 0.17% | 0.17% | 10.57% |
| LOF (Novelty) | `k=25` | `train_p99` | -0.0563 | 0.7308 | 0.9492 | 0.6008 | 0.4312 | 0.9903 | 0.8961 | 0.50% | 1.00% | 19.81% |
| LOF (Novelty) | `k=25` | `val_opt_f1` | 1.1123 | 0.7308 | 0.9492 | 0.7106 | 0.5892 | 0.8952 | 0.9002 | 0.17% | 0.17% | 9.47% |

## Official FD003 Test Results (Frozen Models & Thresholds)

| Role | Model | Protocol | Strategy | Threshold | PR-AUC | ROC-AUC | F1 | Precision | Recall | BalAcc | FAR (RUL>30) | CM (TN/FP/FN/TP) |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| PRIMARY (Selected) | Isolation Forest | Cycle-level (16,596 rows) | `val_opt_f1` | 0.6246 | 0.5885 | 0.9818 | 0.3938 | 0.2540 | 0.8763 | 0.9152 | 4.59% | 15556/749/36/255 |
| PRIMARY (Selected) | Isolation Forest | Final-cycle (100 engines) | `val_opt_f1` | 0.6246 | 0.8501 | 0.9531 | 0.7500 | 0.6429 | 0.9000 | 0.8875 | 12.50% | 70/10/2/18 |
| PRIMARY (Selected) | Isolation Forest | Cycle-level (16,596 rows) | `train_p99` | 0.5842 | 0.5885 | 0.9818 | 0.2926 | 0.1725 | 0.9622 | 0.9399 | 8.24% | 14962/1343/11/280 |
| PRIMARY (Selected) | Isolation Forest | Final-cycle (100 engines) | `train_p99` | 0.5842 | 0.8501 | 0.9531 | 0.6897 | 0.5263 | 1.0000 | 0.8875 | 22.50% | 62/18/0/20 |
| Secondary (Frozen) | One-Class SVM | Cycle-level (16,596 rows) | `val_opt_f1` | 1.8464 | 0.3492 | 0.9765 | 0.3689 | 0.2357 | 0.8488 | 0.8998 | 4.91% | 15504/801/44/247 |
| Secondary (Frozen) | One-Class SVM | Final-cycle (100 engines) | `val_opt_f1` | 1.8464 | 0.7203 | 0.9394 | 0.7500 | 0.6429 | 0.9000 | 0.8875 | 12.50% | 70/10/2/18 |
| Secondary (Frozen) | One-Class SVM | Cycle-level (16,596 rows) | `train_p99` | 0.0000 | 0.3492 | 0.9765 | 0.2032 | 0.1132 | 0.9931 | 0.9271 | 13.89% | 14040/2265/2/289 |
| Secondary (Frozen) | One-Class SVM | Final-cycle (100 engines) | `train_p99` | 0.0000 | 0.7203 | 0.9394 | 0.5714 | 0.4000 | 1.0000 | 0.8125 | 37.50% | 50/30/0/20 |
| Secondary (Frozen) | LOF (Novelty) | Cycle-level (16,596 rows) | `val_opt_f1` | 1.1123 | 0.6152 | 0.9702 | 0.3546 | 0.2278 | 0.8007 | 0.8761 | 4.85% | 15515/790/58/233 |
| Secondary (Frozen) | LOF (Novelty) | Final-cycle (100 engines) | `val_opt_f1` | 1.1123 | 0.8409 | 0.9481 | 0.7391 | 0.6538 | 0.8500 | 0.8687 | 11.25% | 71/9/3/17 |
| Secondary (Frozen) | LOF (Novelty) | Cycle-level (16,596 rows) | `train_p99` | -0.0563 | 0.6152 | 0.9702 | 0.2503 | 0.1445 | 0.9347 | 0.9180 | 9.87% | 14695/1610/19/272 |
| Secondary (Frozen) | LOF (Novelty) | Final-cycle (100 engines) | `train_p99` | -0.0563 | 0.8409 | 0.9481 | 0.6667 | 0.5000 | 1.0000 | 0.8750 | 25.00% | 60/20/0/20 |

## Verification Checklist (12/12)

- **`[PASS]`** 1. Exact 32-feature schema and feature order
- **`[PASS]`** 2. No unit, RUL or target leakage in model inputs
- **`[PASS]`** 3. Engine-wise training/validation separation (80 / 20, zero overlap)
- **`[PASS]`** 4. No future-cycle leakage (half-life truncation diff < 1e-12)
- **`[PASS]`** 5. Engine-specific rolling feature calculations (order-indep diff == 0)
- **`[PASS]`** 6. Scaling fitted strictly on training healthy-ref data (n=2,400)
- **`[PASS]`** 7. Unsupervised model fitting uses zero proxy labels (X_healthy only)
- **`[PASS]`** 8. Thresholds selected using permitted data only (train_p99 & val_opt_f1)
- **`[PASS]`** 9. Official test data never used for fitting or threshold selection
- **`[PASS]`** 10. Deterministic predictions (diff == 0.0)
- **`[PASS]`** 11. Saved model reload reproduces predictions (diff < 1e-12)
- **`[PASS]`** 12. Raw NASA files & original FD003 preprocessing artifacts unchanged (SHA-256)

## Numerical Audit
- `scaling_match_diff=3.774e-12` | `causal_rmean_diff=0.000e+00` | `eng_indep_diff=0.000e+00`
- `if_contam_invariance_diff=0.000e+00` | `metric_diff=0.000e+00` | `repro_diff=0.000e+00` | `reload_diff=0.000e+00`

## Warnings & Limitations
- Both `healthy_ref` (first 30 cycles) and `failure_within_30` (RUL <= 30) are experimental proxy definitions; NASA does not provide certified anomaly ground truth.
- Validation final-cycle evaluation has only 1 class (all 20 complete run-to-failure validation engines end at `RUL = 0`), so ROC-AUC, PR-AUC, Balanced Accuracy, and negative-class FAR are undefined (`NaN`) there.
- `val_opt_f1` optimises F1 on 20 validation engines' proxy labels and may not match deployment cost trade-offs between missed failures and false alarms.
- `train_p99` is strictly label-free but fixes healthy-ref FAR at ~1% without accounting for out-of-sample variance or incipient degradation.
- FD003 contains two fault modes in NASA documentation; **no fault-mode labels were invented and no separate fault-mode detection claim is made**.
- `s10` is a low-variance discrete-step sensor retained from FD003 preprocessing; standardized healthy-ref scaling amplifies rare discrete jumps.

# NASA C-MAPSS FD004 — Anomaly Detection Cross-Dataset Verification Report

- **Overall Status:** **PASS** (`26` PASS, `0` WARNING, `0` FAIL / `26` total)
- **Frozen Source Model:** **`Branch_B — One-Class SVM (RBF)`** (`nu=0.01`, `gamma=0.01`, `32` features)
- **Source Model Bundle SHA-256:** `d6f02d655fc42d459c26c4d68cf19cad6a5d7d2676a168840c5fe7ba7f4f38c4`
- **Frozen Thresholds:** `val_opt_f1 = 4.686034` | `train_p99 = 0.000004`
- **Score Direction:** `score = -decision_function(X)` (**higher = more anomalous**)

## 1. Scientific Limitations
- `anomaly_proxy = 1 if RUL <= 30 else 0` are RUL-derived **proxy labels**, NOT certified real-world anomaly labels.
- The FD004 healthy reference (first `30` cycles of `199` train engines = `5,970` rows) is an **experimental assumption**, NOT certified NASA healthy ground truth.
- First-alert early-warning Category B (premature `>30` cycles) is **NOT** counted as a useful early warning (`Category A: 10–30 cycles`).

## 2. Feature Compatibility & Domain Shift Summary
| Dataset | Eng | Rows | Const Raw (of 16) | OCSVM Scaled Med `|z|` | Max `|z|` | Score Mean ± Std | `% >= opt` | `% >= p99` | Causal Diff |
|---|---:|---:|---|---:|---:|---|---:|---:|---:|
| FD004 | 248 | 41214 | `None` | 0.745 | 13.477 | -2.685 ± 3.121 | 4.54% | 11.74% | 0.0e+00 |
| FD001 | 100 | 13096 | `s10` | 0.626 | 11.346 | -2.782 ± 3.260 | 4.53% | 15.58% | 0.0e+00 |
| FD002 | 259 | 33991 | `None` | 0.680 | 14.724 | -2.440 ± 3.395 | 5.40% | 15.52% | 0.0e+00 |
| FD003 | 100 | 16596 | `None` | 0.718 | 14.143 | -2.349 ± 3.511 | 6.05% | 17.05% | 0.0e+00 |

## 3. Cross-Dataset Metrics (Both Protocols & Both Frozen Thresholds)
| Target | Protocol | Strategy | Thr | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | FAR | CM (`TN/FP/FN/TP`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FD004 | cycle_level | `val_opt_f1` | 4.6860 | 0.4233 | 0.9752 | 0.3358 | 0.7280 | 0.4596 | 0.8486 | 3.08% | `39106/1244/235/629` |
| FD004 | final_cycle | `val_opt_f1` | 4.6860 | 0.7601 | 0.9337 | 0.6575 | 0.9057 | 0.7619 | 0.8887 | 12.82% | `170/25/5/48` |
| FD004 | cycle_level | `train_p99` | 0.0000 | 0.4233 | 0.9752 | 0.1740 | 0.9745 | 0.2953 | 0.9378 | 9.90% | `36354/3996/22/842` |
| FD004 | final_cycle | `train_p99` | 0.0000 | 0.7601 | 0.9337 | 0.4907 | 1.0000 | 0.6584 | 0.8590 | 28.21% | `140/55/0/53` |
| FD001 | cycle_level | `val_opt_f1` | 4.6860 | 0.6976 | 0.9878 | 0.4705 | 0.8404 | 0.6032 | 0.9079 | 2.46% | `12450/314/53/279` |
| FD001 | final_cycle | `val_opt_f1` | 4.6860 | 0.9421 | 0.9760 | 0.7188 | 0.9200 | 0.8070 | 0.9000 | 12.00% | `66/9/2/23` |
| FD001 | cycle_level | `train_p99` | 0.0000 | 0.6976 | 0.9878 | 0.1627 | 1.0000 | 0.2799 | 0.9331 | 13.38% | `11056/1708/0/332` |
| FD001 | final_cycle | `train_p99` | 0.0000 | 0.9421 | 0.9760 | 0.5208 | 1.0000 | 0.6849 | 0.8467 | 30.67% | `52/23/0/25` |
| FD002 | cycle_level | `val_opt_f1` | 4.6860 | 0.6145 | 0.9765 | 0.4687 | 0.7921 | 0.5889 | 0.8812 | 2.97% | `31928/976/226/861` |
| FD002 | final_cycle | `val_opt_f1` | 4.6860 | 0.9097 | 0.9674 | 0.7308 | 0.9344 | 0.8201 | 0.9142 | 10.61% | `177/21/4/57` |
| FD002 | cycle_level | `train_p99` | 0.0000 | 0.6145 | 0.9765 | 0.2007 | 0.9742 | 0.3328 | 0.9230 | 12.82% | `28686/4218/28/1059` |
| FD002 | final_cycle | `train_p99` | 0.0000 | 0.9097 | 0.9674 | 0.4959 | 0.9836 | 0.6593 | 0.8378 | 30.81% | `137/61/1/60` |
| FD003 | cycle_level | `val_opt_f1` | 4.6860 | 0.7072 | 0.9880 | 0.2679 | 0.9244 | 0.4154 | 0.9397 | 4.51% | `15570/735/22/269` |
| FD003 | final_cycle | `val_opt_f1` | 4.6860 | 0.9150 | 0.9775 | 0.6923 | 0.9000 | 0.7826 | 0.9000 | 10.00% | `72/8/2/18` |
| FD003 | cycle_level | `train_p99` | 0.0000 | 0.7072 | 0.9880 | 0.1029 | 1.0000 | 0.1865 | 0.9222 | 15.57% | `13767/2538/0/291` |
| FD003 | final_cycle | `train_p99` | 0.0000 | 0.9150 | 0.9775 | 0.4167 | 1.0000 | 0.5882 | 0.8250 | 35.00% | `52/28/0/20` |

## 4. Early-Warning Analysis (First Alert Only, Mutually Exclusive, Proxy-Based)
| Target | Strategy | N Eng | Alerted | A: Useful (10–30) | B: Premature (>30) | C: Late (0–9) | D: Post-fail (<0) | E: Never | Cat A Med Lead |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FD004 | `val_opt_f1` | 248 | 88 | 17 (6.8%) | 70 (28.2%) | 1 | 0 | 160 (64.5%) | 23.0 |
| FD004 | `train_p99` | 248 | 154 | 3 (1.2%) | 151 (60.9%) | 0 | 0 | 94 (37.9%) | 25.0 |
| FD001 | `val_opt_f1` | 100 | 32 | 6 (6.0%) | 26 (26.0%) | 0 | 0 | 68 (68.0%) | 24.0 |
| FD001 | `train_p99` | 100 | 50 | 0 (0.0%) | 50 (50.0%) | 0 | 0 | 50 (50.0%) | N/A |
| FD002 | `val_opt_f1` | 259 | 87 | 21 (8.1%) | 66 (25.5%) | 0 | 0 | 172 (66.4%) | 24.0 |
| FD002 | `train_p99` | 259 | 153 | 2 (0.8%) | 151 (58.3%) | 0 | 0 | 106 (40.9%) | 23.5 |
| FD003 | `val_opt_f1` | 100 | 37 | 3 (3.0%) | 34 (34.0%) | 0 | 0 | 63 (63.0%) | 28.0 |
| FD003 | `train_p99` | 100 | 57 | 0 (0.0%) | 57 (57.0%) | 0 | 0 | 43 (43.0%) | N/A |

## 5. Complete 4×4 Anomaly Detection Cross-Dataset Matrix (`val_opt_f1` Primary Threshold)
| Source | Target | Algorithm | Thr | Cyc PR-AUC | Cyc F1 | Cyc Rec | Cyc Prec | Cyc FAR | Fin PR-AUC | Fin F1 | Fin FAR |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FD001 | FD001 | IF (raw, 28) | 0.6500 | 0.7517 | 0.6667 | 0.7199 | 0.6208 | 1.14% | 0.9425 | 0.8000 | 2.67% |
| FD001 | FD002 | IF (raw, 28) | 0.6500 | 0.0913 | 0.0696 | 0.9982 | 0.0361 | 88.10% | 0.3925 | 0.4040 | 90.91% |
| FD001 | FD003 | IF (raw, 28) | 0.6500 | 0.7229 | 0.5333 | 0.8660 | 0.3853 | 2.47% | 0.9341 | 0.8837 | 5.00% |
| FD001 | FD004 | IF (raw, 28) | 0.6500 | 0.0559 | 0.0444 | 1.0000 | 0.0227 | 92.12% | 0.3538 | 0.3630 | 95.38% |
| FD002 | FD001 | IF (Br B, 28) | 0.5942 | 0.7605 | 0.5660 | 0.8524 | 0.4237 | 3.02% | 0.9339 | 0.8214 | 10.67% |
| FD002 | FD002 | IF (Br B, 28) | 0.5942 | 0.7210 | 0.6032 | 0.8804 | 0.4588 | 3.43% | 0.9367 | 0.8227 | 11.11% |
| FD002 | FD003 | IF (Br B, 28) | 0.5942 | 0.7027 | 0.1865 | 0.9553 | 0.1033 | 14.79% | 0.9134 | 0.7143 | 20.00% |
| FD002 | FD004 | IF (Br B, 28) | 0.5942 | 0.3645 | 0.1874 | 0.8414 | 0.1055 | 15.28% | 0.7947 | 0.7338 | 17.95% |
| FD003 | FD001 | IF (raw, 32) | 0.6246 | 0.7639 | 0.6615 | 0.6446 | 0.6794 | 0.79% | 0.9456 | 0.8261 | 2.67% |
| FD003 | FD002 | IF (raw, 32) | 0.6246 | 0.0339 | 0.0621 | 1.0000 | 0.0320 | 99.82% | 0.2376 | 0.3812 | 100.00% |
| FD003 | FD003 | IF (raw, 32) | 0.6246 | 0.5885 | 0.3938 | 0.8763 | 0.2540 | 4.59% | 0.8501 | 0.7500 | 12.50% |
| FD003 | FD004 | IF (raw, 32) | 0.6246 | 0.0249 | 0.0411 | 1.0000 | 0.0210 | 99.84% | 0.2401 | 0.3522 | 100.00% |
| FD004 | FD001 | OCSVM (Br B, 32) | 4.6860 | 0.6976 | 0.6032 | 0.8404 | 0.4705 | 2.46% | 0.9421 | 0.8070 | 12.00% |
| FD004 | FD002 | OCSVM (Br B, 32) | 4.6860 | 0.6145 | 0.5889 | 0.7921 | 0.4687 | 2.97% | 0.9097 | 0.8201 | 10.61% |
| FD004 | FD003 | OCSVM (Br B, 32) | 4.6860 | 0.7072 | 0.4154 | 0.9244 | 0.2679 | 4.51% | 0.9150 | 0.7826 | 10.00% |
| FD004 | FD004 | OCSVM (Br B, 32) | 4.6860 | 0.4233 | 0.4596 | 0.7280 | 0.3358 | 3.08% | 0.7601 | 0.7619 | 12.82% |

## 6. Verification Checklist (26 Checks)

- **`[PASS]`** 1. Correct FD004 model loaded — *Branch_B One-Class SVM (RBF, nu=0.01, gamma=0.01)*
- **`[PASS]`** 2. Model hash matches — *SHA-256=d6f02d655fc42d459c26c4d68cf19cad6a5d7d2676a168840c5fe7ba7f4f38c4*
- **`[PASS]`** 3. Correct preprocessing objects loaded — *op_scaler, op_kmeans(6), reg_params(16x6) loaded*
- **`[PASS]`** 4. Exact 32-feature schema — *32 exact anomaly features verified*
- **`[PASS]`** 5. Feature ordering preserved — *Exact order across FD001-FD004*
- **`[PASS]`** 6. No model retraining — *Zero .fit() calls executed*
- **`[PASS]`** 7. No hyperparameter tuning — *nu=0.01, gamma=0.01 frozen*
- **`[PASS]`** 8. No scaler refitting — *op_scaler & ocsvm_scaler (n=5970.0) transform() only*
- **`[PASS]`** 9. No KMeans refitting — *op_kmeans.predict() only*
- **`[PASS]`** 10. No regime-normalisation refitting — *Frozen regime_normalisation_params.json applied*
- **`[PASS]`** 11. No healthy-reference refitting — *OCSVM scaler n_samples_seen_=5970 unchanged*
- **`[PASS]`** 12. Both thresholds unchanged — *val_opt_f1=4.686034, train_p99=0.000004*
- **`[PASS]`** 13. Higher score means more anomalous — *-decision_function(X); mean(RUL<=30) > mean(RUL>30) on all 4 datasets: {'FD004': True, 'FD001': True, 'FD002': True, 'FD003': True}*
- **`[PASS]`** 14. No target leakage — *Zero ID/RUL/target cols passed to model*
- **`[PASS]`** 15. Correct raw datasets loaded — *train/test/RUL for FD001-FD004 loaded*
- **`[PASS]`** 16. Correct official RUL alignment — *FD001=100, FD002=259, FD003=100, FD004=248 aligned*
- **`[PASS]`** 17. Correct proxy labels — *anomaly_proxy = (RUL <= 30) [proxy, NOT certified]*
- **`[PASS]`** 18. Correct cycle-level evaluation — *Independent recomputation max diff=0.000e+00*
- **`[PASS]`** 19. Correct final-cycle evaluation — *4 datasets x 2 thresholds = 8 final-cycle rows*
- **`[PASS]`** 20. Correct false alarm rate — *FAR = FP/(FP+TN) among proxy-negative rows verified*
- **`[PASS]`** 21. Correct early-warning categories — *5 mutually exclusive cats sum to 100/259/100/248*
- **`[PASS]`** 22. Predictions reproducible — *max repeat diff=0.000e+00*
- **`[PASS]`** 23. Model reload reproducible — *max reload diff=0.000e+00*
- **`[PASS]`** 24. Original artifacts unchanged — *23/23 SHA-256 unchanged*
- **`[PASS]`** 25. Raw datasets unchanged — *All 12 raw FD001-FD004 SHA-256 hashes unchanged*
- **`[PASS]`** 26. Feature compatibility verified — *FD004 FE repro diff=1.776e-15; max causal diff=0.000e+00*

- `max_metric_diff = 0.000e+00` | `repro_fe_diff = 1.776e-15` | `max_reload_diff = 0.000e+00` | `max_repro_diff = 0.000e+00`

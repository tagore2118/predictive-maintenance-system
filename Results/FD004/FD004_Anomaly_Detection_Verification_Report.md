# NASA C-MAPSS FD004 — Anomaly Detection Verification Report

- **Overall Status:** **PASS** (`28/28` passed, `0` failed)
- **Final Selected Model (Validation Only):** **`Branch_B — One-Class SVM`**
- **Best Params:** `{"nu": 0.01, "gamma": 0.01}`
- **Frozen Thresholds:** `val_opt_f1 = 4.686034` (`max F1 s.t. Recall >= 0.90`) | `train_p99 = 0.000004`
- **Final Bundle SHA-256:** `d6f02d655fc42d459c26c4d68cf19cad6a5d7d2676a168840c5fe7ba7f4f38c4`

## Scientific Limitations
- Healthy reference = first `30` cycles of `199` training engines (`5,970` rows) — **experimental assumption**, NOT certified NASA healthy ground truth.
- `anomaly_proxy = (RUL <= 30)` labels are **proxy labels** for evaluation and research-based CV selection, NOT certified anomaly labels.
- Premature alerts (`>30` cycles before failure) are **NOT** counted as useful early warnings (`Category A: 10–30 cycles`).

## Validation Comparison (All 6 Experiments, `val_opt_f1`)
| Branch | Algorithm | Params | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | FAR | `val_opt_f1` | Cat A | Cat B | Cat E |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Branch_B | One-Class SVM | `{"nu": 0.01, "gamma": 0.01}` | 0.78247 | 0.96713 | 0.6244 | 0.9000 | 0.7373 | 0.9097 | 8.06% | 4.6860 | 14 | 36 | 0 |
| Branch_B | LOF | `{"n_neighbors": 20, "metric": "euclidean"}` | 0.77887 | 0.96356 | 0.6058 | 0.9013 | 0.7246 | 0.9070 | 8.74% | 1.9182 | 15 | 35 | 0 |
| Branch_B | Isolation Forest | `{"n_estimators": 100, "max_samples": 512, "max_features": 1.0}` | 0.73064 | 0.95986 | 0.5974 | 0.9000 | 0.7181 | 0.9048 | 9.03% | 0.5893 | 12 | 38 | 0 |
| Branch_A | LOF | `{"n_neighbors": 10, "metric": "euclidean"}` | 0.71049 | 0.93309 | 0.4159 | 0.9039 | 0.5696 | 0.8574 | 18.91% | 1.2046 | 0 | 50 | 0 |
| Branch_A | One-Class SVM | `{"nu": 0.01, "gamma": 0.05}` | 0.43119 | 0.74225 | 0.1495 | 0.9000 | 0.2563 | 0.5685 | 76.30% | -0.5312 | 0 | 50 | 0 |
| Branch_A | Isolation Forest | `{"n_estimators": 300, "max_samples": 512, "max_features": 0.8}` | 0.27471 | 0.75458 | 0.1980 | 0.9006 | 0.3246 | 0.6786 | 54.35% | 0.4617 | 0 | 50 | 0 |

## Official Test — Cycle-Level (`41,214` Rows, `864` Proxy Pos)
| Branch | Algorithm | Strategy | Thr | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | FAR | CM (`TN/FP/FN/TP`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Branch_A | Isolation Forest | `val_opt_f1` | 0.4617 | 0.04730 | 0.74887 | 0.0358 | 0.8796 | 0.0689 | 0.6865 | 50.66% | `19907/20443/104/760` |
| Branch_A | Isolation Forest | `train_p99` | 0.6532 | 0.04730 | 0.74887 | 0.0000 | 0.0000 | 0.0000 | 0.4987 | 0.25% | `40249/101/864/0` |
| Branch_A | LOF | `val_opt_f1` | 1.2046 | 0.27100 | 0.91732 | 0.1254 | 0.7755 | 0.2159 | 0.8298 | 11.58% | `35677/4673/194/670` |
| Branch_A | LOF | `train_p99` | 1.4014 | 0.27100 | 0.91732 | 0.2418 | 0.5231 | 0.3308 | 0.7440 | 3.51% | `38933/1417/412/452` |
| Branch_A | One-Class SVM | `val_opt_f1` | -0.5312 | 0.07161 | 0.68250 | 0.0236 | 0.8542 | 0.0460 | 0.5494 | 75.55% | `9867/30483/126/738` |
| Branch_A | One-Class SVM | `train_p99` | 0.0000 | 0.07161 | 0.68250 | 0.1620 | 0.1146 | 0.1342 | 0.5509 | 1.27% | `39838/512/765/99` |
| Branch_B | Isolation Forest | `val_opt_f1` | 0.5893 | 0.36842 | 0.96799 | 0.2992 | 0.7442 | 0.4268 | 0.8534 | 3.73% | `38844/1506/221/643` |
| Branch_B | Isolation Forest | `train_p99` | 0.5536 | 0.36842 | 0.96799 | 0.2243 | 0.8785 | 0.3573 | 0.9067 | 6.51% | `37725/2625/105/759` |
| Branch_B | LOF | `val_opt_f1` | 1.9182 | 0.39609 | 0.96259 | 0.2938 | 0.7164 | 0.4167 | 0.8398 | 3.69% | `38862/1488/245/619` |
| Branch_B | LOF | `train_p99` | 1.4372 | 0.39609 | 0.96259 | 0.1903 | 0.9051 | 0.3144 | 0.9113 | 8.25% | `37022/3328/82/782` |
| Branch_B | One-Class SVM | `val_opt_f1` | 4.6860 | 0.42333 | 0.97525 | 0.3358 | 0.7280 | 0.4596 | 0.8486 | 3.08% | `39106/1244/235/629` |
| Branch_B | One-Class SVM | `train_p99` | 0.0000 | 0.42333 | 0.97525 | 0.1740 | 0.9745 | 0.2953 | 0.9378 | 9.90% | `36354/3996/22/842` |

## Verification Checklist (28/28)

- **`[PASS]`** 1. Correct preprocessing artifacts loaded — *58 guarded files; prep=PASS*
- **`[PASS]`** 2. Correct Branch A schema — *Exact 32 features*
- **`[PASS]`** 3. Correct Branch B schema — *Exact 32 features*
- **`[PASS]`** 4. Exactly 32 features per branch — *A=32, B=32, zero NaN/Inf*
- **`[PASS]`** 5. Same train/validation engine split — *199 train / 50 val identical A & B*
- **`[PASS]`** 6. No engine overlap — *intersection size = 0*
- **`[PASS]`** 7. Correct healthy-reference construction — *5,970 rows (199 train × cycles 1..30)*
- **`[PASS]`** 8. No validation/test fitting — *All detectors & scalers fitted strictly on 5,970 train healthy rows*
- **`[PASS]`** 9. No preprocessing refitting — *All preprocessing joblib/CSV files untouched*
- **`[PASS]`** 10. Correct Isolation Forest score direction — *-score_samples(X); mean(RUL<=30) > mean(healthy)*
- **`[PASS]`** 11. Correct LOF novelty=True implementation — *novelty=True verified in both Branch A & B*
- **`[PASS]`** 12. Correct One-Class SVM implementation — *RBF kernel, -decision_function(X) in both branches*
- **`[PASS]`** 13. Correct One-Class SVM scaler fitting — *StandardScaler n_samples_seen_=5970 (healthy-ref only)*
- **`[PASS]`** 14. Correct GroupKFold grouping — *GroupKFold(3) grouped by unit*
- **`[PASS]`** 15. No CV group leakage — *0 engine overlap in every fold*
- **`[PASS]`** 16. Correct hyperparameter selection — *50 CV configs evaluated (identical A & B)*
- **`[PASS]`** 17. Thresholds selected using validation only — *All 6 bundles frozen at 2026-12-25T17:30:54.811155+00:00 before test eval*
- **`[PASS]`** 18. train_p99 calculated from training healthy scores — *Exact match to 99th percentile of 5,970 healthy scores*
- **`[PASS]`** 19. Correct proxy-label construction — *anomaly_proxy = (RUL <= 30)*
- **`[PASS]`** 20. Correct official RUL alignment — *Exact 248/248 match vs RUL_FD004.txt*
- **`[PASS]`** 21. Correct cycle-level evaluation — *6 exps × 2 thresholds × 41,214 cycles*
- **`[PASS]`** 22. Correct final-cycle evaluation — *6 exps × 2 thresholds × 248 engines*
- **`[PASS]`** 23. Correct early-warning calculations — *5 mutually exclusive cats sum to 248 (test) & 50 (val)*
- **`[PASS]`** 24. Correct false alarm calculations — *max FAR rounding diff = 0.000*
- **`[PASS]`** 25. Deterministic reproducibility — *RANDOM_STATE=42; repeat score diff = 0.000e+00*
- **`[PASS]`** 26. Model reload consistency — *max reload diff across all 6 models = 0.000e+00*
- **`[PASS]`** 27. Original preprocessing artifacts unchanged — *58 SHA-256 hashes unchanged*
- **`[PASS]`** 28. All saved artifacts exist and reload correctly — *13 joblib files reloaded cleanly*

- `repro_diff = 0.000e+00` | `max_reload_diff = 0.000e+00` | `freeze=2026-12-25T17:30:54.811155+00:00` | `eval=2026-12-25T17:30:58.514979+00:00`

# NASA C-MAPSS — Common Feature Schema Selection Report (`72` vs `82`, Branch B XGBoost)

- **Overall Status:** **PASS** (`10/10` passed, `0` failed)
- **Selected Schema:** **`72-feature Branch B (14 common sensors)`**
- **Selection Rationale:** Performance is practically equivalent (Δ PR-AUC=-0.00001, Δ F1=+0.0005, Δ CV PR-AUC=-0.00049); per parsimony & cross-dataset compatibility rule, select the simpler 72-feature schema (all 14 sensors vary in all 4 datasets, avoiding constant raw s10 in FD001).
- **Recommended XGBoost Config:** `{"n_estimators": 200, "max_depth": 4, "learning_rate": 0.1, "subsample": 0.8, "colsample_bytree": 0.8, "min_child_weight": 1}` | validation `thr* = 0.740`
- **Official Test Data:** **NOT loaded or touched** (strictly validation-only schema selection; final all-4-dataset deployment model NOT trained yet).
- **Audited Individual Fit Calls:** **`62`** (`24` fold-specific preprocessing + `36` CV XGBoost + `2` final candidate XGBoost; `val_overlap = 0` in ALL `62` fits!).

## 1. Combined Validation Comparison (`567` Train / `142` Val Engines, `32,374` Val Rows)
| Experiment | Feats | Best Params | CV PR-AUC (mean±std) | Val PR-AUC | Val ROC-AUC | `thr*` | Val F1 | Val Prec | Val Rec | Val BalAcc | Per-DS F1 SD | Per-DS PR SD | Val FC Rec (`142/142` pos) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ExpA_BranchB_72f | 72 | `{"n_estimators": 200, "max_depth": 4, "learning_rate": 0.1, "subsample": 0.8, "colsample_bytree": 0.8, "min_child_weight": 1}` | 0.98468±0.00105 | 0.99000 | 0.99831 | `0.740` | 0.9438 | 0.9310 | 0.9568 | 0.9729 | 0.0064 | 0.0023 | 1.0000 (142/142) |
| ExpB_BranchB_82f | 82 | `{"n_estimators": 300, "max_depth": 5, "learning_rate": 0.05, "subsample": 0.8, "colsample_bytree": 0.8, "min_child_weight": 3}` | 0.98419±0.00099 | 0.98999 | 0.99832 | `0.760` | 0.9443 | 0.9381 | 0.9505 | 0.9703 | 0.0089 | 0.0026 | 1.0000 (142/142) |

## 2. Per-Dataset Cycle-Level Validation Breakdown
| Dataset | Feats | PR-AUC | ROC-AUC | F1 | Prec | Rec | BalAcc | CM (`TN/FP/FN/TP`) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FD001 | 72 | 0.99066 | 0.99810 | 0.9435 | 0.9309 | 0.9565 | 0.9718 | `3375/44/27/593` |
| FD001 | 82 | 0.99201 | 0.99840 | 0.9512 | 0.9444 | 0.9581 | 0.9739 | `3384/35/26/594` |
| FD002 | 72 | 0.98809 | 0.99755 | 0.9379 | 0.9299 | 0.9460 | 0.9666 | `8782/115/87/1525` |
| FD002 | 82 | 0.98727 | 0.99739 | 0.9330 | 0.9292 | 0.9367 | 0.9619 | `8782/115/102/1510` |
| FD003 | 72 | 0.99365 | 0.99907 | 0.9533 | 0.9362 | 0.9710 | 0.9808 | `4316/41/18/602` |
| FD003 | 82 | 0.99315 | 0.99898 | 0.9506 | 0.9401 | 0.9613 | 0.9763 | `4319/38/24/596` |
| FD004 | 72 | 0.99010 | 0.99868 | 0.9461 | 0.9302 | 0.9626 | 0.9764 | `11308/112/58/1492` |
| FD004 | 82 | 0.99053 | 0.99877 | 0.9507 | 0.9440 | 0.9574 | 0.9749 | `11332/88/66/1484` |

## 3. Extra 10 Features Contribution (`82f` Model: `s6, s10` + rolling/slope/`dbase`)
- **Total share in 82-feature model:** Gain = **`1.66%`** | Positive Validation Permutation Importance = **`0.98%`**
| Feature | Rank (of 82) | Gain Importance | Perm Imp Mean | Perm Imp Std |
|---|---:|---:|---:|---:|
| `s6_rmean10` | 14 | 0.00220 | 0.00051 | 0.00003 |
| `s6_rstd10` | 21 | 0.00203 | 0.00022 | 0.00004 |
| `s10_rstd10` | 34 | 0.00207 | 0.00009 | 0.00002 |
| `s10_slope20` | 43 | 0.00159 | 0.00005 | 0.00002 |
| `s6_dbase` | 46 | 0.00219 | 0.00004 | 0.00002 |
| `s10_rmean10` | 47 | 0.00168 | 0.00004 | 0.00001 |
| `s6` | 48 | 0.00134 | 0.00003 | 0.00000 |
| `s10` | 61 | 0.00078 | -0.00000 | 0.00000 |
| `s6_slope20` | 67 | 0.00128 | -0.00002 | 0.00001 |
| `s10_dbase` | 72 | 0.00144 | -0.00002 | 0.00001 |

## 4. Verification Checklist (`10/10`)

- **`[PASS]`** 1. No validation or test data entered preprocessing fitting — *24 preprocessing fits logged; val_overlap=0 in all; test files untouched*
- **`[PASS]`** 2. No target leakage — *0 unit/global_unit/RUL/target cols in either schema*
- **`[PASS]`** 3. No future-cycle leakage — *half-life trunc diff: 72f=0.0e+00, 82f=0.0e+00*
- **`[PASS]`** 4. Group-wise splitting is correct — *Per-dataset GroupShuffleSplit(0.20, 42) [non-stratified], 0 overlap*
- **`[PASS]`** 5. GroupKFold preprocessing is strictly fold-specific — *24 individual prep fits (36 CV + 2 final model fits logged individually!)*
- **`[PASS]`** 6. Feature schemas are identical across all 4 datasets — *Exact 72/82 names & orders verified*
- **`[PASS]`** 7. Thresholds selected using validation only — *72f thr*=0.740, 82f thr*=0.760*
- **`[PASS]`** 8. Results are reproducible — *repeat diff: 72f=0.0e+00, 82f=0.0e+00*
- **`[PASS]`** 9. Original artifacts remain unchanged — *9/9 SHA-256 unchanged*
- **`[PASS]`** 10. Final all-4-dataset deployment model NOT trained yet — *Schema selection only — official test files untouched*

## 5. Limitations
- Engine-wise validation split used per-source-dataset `GroupShuffleSplit(0.20, 42)` (non-stratified); class rates stayed closely balanced across splits (`|Δ| ≤ 0.5%`).
- Final-cycle validation (`142` complete run-to-failure engines) has `142/142` positive labels (`RUL = 0`), so final-cycle `ROC-AUC`, `PR-AUC`, `TN`, and `FP` are mathematically undefined/constant-positive.
- `s10` is strictly constant (`std=0.0`) in raw `FD001` (and `s6` has only `2` unique values in `FD001`).
- No official test data was evaluated here; final all-4-dataset model training & official test evaluation are deferred to the next step.

# NASA C-MAPSS FD004 — RUL Prediction Verification Report

- **Overall Status:** **PASS** (`26/26` passed, `0` failed)
- **Branch A Winner:** `Linear Regression` | Val RMSE=`18.0438`, MAE=`14.2160`, R²=`0.8051`, NASA=`84,885.32`
- **Branch B Winner:** `XGBoost` | Val RMSE=`12.7001`, MAE=`7.9093`, R²=`0.9035`, NASA=`37,331.70`
- **Final Selected Model:** **`Branch_B — XGBoost`** (`82` features, target `RUL_capped = 125`)
- **Best Hyperparameters:** `{"n_estimators": 300, "max_depth": 5, "learning_rate": 0.05, "subsample": 0.8, "colsample_bytree": 0.8, "min_child_weight": 1}`
- **Model Bundle SHA-256:** `e471efa94a31ee51e93738c4034bdad021e2e4512eecbd21da701beb1e3611bd`
- **NASA PHM08 Formula:** `d = pred - true`; `exp(-d/13)-1` if `d < 0` else `exp(d/10)-1` (exact FD001/FD002/FD003 formula — overestimation/late warning penalized more heavily).

## Validation Comparison (Target: `RUL_capped = 125`, All 8 Models)
| Branch | Model | CV RMSE (mean±std) | Val RMSE | Val MAE | Val R² | Val NASA | Val FC RMSE | Train RMSE |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Branch_B | XGBoost | 11.17±1.26 | 12.7001 | 7.9093 | 0.9035 | 37,331.70 | 6.5017 | 6.2649 |
| Branch_B | Gradient Boosting | 11.66±1.18 | 13.9560 | 8.9595 | 0.8834 | 47,688.26 | 5.7976 | 9.4293 |
| Branch_B | Random Forest | 12.14±1.04 | 14.8837 | 9.7197 | 0.8674 | 52,154.40 | 4.9030 | 3.8759 |
| Branch_B | Linear Regression | 16.10±0.64 | 17.7354 | 13.7629 | 0.8117 | 96,643.09 | 24.5966 | 15.2809 |
| Branch_A | Linear Regression | 17.04±0.83 | 18.0438 | 14.2160 | 0.8051 | 84,885.32 | 23.4183 | 16.1687 |
| Branch_A | XGBoost | 15.98±0.76 | 18.8681 | 12.7184 | 0.7869 | 109,170.51 | 9.1503 | 11.1690 |
| Branch_A | Random Forest | 16.65±0.35 | 19.9190 | 14.2499 | 0.7625 | 125,079.34 | 11.8523 | 5.6146 |
| Branch_A | Gradient Boosting | 17.46±0.51 | 20.6195 | 14.8397 | 0.7455 | 140,854.84 | 13.0667 | 16.0017 |

## Official FD004 Test Evaluation (Frozen Branch A & Branch B Winners)
| Branch | Model | Protocol | Target | Pred Type | RMSE | MAE | R² | NASA Score |
|---|---|---|---|---|---:|---:|---:|---:|
| Branch_A | Linear Regression | cycle_level | RUL_capped_125 | raw | 15.3206 | 11.5457 | 0.6380 | 340,634.31 |
| Branch_A | Linear Regression | cycle_level | RUL_capped_125 | clipped_0_125 | 14.8636 | 10.1625 | 0.6593 | 326,501.32 |
| Branch_A | Linear Regression | cycle_level | RUL_uncapped_ref | raw | 107.4879 | 78.1198 | -0.3601 | 4,982,059,018,457,156.00 |
| Branch_A | Linear Regression | final_cycle | RUL_capped_125 | raw | 18.2510 | 14.4486 | 0.8197 | 1,809.20 |
| Branch_A | Linear Regression | final_cycle | RUL_capped_125 | clipped_0_125 | 17.9501 | 13.8717 | 0.8256 | 1,763.97 |
| Branch_A | Linear Regression | final_cycle | RUL_uncapped_ref | raw | 29.1692 | 22.4063 | 0.7138 | 6,011.20 |
| Branch_B | XGBoost | cycle_level | RUL_capped_125 | raw | 10.3684 | 5.5262 | 0.8342 | 335,943.85 |
| Branch_B | XGBoost | cycle_level | RUL_capped_125 | clipped_0_125 | 10.3275 | 5.1977 | 0.8355 | 334,365.44 |
| Branch_B | XGBoost | cycle_level | RUL_uncapped_ref | raw | 105.8690 | 74.1647 | -0.3194 | 3,223,147,915,887,980.00 |
| Branch_B | XGBoost | final_cycle | RUL_capped_125 | raw | 11.3941 | 7.4865 | 0.9297 | 669.44 |
| Branch_B | XGBoost | final_cycle | RUL_capped_125 | clipped_0_125 | 11.3854 | 7.4577 | 0.9298 | 668.19 |
| Branch_B | XGBoost | final_cycle | RUL_uncapped_ref | raw | 23.9515 | 16.1345 | 0.8070 | 3,396.97 |

## Cross-Dataset Final-Cycle Comparison (Same Protocol: `RUL_capped = 125`, Raw Predictions)
| Dataset | Regimes | Faults | Feats | Selected Model | Test Engines | FC RMSE | FC MAE | FC R² | FC NASA |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| FD001 | 1 | 1 | 72 | XGBoost (Tuned) | 100 | 10.2016 | 7.5480 | 0.9352 | 153.77 |
| FD002 | 6 | 1 | 72 | Branch B XGBoost (Tuned) | 259 | 11.1249 | 7.5615 | 0.9329 | 624.77 |
| FD003 | 1 | 2 | 82 | XGBoost (Tuned) | 100 | 10.4808 | 7.3328 | 0.9284 | 211.10 |
| FD004 | 6 | 2 | 82 | Branch_B XGBoost | 248 | 11.3941 | 7.4865 | 0.9297 | 669.44 |

## Top 15 Important Features (NOT Physical Causality)
| Rank | Feature | Importance |
|---:|---|---:|
| 1 | `s11_dbase` | 0.40613 |
| 2 | `s4_dbase` | 0.15892 |
| 3 | `s17_dbase` | 0.08176 |
| 4 | `s17_rmean10` | 0.06450 |
| 5 | `s11_rmean10` | 0.03006 |
| 6 | `s3_rmean10` | 0.02841 |
| 7 | `s9_dbase` | 0.02174 |
| 8 | `s4_rmean10` | 0.01525 |
| 9 | `s2_dbase` | 0.01280 |
| 10 | `s14` | 0.01201 |
| 11 | `s11` | 0.01017 |
| 12 | `s15_rmean10` | 0.00776 |
| 13 | `s14_slope20` | 0.00719 |
| 14 | `s15_dbase` | 0.00702 |
| 15 | `s14_dbase` | 0.00619 |

## Verification Checklist (26/26)

- **`[PASS]`** 1. Correct raw dataset files loaded — *train/test/RUL_FD004.txt verified*
- **`[PASS]`** 2. Correct dataset dimensions — *train=61249x26, test=41214x26, RUL=248*
- **`[PASS]`** 3. Correct engine counts — *249 train / 248 official test engines*
- **`[PASS]`** 4. No missing values — *train=0, test=0, RUL=0*
- **`[PASS]`** 5. No duplicate rows — *train=0, test=0*
- **`[PASS]`** 6. No duplicate engine-cycle pairs — *train=0, test=0*
- **`[PASS]`** 7. Correct engine-wise train-validation split — *GroupShuffleSplit(0.20, 42): 199 / 50 engines*
- **`[PASS]`** 8. Zero engine overlap — *intersection size = 0*
- **`[PASS]`** 9. Correct retained sensor list — *16 FD004 sensors incl. s6 & s10*
- **`[PASS]`** 10. Correct feature schema — *82 features identical in Branch A & B*
- **`[PASS]`** 11. Correct feature ordering — *Exact match across train/val/test*
- **`[PASS]`** 12. No future-cycle leakage — *Preprocessing Check 18 PASS (diff_A=0.0, diff_B=0.0)*
- **`[PASS]`** 13. Causal rolling features verified — *Preprocessing Check 19 half-life truncation PASS*
- **`[PASS]`** 14. Scalers fitted only on training data — *Preprocessing scalers untouched; LR scales inside CV folds*
- **`[PASS]`** 15. KMeans fitted only on training data — *Frozen KMeans(6, n_init=20, 42) reused read-only*
- **`[PASS]`** 16. GroupKFold uses engine groups — *GroupKFold(3) grouped by unit, 0 overlap*
- **`[PASS]`** 17. No target leakage — *0 unit/RUL/target cols in X*
- **`[PASS]`** 18. Correct capped RUL calculation — *min(RUL, 125) exact across train/val/test*
- **`[PASS]`** 19. Correct official test RUL alignment — *Exact 248/248 match vs RUL_FD004.txt*
- **`[PASS]`** 20. Correct NASA PHM08 implementation — *d=+20 -> 6.3891 > d=-20 -> 3.6574 (heavier late penalty)*
- **`[PASS]`** 21. Model selection uses validation data only — *Selected Branch_B XGBoost frozen before test*
- **`[PASS]`** 22. Official test is not used for tuning — *freeze=2026-12-25T18:09:07.575428+00:00 <= eval=2026-12-25T18:09:08.987260+00:00*
- **`[PASS]`** 23. Model and preprocessing reload successfully — *11 joblibs reloaded; max diff=0.000e+00*
- **`[PASS]`** 24. Predictions are reproducible — *RANDOM_STATE=42; repeat predict diff=0.000e+00*
- **`[PASS]`** 25. Model hash is recorded — *SHA-256=e471efa94a31ee51e93738c4034bdad021e2e4512eecbd21da701beb1e3611bd*
- **`[PASS]`** 26. Raw dataset files remain unchanged — *50 guarded raw+preprocessing SHA-256 hashes unchanged*

## Clarifications & Limitations
- **Validation Final-Cycle `R²`:** All `50` complete run-to-failure validation engines terminate at constant `RUL = 0`, so `R²` is mathematically undefined (`NaN`).
- **Uncapped Cycle-Level Reference:** Models are trained on `RUL_capped = 125`, so uncapped early-cycle test rows (up to ~543 cycles) produce expected large negative residuals and extreme exponential NASA scores (reported for reference only).
- **NASA Sum Scaling:** Total NASA score scales with test-engine count (`FD002=259`, `FD004=248` vs `FD001/FD003=100`); compare per-engine NASA alongside total sum.
- `metric_diff = 0.000e+00` | `repro_diff = 0.000e+00` | `reload_diffs = {'Branch_A': 0.0, 'Branch_B': 0.0}`

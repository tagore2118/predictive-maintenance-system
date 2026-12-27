# NASA C-MAPSS FD003 — RUL Prediction Verification Report

- **Overall Status:** **PASS** (`17/17` passed, `0` failed)
- **Selected Model:** **`XGBoost (Tuned)`** (`82` features, single operating condition, NO regime normalisation)
- **Hyperparameters:** `{'reg__subsample': 0.85, 'reg__n_estimators': 350, 'reg__min_child_weight': 1, 'reg__max_depth': 6, 'reg__learning_rate': 0.05, 'reg__colsample_bytree': 1.0}`
- **Model Bundle SHA-256:** `45168a9431ca18b9a08bfb3d705c36e4728a3c632215fad1f1b0c1e5fc52bb61`
- **NASA PHM08 Formula:** `d = pred - true`; `exp(-d/13)-1` if `d < 0` else `exp(d/10)-1` (exact FD001/FD002 formula — **overestimating RUL / late warning receives the heavier penalty**).

## Validation Model Comparison (Target: `RUL_capped = 125`)

| Model | Stage | CV RMSE (mean±std) | Val RMSE | Val MAE | Val R² | Val NASA | Val FC RMSE | Train RMSE |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| XGBoost (Tuned) | tuned | 9.29±1.26 | 7.6811 | 4.6180 | 0.9649 | 4,892.00 | 2.0880 | 1.9245 |
| XGBoost | untuned | 9.68±1.12 | 7.7303 | 4.9087 | 0.9644 | 4,791.63 | 2.8697 | 5.1274 |
| Gradient Boosting | untuned | 10.42±0.91 | 8.2498 | 5.2986 | 0.9595 | 5,853.02 | 2.7591 | 6.9624 |
| Random Forest | untuned | 10.81±0.84 | 8.8651 | 5.5752 | 0.9532 | 6,761.63 | 2.7132 | 3.0159 |
| Linear Regression | untuned | 15.73±0.41 | 14.3705 | 11.1096 | 0.8771 | 17,263.16 | 31.1014 | 14.0131 |
| Dummy (Mean) | untuned | 40.53±0.06 | 41.0329 | 35.5786 | -0.0023 | 2,443,758.99 | 93.5189 | 40.5322 |

## Final Model Evaluation Summary

| Split | Protocol | Target | Pred Type | RMSE | MAE | R² | NASA Score |
|---|---|---|---|---:|---:|---:|---:|
| Validation | Cycle-level (4,708 rows) | RUL_capped (125) | raw | 7.6811 | 4.6180 | 0.9649 | 4,892.00 |
| Validation | Cycle-level (4,708 rows) | RUL_capped (125) | clipped [0,125] | 7.6742 | 4.5171 | 0.9649 | 4,841.71 |
| Validation | Final-cycle (20 engines) | RUL_capped (125) | raw | 2.0880 | 1.7536 | NaN (const 0) | 3.98 |
| Validation | Final-cycle (20 engines) | RUL_capped (125) | clipped [0,125] | 2.0856 | 1.7316 | NaN (const 0) | 3.95 |
| Official Test | Final-cycle (100 engines) | RUL_capped (125) | raw | 10.4808 | 7.3328 | 0.9284 | 211.10 |
| Official Test | Final-cycle (100 engines) | RUL_capped (125) | clipped [0,125] | 10.4780 | 7.3320 | 0.9284 | 210.76 |
| Official Test | Final-cycle (100 engines) | RUL_uncapped (ref) | raw | 12.2571 | 8.8928 | 0.9123 | 248.57 |
| Official Test | Cycle-level (16,596 rows) | RUL_capped (125) | raw | 8.9454 | 5.0134 | 0.8703 | 22,367.46 |
| Official Test | Cycle-level (16,596 rows) | RUL_capped (125) | clipped [0,125] | 8.9352 | 4.8837 | 0.8706 | 22,117.12 |
| Official Test | Cycle-level (16,596 rows) | RUL_uncapped (ref) | raw | 92.2927 | 62.3232 | -0.2008 | 31,665,106,652,476.61 |

## Top 15 Important Features

| Rank | Feature | Importance |
|---:|---|---:|
| 1 | `s4_dbase` | 0.47886 |
| 2 | `s11_dbase` | 0.20028 |
| 3 | `s17_rmean10` | 0.09025 |
| 4 | `s11_rmean10` | 0.03129 |
| 5 | `s12_slope20` | 0.02118 |
| 6 | `s15_rmean10` | 0.01635 |
| 7 | `s2_dbase` | 0.01547 |
| 8 | `s2_rmean10` | 0.01006 |
| 9 | `s9_dbase` | 0.00975 |
| 10 | `s12_dbase` | 0.00951 |
| 11 | `time_cycles` | 0.00867 |
| 12 | `s14_dbase` | 0.00833 |
| 13 | `s14_slope20` | 0.00767 |
| 14 | `s15_dbase` | 0.00654 |
| 15 | `s7_slope20` | 0.00625 |

## Verification Checklist (17/17)

- **`[PASS]`** 1. Raw dataset integrity — *train=24720x26, test=16596x26, RUL=100, zero NaNs*
- **`[PASS]`** 2. Correct raw schema — *26 NASA columns: unit, time_cycles, setting_1..3, s1..s21*
- **`[PASS]`** 3. Correct RUL construction — *train/val exact match to max_cycle - time_cycles*
- **`[PASS]`** 4. Correct RUL cap of 125 — *max capped train=125, val=125, test=125*
- **`[PASS]`** 5. Correct engine-wise split — *80 train engines (20,012 rows) / 20 val engines (4,708 rows)*
- **`[PASS]`** 6. No engine overlap between training and validation — *intersection size = 0*
- **`[PASS]`** 7. No target leakage — *Zero unit, RUL, RUL_capped, failure_cycle or target columns in X*
- **`[PASS]`** 8. No future-cycle leakage — *half-life truncation max |diff| = 0.000e+00*
- **`[PASS]`** 9. Correct feature names, order and count — *82 features, 16 FD003 sensors incl. s6 & s10, identical order across splits*
- **`[PASS]`** 10. GroupKFold grouped by engine — *GroupKFold(n_splits=3) with groups=unit (80 unique training engines)*
- **`[PASS]`** 11. No official test leakage into model selection — *Test files loaded strictly after model & hyperparameters frozen in Section 4*
- **`[PASS]`** 12. Correct official RUL alignment — *Units 1..100 match RUL_FD003.txt directly; failure_cycle = last_obs + official_RUL*
- **`[PASS]`** 13. Correct final-cycle evaluation — *100 test final cycles evaluated separately (raw RMSE=10.4808, NASA=211.10)*
- **`[PASS]`** 14. Correct NASA score — *Matches FD001/FD002 PHM08 formula: d=+20 -> 6.3891 > d=-20 -> 3.6574*
- **`[PASS]`** 15. Reproducibility — *RANDOM_STATE=42; repeat predict max |diff| = 0.000e+00*
- **`[PASS]`** 16. Model reload and prediction consistency — *joblib reload max |diff| = 0.000e+00; SHA-256=45168a9431ca18b9...*
- **`[PASS]`** 17. Raw datasets unchanged — *SHA-256 verified: raw=True, prep=True, cls=True, anom=True*

## Important Clarifications & Limitations
- **NASA Score Sign Convention:** In the established FD001/FD002 PHM08 formula (`d = pred - true`), *overestimating RUL* (`d > 0`, late warning) incurs the heavier `/10` exponential penalty, while *underestimating RUL* (`d < 0`, early/conservative warning) incurs `/13`.
- **Official Test Final-Cycle RUL:** At the last observed cycle, `true_final_RUL = official_RUL` (from `RUL_FD003.txt`), while `failure_cycle = last_observed_cycle + official_RUL` is the estimated total lifetime.
- **Validation Final-Cycle `R²`:** All 20 complete run-to-failure validation engines end at `RUL = 0`, so `R²` is mathematically undefined (`NaN`).
- **Capped Predictions vs Uncapped Cycle-Level Ground Truth:** The model is trained on `RUL_capped = 125`, so uncapped early-cycle test rows (up to ~500 cycles) produce expected large negative residuals and extreme exponential NASA penalties (`target mismatch`, reported for reference only).
- **Two Fault Modes:** FD003 contains two NASA-documented fault modes; all 16 sensors (including `s6` and `s10`) are retained without inventing fault-mode labels.

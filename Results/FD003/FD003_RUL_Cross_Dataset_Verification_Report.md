# NASA C-MAPSS FD003 — RUL Cross-Dataset Verification Report

- **Overall Status:** **PASS** (`20/20` passed, `0` failed)
- **Frozen Source Model:** **`XGBoost (Tuned)`** (`82` features, `RUL_capped = 125`, no regime normalisation)
- **Hyperparameters:** `{'reg__subsample': 0.85, 'reg__n_estimators': 350, 'reg__min_child_weight': 1, 'reg__max_depth': 6, 'reg__learning_rate': 0.05, 'reg__colsample_bytree': 1.0}`
- **Source Model SHA-256:** `45168a9431ca18b9a08bfb3d705c36e4728a3c632215fad1f1b0c1e5fc52bb61`
- **NASA PHM08 Formula:** `d = pred - actual`; `exp(-d/13)-1` if `d < 0` else `exp(d/10)-1`

## Primary Comparison (`RUL_capped = 125`, RAW Predictions)

| Dataset | Protocol | N | RMSE | MAE | R² | NASA Score |
|---|---|---:|---:|---:|---:|---:|
| FD003 (Source Test) | Final-cycle | 100 | 10.4808 | 7.3328 | 0.9284 | 211.10 |
| FD003 (Source Test) | Cycle-level | 16596 | 8.9454 | 5.0134 | 0.8703 | 22,367.46 |
| FD001 | Cycle-level | 13096 | 9.5763 | 6.0664 | 0.8794 | 19,903.74 |
| FD001 | Final-cycle | 100 | 11.1999 | 8.2334 | 0.9219 | 232.19 |
| FD002 | Cycle-level | 33991 | 44.9319 | 35.1072 | -1.4295 | 7,846,522.88 |
| FD002 | Final-cycle | 259 | 50.8828 | 41.8577 | -0.4042 | 586,757.70 |
| FD004 | Cycle-level | 41214 | 45.4587 | 35.6862 | -2.1870 | 8,387,493.20 |
| FD004 | Final-cycle | 248 | 49.2057 | 40.2201 | -0.3106 | 384,546.98 |

## Feature Compatibility & Operating-Condition Audit

| Dataset | Test Eng | Test Rows | Const Raw (of 16) | `setting_1` Range | `setting_3` Uniq | Shift Assessment | Causal Diff |
|---|---:|---:|---|---|---:|---|---:|
| FD001 | 100 | 13096 | `s10` | `[-0.0, 0.0]` | 1 | Single (compatible) | 0.0e+00 |
| FD002 | 259 | 33991 | `None` | `[0.0, 42.0]` | 2 | Multi-condition (6 regimes, UNNORMALISED) | 0.0e+00 |
| FD004 | 248 | 41214 | `None` | `[0.0, 42.0]` | 2 | Multi-condition (6 regimes, UNNORMALISED) | 0.0e+00 |

- **Best transfer dataset (final-cycle capped RMSE):** **`FD001`**
- **Worst transfer dataset (final-cycle capped RMSE):** **`FD002`**

## Verification Checklist (20/20)

- **`[PASS]`** 1. Correct frozen FD003 XGBoost model selected — *XGBoost (Tuned) from 16_FD003_RUL_Prediction.ipynb*
- **`[PASS]`** 2. Model SHA-256 unchanged — *45168a9431ca18b9a08bfb3d...*
- **`[PASS]`** 3. Exact 82-feature schema verified — *FD003 test repro max |diff| = 1.819e-12*
- **`[PASS]`** 4. Exact feature order preserved — *Exact match across FD001, FD002, FD004*
- **`[PASS]`** 5. No target dataset used for retraining — *Zero .fit() calls executed*
- **`[PASS]`** 6. No target dataset used for fine-tuning — *Frozen XGBoost booster unchanged*
- **`[PASS]`** 7. No new preprocessing fitting — *Pipeline contains only frozen imputer + reg*
- **`[PASS]`** 8. No new scaling or regime normalisation — *No StandardScaler or KMeans applied*
- **`[PASS]`** 9. No future-cycle leakage — *FD001:0.0e+00, FD002:0.0e+00, FD004:0.0e+00*
- **`[PASS]`** 10. No target leakage — *Zero ID/RUL/target cols passed to predict()*
- **`[PASS]`** 11. Correct official RUL alignment — *FD001=100, FD002=259, FD004=248 aligned*
- **`[PASS]`** 12. Correct capped RUL construction — *true_RUL_capped = min(true_RUL, 125)*
- **`[PASS]`** 13. Correct cycle-level predictions — *13,096 / 33,991 / 41,214 finite predictions*
- **`[PASS]`** 14. Correct final-cycle predictions — *100 / 259 / 248 final-cycle predictions*
- **`[PASS]`** 15. Correct RMSE, MAE and R² calculations — *Independent sklearn recomputation matched (< 1e-12)*
- **`[PASS]`** 16. Correct NASA score implementation — *d=+20 -> 6.3891 > d=-20 -> 3.6574*
- **`[PASS]`** 17. Deterministic predictions — *repeat max |diff| = 0.000e+00*
- **`[PASS]`** 18. Model reload and prediction consistency — *reload max |diff| = 0.000e+00*
- **`[PASS]`** 19. Original FD003 artifacts unchanged — *raw=True, src_rul=True, prep=True*
- **`[PASS]`** 20. All compatible target datasets evaluated successfully — *FD003 source + FD001, FD002, FD004 × 2 protocols*

## Generalisation Notes & Limitations
- **Operating-condition shift:** FD003 is single sea-level operating condition; applying its raw unnormalised features to FD002/FD004 (6 operating conditions) induces severe sensor distribution shift.
- **Capped vs uncapped target mismatch:** Full reference metrics against uncapped `RUL` are stored in `consolidated_cross_dataset_rul_metrics.csv`; early-cycle uncapped rows (up to ~500 cycles) incur large negative residuals because the model is trained on `RUL_capped = 125`.
- **No fault-mode attribution claim:** Performance differences are reported empirically without attributing errors to an unlabelled specific fault mode.

# FD002 RUL Prediction — Independent Verification Report

- **Overall Status:** **PASS** (`15/15` passed, `0` failed)
- **Best Branch A Model:** `XGBoost (Tuned)`
- **Best Branch B Model:** `XGBoost (Tuned)`
- **Final Selected Pipeline:** **`Branch B` | `XGBoost (Tuned)`** (target: `RUL_capped=125`)
- **Selected Model SHA-256:** `b239a771ec26c29d0268f4591a18f66a887fd2648c472ba4069faafe1a2620bc`

## Validation Metrics (`52` Unseen Engines, Primary Target `RUL_capped=125`)
- Cycle-level (`10,295` rows): RMSE=`11.0565`, MAE=`7.3219`, R²=`0.9300`, NASA=`24,234.4`
- Truncated 1-per-engine (`52` engines): RMSE=`11.7697`, MAE=`8.3378`, R²=`0.9225`, NASA=`115.5`

## Official FD002 Test Metrics (Frozen Model)
- **Final-cycle (`259` engines) vs `RUL_capped(125)`:** RMSE=`11.1249`, MAE=`7.5615`, R²=`0.9329`, NASA=`624.8`
- **Final-cycle (`259` engines) vs uncapped `RUL`:** RMSE=`23.4013`, MAE=`15.0077`, R²=`0.8107`, NASA=`4,627.2`
- **Cycle-level (`33,991` rows) vs `RUL_capped(125)`:** RMSE=`9.9965`, MAE=`6.5955`, R²=`0.8797`, NASA=`51,522.1`
- **Cycle-level (`33,991` rows) vs uncapped `RUL`:** RMSE=`59.9474`, MAE=`42.3546`, R²=`0.1192`, NASA=`5,427,867,972.3`

## Verification Checks (15/15)
- `[PASS]` 1. Correct train/val engine counts (208 / 52)
- `[PASS]` 2. Zero engine overlap between train and val
- `[PASS]` 3. Correct train/val RUL & RUL_capped(125) targets
- `[PASS]` 4. Correct official test RUL alignment (1..259 vs RUL_FD002.txt)
- `[PASS]` 5. Zero target/RUL/unit leakage in MODEL_FEATURES
- `[PASS]` 6. No future-cycle leakage (causal preprocessing verified)
- `[PASS]` 7. Exact 72 feature order across train, val & test
- `[PASS]` 8. Zero NaN/Inf in features or predictions
- `[PASS]` 9. All scaling/imputation fitted strictly on training data
- `[PASS]` 10. GroupKFold(3) used engine IDs as groups
- `[PASS]` 11. Official test set NOT used in model selection or tuning
- `[PASS]` 12. Independent metric recomputation matches (rel diff < 1e-12)
- `[PASS]` 13. Saved model reload reproduces predictions (diff < 1e-12)
- `[PASS]` 14. Repeated predictions deterministic (diff == 0.0)
- `[PASS]` 15. Raw NASA files & upstream artifacts unchanged (SHA-256)
- metric_diff=`0.000e+00`, repro_diff=`0.000e+00`, reload_diff=`0.000e+00`

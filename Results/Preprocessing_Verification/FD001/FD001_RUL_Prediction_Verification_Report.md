# FD001 RUL Prediction — Independent Verification Report

- **Overall Status:** **PASS** (`16/16` passed, `0` failed)
- **Feature Branch:** Single FD001 feature branch (`72` features; no Branch A / Branch B)
- **Final Selected Model:** **`XGBoost (Tuned)`** (target: `RUL_capped=125`)
- **Selected Model SHA-256:** `cfadf0b44c3ce474f1da2460084e83bd2ae110f1f7cfc90b36e253d8098f3ec9`

## Validation Metrics (20 Unseen Engines, Primary Target `RUL_capped=125`)
- Cycle-level (`4,070` rows): RMSE=`9.5433`, MAE=`6.1835`, R²=`0.9477`, NASA=`7,000.7`
- Truncated 1-per-engine (`20` engines): RMSE=`11.7961`, MAE=`8.7407`, R²=`0.8964`, NASA=`47.5`
- Final-cycle (`20` engines, all true `RUL=0`, R² undefined): RMSE=`3.3166`, MAE=`2.3838`, NASA=`6.2`

## Official FD001 Test Metrics (Frozen Pipeline)
- **Cycle-level (13,096 rows) vs `RUL_capped (125)`:** RMSE=`8.8716`, MAE=`5.8082`, R²=`0.8965`, NASA=`16,931.3` (`1.2929`/row)
- **Cycle-level (13,096 rows) vs `RUL (uncapped)`:** RMSE=`53.9343`, MAE=`37.5386`, R²=`0.1637`, NASA=`369,037,655.5` (`28179.4178`/row)
- **Final-cycle-per-engine (100 engines) vs `RUL_capped (125)`:** RMSE=`10.2016`, MAE=`7.5480`, R²=`0.9352`, NASA=`153.8` (`1.5377`/row)
- **Final-cycle-per-engine (100 engines) vs `RUL (uncapped)`:** RMSE=`11.3302`, MAE=`8.5588`, R²=`0.9257`, NASA=`175.5` (`1.7551`/row)

## Verification Checks (16/16)
- `[PASS]` 1. Correct 80/20 engine split
- `[PASS]` 2. Zero engine overlap between train and val
- `[PASS]` 3. Correct training RUL calculation (exact vs raw)
- `[PASS]` 4. Correct capped RUL(125) calculation
- `[PASS]` 5. Correct official test RUL alignment (1..100)
- `[PASS]` 6. Zero target/RUL/unit leakage in MODEL_FEATURES
- `[PASS]` 7. No future-cycle leakage (causal rolling features verified)
- `[PASS]` 8. Exact 72 feature count & order across train/val/test
- `[PASS]` 9. Zero NaN or Inf values in features or predictions
- `[PASS]` 10. All scalers & imputers fitted on training data only
- `[PASS]` 11. GroupKFold used engine IDs as groups
- `[PASS]` 12. Official test NOT used in model selection or tuning
- `[PASS]` 13. Independent metric recomputation matches (diff < 1e-12)
- `[PASS]` 14. Saved model reload reproduces predictions (diff < 1e-12)
- `[PASS]` 15. Repeated predictions deterministic (diff == 0.0)
- `[PASS]` 16. Raw NASA files & upstream FD001 artifacts unchanged (SHA-256)

- `metric_diff=0.000e+00` | `repro_diff=0.000e+00` | `reload_diff=0.000e+00`

# FD001 RUL Prediction — Cross-Dataset Verification Report

- **Overall Status:** **PASS** (`13/13` passed, `0` failed)
- **Source Model:** `XGBoost (Tuned)` (`SHA-256: cfadf0b44c3ce474f1da2460084e83bd2ae110f1f7cfc90b36e253d8098f3ec9`)
- **Best Cross-Dataset:** `FD003` | **Worst Cross-Dataset:** `FD002`

## Verification Checks (13/13)
- `[PASS]` 1. Original FD001 model bundle SHA-256 unchanged
- `[PASS]` 2. Original FD001 preprocessing artifacts unchanged (SHA-256)
- `[PASS]` 3. Zero retraining or refitting occurred
- `[PASS]` 4. Exact 72-feature schema preserved on evaluated destinations
- `[PASS]` 5. Feature order matches source model
- `[PASS]` 6. Zero target/RUL/unit leakage in model inputs
- `[PASS]` 7. Zero future-cycle leakage (causal truncation diff == 0)
- `[PASS]` 8. Official RUL alignment verified (FD002=259, FD003=100, FD004=248)
- `[PASS]` 9. Capped RUL(125) calculation exact across all destinations
- `[PASS]` 10. Independent RMSE/MAE/R²/NASA recomputation matches (diff < 1e-10)
- `[PASS]` 11. Repeated predictions deterministic across all destinations (diff == 0.0)
- `[PASS]` 12. Raw NASA files unchanged & each destination evaluated independently
- `[PASS]` 13. Incompatible FD002 Branch B honestly reported & excluded

- `repro_fe_diff=1.819e-12` | `fd002_ba_diff=1.819e-12` | `causal_diff=0.000e+00` | `metric_diff=0.000e+00` | `repro_diff=0.000e+00`

## Cross-Dataset Results Table
- **FD001 (Val, Source) | Cycle-level | `RUL_capped (125)`:** RMSE=`9.5433`, MAE=`6.1835`, R²=`0.9477`, NASA=`7,000.7` (`1.7201`/row)
- **FD001 (Test, Source) | Cycle-level | `RUL_capped (125)`:** RMSE=`8.8716`, MAE=`5.8082`, R²=`0.8965`, NASA=`16,931.3` (`1.2929`/row)
- **FD001 (Test, Source) | Cycle-level | `RUL (uncapped)`:** RMSE=`53.9343`, MAE=`37.5386`, R²=`0.1637`, NASA=`369,037,655.5` (`28179.4178`/row)
- **FD001 (Test, Source) | Final-cycle | `RUL_capped (125)`:** RMSE=`10.2016`, MAE=`7.5480`, R²=`0.9352`, NASA=`153.8` (`1.5377`/row)
- **FD001 (Test, Source) | Final-cycle | `RUL (uncapped)`:** RMSE=`11.3302`, MAE=`8.5588`, R²=`0.9257`, NASA=`175.5` (`1.7551`/row)
- **FD002 (Cross-Dataset) | Cycle-level | `RUL_capped (125)`:** RMSE=`43.9014`, MAE=`38.1136`, R²=`-1.3193`, NASA=`3,162,653.4` (`93.0438`/row)
- **FD002 (Cross-Dataset) | Cycle-level | `RUL (uncapped)`:** RMSE=`90.6010`, MAE=`74.2276`, R²=`-1.0120`, NASA=`110,591,588,554.4` (`3253555.0162`/row)
- **FD002 (Cross-Dataset) | Final-cycle | `RUL_capped (125)`:** RMSE=`47.8316`, MAE=`41.4416`, R²=`-0.2409`, NASA=`222,809.1` (`860.2666`/row)
- **FD002 (Cross-Dataset) | Final-cycle | `RUL (uncapped)`:** RMSE=`58.3030`, MAE=`48.9358`, R²=`-0.1753`, NASA=`442,692.2` (`1709.2364`/row)
- **FD003 (Cross-Dataset) | Cycle-level | `RUL_capped (125)`:** RMSE=`14.9320`, MAE=`9.4318`, R²=`0.6386`, NASA=`109,436.8` (`6.5942`/row)
- **FD003 (Cross-Dataset) | Cycle-level | `RUL (uncapped)`:** RMSE=`92.9786`, MAE=`64.2461`, R²=`-0.2187`, NASA=`31,225,217,506,769.2` (`1881490570.4248`/row)
- **FD003 (Cross-Dataset) | Final-cycle | `RUL_capped (125)`:** RMSE=`26.1685`, MAE=`18.3653`, R²=`0.5536`, NASA=`4,049.5` (`40.4954`/row)
- **FD003 (Cross-Dataset) | Final-cycle | `RUL (uncapped)`:** RMSE=`26.7829`, MAE=`19.6194`, R²=`0.5814`, NASA=`4,079.3` (`40.7934`/row)
- **FD004 (Cross-Dataset) | Cycle-level | `RUL_capped (125)`:** RMSE=`44.2391`, MAE=`39.1575`, R²=`-2.0183`, NASA=`3,309,459.4` (`80.2994`/row)
- **FD004 (Cross-Dataset) | Cycle-level | `RUL (uncapped)`:** RMSE=`136.8631`, MAE=`108.3567`, R²=`-1.2050`, NASA=`53,561,948,398,795,232.0` (`1299605677653.1089`/row)
- **FD004 (Cross-Dataset) | Final-cycle | `RUL_capped (125)`:** RMSE=`46.5997`, MAE=`40.3355`, R²=`-0.1755`, NASA=`128,683.7` (`518.8860`/row)
- **FD004 (Cross-Dataset) | Final-cycle | `RUL (uncapped)`:** RMSE=`58.1761`, MAE=`49.0291`, R²=`-0.1385`, NASA=`298,704.0` (`1204.4514`/row)

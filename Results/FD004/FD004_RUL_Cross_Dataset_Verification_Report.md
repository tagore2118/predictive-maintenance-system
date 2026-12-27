# NASA C-MAPSS FD004 — RUL Cross-Dataset Generalisation & CV Audit Report

- **Overall Status:** **PASS WITH WARNING** (`24` PASS, `1` WARNING, `0` FAIL / `25` total)
- **Frozen Source Model:** **`Branch_B — XGBoost`** (`16_FD004_RUL_Prediction.ipynb`, `82` features, `RUL_capped = 125`)
- **Hyperparameters:** `{"n_estimators": 300, "max_depth": 5, "learning_rate": 0.05, "subsample": 0.8, "colsample_bytree": 0.8, "min_child_weight": 1}`
- **Verified Model Bundle SHA-256:** `e471efa94a31ee51e93738c4034bdad021e2e4512eecbd21da701beb1e3611bd`
- **Best Cross-Dataset Target (Final-Cycle Capped RMSE):** **`FD001`** (`11.5733`) | **Worst:** **`FD003`** (`12.3431`)

## 1. Executive Summary
The frozen FD004 `Branch_B — XGBoost` model (`SHA-256: e471efa94a31ee51...`) was evaluated without any retraining, tuning, recalibration, or preprocessing refitting on FD004 (source sanity check), FD001, FD002, and FD003. Exact reproduction of FD004's saved `X_test.csv` succeeded with `max |diff| = 1.137e-13`. Cross-dataset performance varies across target subsets according to operating-condition and fault-mode alignment; see Section 5 for the complete 4×4 empirical matrix.

## 2. CV Preprocessing Audit (`16_FD004_RUL_Prediction.ipynb`)
| Transformation | Fit Scope | Fold Leakage? | Status | Evidence |
|---|---|---|---|---|
| Operating-setting StandardScaler (op_scaler) | Full 199-engine training split (49,294 rows) in 20_FD004_Preprocessing.ipynb | YES (within CV only; 0 val/test leakage) | **WARNING** | n_samples_seen_=49294 (== 49,294 train rows); reused read-only in GroupKFold(3) |
| KMeans(6, n_init=20, random_state=42) regime clustering | Full 199-engine training split (49,294 rows) in 20_FD004_Preprocessing.ipynb | YES (within CV only; 0 val/test leakage) | **WARNING** | len(labels_)=49294 (== 49,294 train rows); refit_in_rul_cv=False; ARI=1.0 across seeds |
| Within-regime sensor z-score means & stds (16 sensors x 6 regimes) | Full 199-engine training split (49,294 rows) in 20_FD004_Preprocessing.ipynb | YES (within CV only; 0 val/test leakage) | **WARNING** | Fitted via tr_df.groupby('regime')[s] in preprocessing; refit_in_rul_cv=False; 0 val/test rows |
| Data-driven sensor selection (16 retained / 5 excluded) | Full 199-engine training split in 20_FD004_Preprocessing.ipynb | YES (within CV only; 0 val/test leakage) | **WARNING** | Fixed across all folds; excludes only constant-in-regime sensors (s1,s5,s16,s18,s19) |
| Per-engine causal rolling/slope/dbase features (10/20/10 cycles) | Individual engine past+current observations only (stateless) | NO | **PASS** | Purely per-engine causal transform; half-life truncation diff = 0.0; no cross-engine stats |
| Linear Regression SimpleImputer + StandardScaler (Branch A & B) | Independently inside each GroupKFold(3) training fold | NO | **PASS** | Wrapped inside sklearn Pipeline inside CV loop (verified in notebook source: True) |
| Tree-based regressors (RF, GB, XGBoost) scaling | None (no model-level scaler applied) | NO | **PASS** | Scale-invariant tree splits on unscaled Branch A/B CSVs |
| Validation (50 eng) & Official Test (248 eng) separation | Strictly excluded from ALL preprocessing & fitting | NO | **PASS** | op_scaler/op_kmeans rows=49294 == 199 train engines only; 0 val/test rows touched |

- **Audit Note:** `op_scaler`, `KMeans(6)`, within-regime z-score means/stds, and sensor selection were fitted on the full `199`-engine training split (`49,294` rows) before `GroupKFold(3)` in `20_FD004_Preprocessing.ipynb`, so the reported CV RMSE (`11.17±1.26`) may be slightly optimistic (**WARNING**). Crucially, **zero** rows from the `50`-engine validation set or `248`-engine official test set entered any fitting step. The frozen model was **not** altered or retrained.

## 3. Feature Compatibility Audit
| Dataset | Test Eng | Rows | Const Raw (of 16) | `setting_1` Range | Centroid Dist Max | Mean |z| | Causal Diff |
|---|---:|---:|---|---|---:|---:|---:|
| FD004 | 248 | 41214 | `None` | `[0.00, 42.01]` | 0.004857 | 0.640 | 0.0e+00 |
| FD001 | 100 | 13096 | `s10` | `[-0.01, 0.01]` | 0.003535 | 0.500 | 0.0e+00 |
| FD002 | 259 | 33991 | `None` | `[0.00, 42.01]` | 0.004857 | 0.544 | 0.0e+00 |
| FD003 | 100 | 16596 | `None` | `[-0.01, 0.01]` | 0.003536 | 0.640 | 0.0e+00 |

## 4. FD004 Cross-Dataset Results (Primary: `RUL_capped = 125`, Raw Predictions)
| Target | Protocol | N | RMSE | MAE | R² | NASA Total | NASA / Sample |
|---|---|---:|---:|---:|---:|---:|---:|
| FD004 | cycle_level | 41,214 | 10.3684 | 5.5262 | 0.8342 | 335,943.85 | 8.1512 |
| FD004 | final_cycle | 248 | 11.3941 | 7.4865 | 0.9297 | 669.44 | 2.6993 |
| FD001 | cycle_level | 13,096 | 10.1491 | 6.2660 | 0.8646 | 23,668.47 | 1.8073 |
| FD001 | final_cycle | 100 | 11.5733 | 8.2610 | 0.9166 | 264.30 | 2.6430 |
| FD002 | cycle_level | 33,991 | 10.9023 | 7.1681 | 0.8570 | 63,428.32 | 1.8660 |
| FD002 | final_cycle | 259 | 12.1206 | 8.3772 | 0.9203 | 724.68 | 2.7980 |
| FD003 | cycle_level | 16,596 | 10.2665 | 6.0545 | 0.8291 | 29,620.30 | 1.7848 |
| FD003 | final_cycle | 100 | 12.3431 | 8.7368 | 0.9007 | 289.87 | 2.8987 |

### Uncapped Reference Metrics (`RUL_uncapped`, Raw Predictions)
| Target | Protocol | N | RMSE | MAE | R² | NASA Total |
|---|---|---:|---:|---:|---:|---:|
| FD004 | cycle_level | 41,214 | 105.8690 | 74.1647 | -0.3194 | 3,223,147,915,887,980.00 |
| FD004 | final_cycle | 248 | 23.9515 | 16.1345 | 0.8070 | 3,396.97 |
| FD001 | cycle_level | 13,096 | 54.2989 | 38.2511 | 0.1524 | 373,453,425.92 |
| FD001 | final_cycle | 100 | 12.7437 | 9.3310 | 0.9060 | 290.46 |
| FD002 | cycle_level | 33,991 | 60.2993 | 43.0649 | 0.1088 | 6,051,818,758.81 |
| FD002 | final_cycle | 259 | 24.0404 | 15.8200 | 0.8002 | 4,631.46 |
| FD003 | cycle_level | 16,596 | 92.7779 | 63.0524 | -0.2134 | 30,292,627,112,293.19 |
| FD003 | final_cycle | 100 | 14.1532 | 10.2968 | 0.8831 | 339.75 |

## 5. Complete 4×4 RUL Cross-Dataset Generalisation Matrix (Final-Cycle, `RUL_capped = 125`, Raw)
| Source | Target | Source Model | Feats | Test Eng | FC RMSE | FC MAE | FC R² | FC NASA | NASA / Eng |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| FD001 | FD001 | XGBoost (Tuned, raw) | 72 | 100 | 10.2016 | 7.5480 | 0.9352 | 153.77 | 1.54 |
| FD001 | FD002 | XGBoost (Tuned, raw) | 72 | 259 | 47.8316 | 41.4416 | -0.2409 | 222,809.10 | 860.27 |
| FD001 | FD003 | XGBoost (Tuned, raw) | 72 | 100 | 26.1685 | 18.3653 | 0.5536 | 4,049.54 | 40.50 |
| FD001 | FD004 | XGBoost (Tuned, raw) | 72 | 248 | 46.5997 | 40.3355 | -0.1755 | 128,683.70 | 518.89 |
| FD002 | FD001 | Branch B XGBoost (Tuned) | 72 | 100 | 11.8514 | 8.6406 | 0.9125 | 250.62 | 2.51 |
| FD002 | FD002 | Branch B XGBoost (Tuned) | 72 | 259 | 11.1249 | 7.5615 | 0.9329 | 624.77 | 2.41 |
| FD002 | FD003 | Branch B XGBoost (Tuned) | 72 | 100 | 22.3039 | 17.4383 | 0.6757 | 1,478.32 | 14.78 |
| FD002 | FD004 | Branch B XGBoost (Tuned) | 72 | 248 | 20.8732 | 14.6723 | 0.7642 | 3,887.99 | 15.68 |
| FD003 | FD001 | XGBoost (Tuned, raw) | 82 | 100 | 11.1999 | 8.2334 | 0.9219 | 232.19 | 2.32 |
| FD003 | FD002 | XGBoost (Tuned, raw) | 82 | 259 | 50.8828 | 41.8577 | -0.4042 | 586,757.70 | 2265.47 |
| FD003 | FD003 | XGBoost (Tuned, raw) | 82 | 100 | 10.4808 | 7.3328 | 0.9284 | 211.10 | 2.11 |
| FD003 | FD004 | XGBoost (Tuned, raw) | 82 | 248 | 49.2057 | 40.2201 | -0.3106 | 384,546.98 | 1550.59 |
| FD004 | FD001 | Branch B XGBoost | 82 | 100 | 11.5733 | 8.2610 | 0.9166 | 264.30 | 2.64 |
| FD004 | FD002 | Branch B XGBoost | 82 | 259 | 12.1206 | 8.3772 | 0.9203 | 724.68 | 2.80 |
| FD004 | FD003 | Branch B XGBoost | 82 | 100 | 12.3431 | 8.7368 | 0.9007 | 289.87 | 2.90 |
| FD004 | FD004 | Branch B XGBoost | 82 | 248 | 11.3941 | 7.4865 | 0.9297 | 669.44 | 2.70 |

## 6. Verification Checklist (25 Checks)

- **`[PASS]`** 1. Correct FD004 model loaded — *Branch_B XGBoost loaded*
- **`[PASS]`** 2. Model hash matches the original bundle — *SHA-256=e471efa94a31ee51e93738c4034bdad021e2e4512eecbd21da701beb1e3611bd*
- **`[PASS]`** 3. Correct preprocessing objects loaded — *op_scaler, op_kmeans(6), reg_params(16x6) loaded*
- **`[PASS]`** 4. Correct 82-feature schema — *82 exact features verified*
- **`[PASS]`** 5. Feature ordering preserved — *Exact order across FD001-FD004*
- **`[PASS]`** 6. No model retraining — *Zero .fit() calls executed*
- **`[PASS]`** 7. No model tuning — *Frozen hyperparameters unchanged*
- **`[PASS]`** 8. No scaler refitting — *op_scaler.transform() only*
- **`[PASS]`** 9. No KMeans refitting — *op_kmeans.predict() only*
- **`[PASS]`** 10. No regime-normalisation refitting — *Frozen regime_normalisation_params.json applied*
- **`[PASS]`** 11. No target leakage — *Zero unit/RUL/target cols passed to predict()*
- **`[PASS]`** 12. Correct raw dataset loading — *train/test/RUL for FD001-FD004 loaded*
- **`[PASS]`** 13. Correct engine counts — *FD001=100, FD002=259, FD003=100, FD004=248*
- **`[PASS]`** 14. Correct official RUL alignment — *All 4 datasets aligned by unit ID & last observed cycle*
- **`[PASS]`** 15. Correct capped RUL calculation — *RUL_capped = min(RUL, 125) exact*
- **`[PASS]`** 16. Correct NASA PHM08 implementation — *d=+20 > d=-20 verified*
- **`[PASS]`** 17. Correct cycle-level evaluation — *All cycle-level predictions & metrics verified*
- **`[PASS]`** 18. Correct final-cycle evaluation — *All final-cycle predictions & metrics verified*
- **`[PASS]`** 19. Correct uncapped reference evaluation — *8 uncapped reference rows reported separately*
- **`[PASS]`** 20. Predictions reproducible — *max repeat diff=0.000e+00*
- **`[PASS]`** 21. Model reload reproducible — *max reload diff=0.000e+00*
- **`[PASS]`** 22. No modification to original model artifacts — *21/21 SHA-256 unchanged*
- **`[PASS]`** 23. No modification to raw datasets — *All 12 raw FD001-FD004 SHA-256 hashes unchanged*
- **`[PASS]`** 24. Cross-dataset feature compatibility verified — *FD004 FE repro diff=1.137e-13; max causal diff=0.000e+00*
- **`[WARNING]`** 25. CV preprocessing audit completed and documented — *op_scaler, KMeans(6), regime stats & sensor selection fitted on full 199-engine train split before GroupKFold(3); 0 val/test leakage*

## 7. Limitations & Conclusions
- **Single-condition constant sensors:** `s10` (and inspect exact `const_raw_sensors_of_16` above) is constant in FD001/FD003 under raw readings, producing a small constant offset after applying FD004's frozen regime parameters — reported transparently without altering the feature schema.
- **Uncapped target mismatch:** Early-cycle uncapped rows (up to ~543 cycles) yield expected large negative residuals and extreme exponential NASA scores because the model is trained on `RUL_capped = 125`.
- **NASA scaling:** Total NASA score scales with test-engine count (`FD002=259`, `FD004=248` vs `FD001/FD003=100`); compare `NASA / Eng` alongside total NASA.
- **No universal superiority claim** is made from a single target dataset; conclusions reflect the full 4×4 final-cycle matrix above.
- `max_metric_diff = 0.000e+00` | `repro_fe_diff = 1.137e-13` | `max_reload_diff = 0.000e+00` | `max_repro_diff = 0.000e+00`

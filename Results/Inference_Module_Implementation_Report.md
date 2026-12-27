# Inference Module Implementation & Verification Report — Phase 2

- **Project Root:** `C:\Users\tagor\ML\Predictive Maintenance System for Industrial Machinery`
- **Overall Status:** **`PASS WITH WARNING`** *(all functional, parity, isolation, AST, and integrity tests passed; minor benign warnings documented in Section 8)*
- **Scope:** Read-only inference modules preparing the three independent ML pipelines for Streamlit integration. **No Streamlit UI created, no models retrained, and zero existing notebooks, bundles, or datasets modified.**

---

## 1. Files Created

| File | Purpose |
|---|---|
| `app/__init__.py` | Top-level application package marker |
| `app/pipelines/__init__.py` | Public API exports for all 3 independent pipelines |
| `app/pipelines/config.py` | Centralized artifact paths, expected SHA-256 digests, raw column schema, sensor lists, frozen hyperparameters, and `verify_artifact()` / `normalize_dataset_id()` |
| `app/pipelines/common_features.py` | Pure read-only input validation (`validate_engine_df`) and causal feature-engineering helpers (`apply_regime_normalisation`, `build_causal_trend_features`, `build_causal_anomaly_features`) |
| `app/pipelines/classification.py` | Pipeline 1 — `load_classification_model()`, `predict_failure_probability()`, `predict_failure_probability_batch()` |
| `app/pipelines/anomaly.py` | Pipeline 2 — `load_anomaly_model()`, `score_anomalies()`, `score_anomalies_batch()` |
| `app/pipelines/rul.py` | Pipeline 3 — `load_rul_model()`, `predict_rul()`, `predict_rul_batch()` |
| `tests/test_inference.py` | End-to-end verification, validation, AST `.fit()`-ban, full `104,897`-row parity, isolation, and SHA-256 integrity suite |

---

## 2. Model & Preprocessing Artifact Paths Used

All artifacts are validated for existence and SHA-256 digest on load (`verify_hash=True` default). No silent fallback to any alternative model exists.

| Pipeline | Dataset | Model Path (relative to project root) | External Preprocessing Artifacts | Verified SHA-256 |
|---|---|---|---|---|
| **Classification** | Unified (`FD001–FD004`) | `Models/Unified_Classification/unified_cmapss_cls_deployment_bundle.joblib` | None (self-contained `dict`) | `24a25ed6bee9e5ea7313b0dcf4a177973acf7cbb47acc34fc25cc76cbf721774` |
| **Anomaly (Method C)** | `FD001` | `Models/Anomaly_Detection/Protocol_B_Calibration_Audit/LODO_FD001__MethodC_IndepCal__Isolation_Forest.joblib` | None (self-contained `dict`) | `d004b9038113b899c7d7d80ec3e4b4e99e5315b36fd81999cc098359ab7c3b3e` |
| **Anomaly (Method C)** | `FD002` | `Models/Anomaly_Detection/Protocol_B_Calibration_Audit/LODO_FD002__MethodC_IndepCal__Isolation_Forest.joblib` | None (self-contained `dict`) | `32640fd09b2b76ef8876becb370ca5e551f403768a6afad8560cdc333b78e352` |
| **Anomaly (Method C)** | `FD003` | `Models/Anomaly_Detection/Protocol_B_Calibration_Audit/LODO_FD003__MethodC_IndepCal__Isolation_Forest.joblib` | None (self-contained `dict`) | `9054bac2f55ac03fbde1cba4244f002a1bb88cb64700d9dba6056b25d00b16d0` |
| **Anomaly (Method C)** | `FD004` | `Models/Anomaly_Detection/Protocol_B_Calibration_Audit/LODO_FD004__MethodC_IndepCal__Isolation_Forest.joblib` | None (self-contained `dict`) | `679136612257632fc99d50d557d1a7715b8d80e924202851c88516d439401ae6` |
| **RUL Prediction** | `FD001` | `Models/RUL_Prediction/FD001/fd001_final_rul_pipeline.joblib` | None (self-contained `dict`) | `cfadf0b44c3ce474f1da2460084e83bd2ae110f1f7cfc90b36e253d8098f3ec9` |
| **RUL Prediction** | `FD002` | `Models/RUL_Prediction/FD002/fd002_final_rul_pipeline.joblib` | `Dataset/Processed/FD002/artifacts/{operating_setting_scaler.joblib, operating_regime_kmeans.joblib, preprocessing_config.json}` (key `"regime_normalization_params"`) | `b239a771ec26c29d0268f4591a18f66a887fd2648c472ba4069faafe1a2620bc` |
| **RUL Prediction** | `FD003` | `Results/FD003/RUL/Models/fd003_best_rul_pipeline.joblib` | `Results/FD003/RUL/Models/rul_feature_schema.json` *(linear `StandardScaler` file intentionally excluded)* | `45168a9431ca18b9a08bfb3d705c36e4728a3c632215fad1f1b0c1e5fc52bb61` |
| **RUL Prediction** | `FD004` | `Results/FD004/RUL/Models/FD004_final_selected_rul_bundle.joblib` | `Results/FD004/Preprocessing/Common/{operating_setting_scaler.joblib, operating_regime_kmeans.joblib, regime_normalisation_params.json}` | `e471efa94a31ee51e93738c4034bdad021e2e4512eecbd21da701beb1e3611bd` |

---

## 3. Preprocessing Implementation & Feature Schemas

All three pipelines remain **strictly independent** (no shared output-to-input coupling; anomaly scores never enter RUL or classification):

| Pipeline | Preprocessing Branch | Sensors | Features & Order | Causal Rolling Formulas | Output & Threshold / Convention |
|---|---|---|---|---|---|
| **Classification** | Branch B (`op_scaler` + `KMeans(6)` + regime z-score) | `14` common sensors (`s2, s3, s4, s7, s8, s9, s11, s12, s13, s14, s15, s17, s20, s21`) | **`72`** (`time_cycles`, `14` sensors, `hpc_temp_rise`, `rmean10`, `rstd10`, `slope20`, `dbase`) | `hpc_temp_rise = raw(s3 - s2)` **before** z-score; `rmean10(min=1)`, `rstd10(min=2, fill=0)`, `slope20(min=5, fill=0)`, `dbase(cyc<=10)` | Probability `p(failure_within_30)` + alert at frozen threshold **`0.735`** |
| **Anomaly Detection** | Branch B (dataset-specific Method C bundle's `op_scaler`, `KMeans(6)`, `reg_params`, plus `feature_pipeline`) | `14` common sensors | **`28`** (`14` sensors + `14` `*_rmean10`) | `rmean10(min=1)` on regime-normalised sensors | `-detector.score_samples(X_scaled)` (higher = more anomalous, **NOT** failure probability); frozen `cal_p99` / `cal_p995` per bundle |
| **RUL — FD001** | Raw single-condition | `14` sensors | **`72`** (identical to Classification order) | Same causal formulas on raw sensors | `rul_raw` & `rul_clipped` in `[0, 125]` cycles |
| **RUL — FD002** | Branch B (external `FD002` artifacts) | `14` sensors | **`72`** (identical to Classification/FD001) | `hpc_temp_rise = raw(s3 - s2)` **before** z-score + causal formulas | `rul_raw` & `rul_clipped` in `[0, 125]` cycles |
| **RUL — FD003** | Raw single-condition | `16` sensors (adds **`s6, s10`**) | **`82`** (ordered via `rul_feature_schema.json`) | Same causal formulas on raw sensors | `rul_raw` & `rul_clipped` in `[0, 125]` cycles |
| **RUL — FD004** | Branch B (external `FD004` artifacts) | `16` sensors (adds **`s6, s10`**) | **`82`** (identical to FD003) | `hpc_temp_rise = raw(s3 - s2)` **before** z-score + causal formulas + strict NaN/Inf guard | `rul_raw` & `rul_clipped` in `[0, 125]` cycles |

### Input Validation Guarantees (`validate_engine_df`)
- Requires all `26` NASA columns: `unit, time_cycles, setting_1, setting_2, setting_3, s1..s21`.
- Rejects empty DataFrames, missing columns, non-numeric/NaN/Inf values, non-positive or non-integer `time_cycles`, non-integer `unit`, and duplicate `(unit, time_cycles)` pairs.
- Single-engine APIs enforce `unit.nunique() == 1` (never mix different engines in one engine-level prediction).
- Sorts chronologically (`mergesort`) and requires baseline history (`time_cycles <= 10`) for `*_dbase` features in Classification and RUL rather than silently fabricating shifted baselines.

### Frozen Method C Calibration Thresholds Loaded Directly From Bundles
| Dataset | `cal_p99` | `cal_p995` |
|---|---:|---:|
| **FD001** | `0.59045` | `0.60810` |
| **FD002** | `0.61372` | `0.62076` |
| **FD003** | `0.60904` | `0.61909` |
| **FD004** | `0.58884` | `0.60517` |

*(Each bundle's own threshold is validated against `held_out_dataset`; mixing bundles across datasets raises `ValueError`.)*

---

## 4. Test Execution Results (`tests/test_inference.py`)

Command executed with `C:\Users\tagor\anaconda3\python.exe` — **exit code `0` (`ALL INFERENCE TESTS PASSED`)**.

| Verification Check | Result | Details |
|---|---|---|
| AST `.fit()` / `.fit_transform()` / `.fit_predict()` ban | **`PASS`** | `7` files under `app/` scanned, **`0`** fit calls found |
| Model loading & SHA-256 verification | **`PASS`** | `1` CLS + `4` Method C IF + `4` RUL + `6` FD002/FD004 external artifacts loaded & verified |
| Feature count, order & forbidden-column check | **`PASS`** | `72f` (`CLS == FD001 == FD002`), `82f` (`FD003 == FD004`), `28f` (all 4 Method C bundles); `0` forbidden columns |
| Input validation & sorting invariance | **`PASS`** | `15/15` checks passed (empty, missing col, NaN, Inf, mixed engines, duplicate cycle, missing baseline, bad `dataset_id`, bad `threshold_key`, mismatched bundles, shuffled==sorted exact match `atol=0.0`) |
| Single-engine vs batch isolation | **`PASS`** | First & last engine of all 4 datasets matched batch output with `max |diff| < 1e-12` |
| Post-test artifact integrity | **`PASS`** | **`20/20`** guarded model, external preprocessing, and raw test files SHA-256 unchanged |

---

## 5. Full Official Test Prediction Parity Results (`104,897` Rows)

Compared directly against saved notebook official test prediction CSVs (exact row alignment verified by `unit` + `time_cycles`):

| Dataset | Rows | Classification `max |diff|` (vs `prob`) | Cls Alert Mismatches | Anomaly `max |diff|` (vs `score`) | Anomaly Flag Mismatches (`p99` / `p995`) | RUL `max |diff|` (vs raw pred) |
|---|---:|---:|---:|---:|---:|---:|
| **FD001** | `13,096` | **`1.110e-16`** | **`0`** | **`5.551e-17`** | **`0` / `0`** | **`7.544e-06`** |
| **FD002** | `33,991` | **`1.110e-16`** | **`0`** | **`5.551e-17`** | **`0` / `0`** | **`7.593e-06`** |
| **FD003** | `16,596` | **`1.110e-16`** | **`0`** | **`5.551e-17`** | **`0` / `0`** | **`1.421e-14`** |
| **FD004** | `41,214` | **`1.110e-16`** | **`0`** | **`5.551e-17`** | **`0` / `0`** | **`1.421e-14`** |

> **Reference CSV note:** `FD001` (`RUL_pred`) and `FD002` (`predicted_RUL`) saved prediction CSVs exhibit `~7.5e-06` rounding differences matching float32/6-digit serialization precision; `FD003`, `FD004`, Unified Classification, and Method C Anomaly match to double-precision machine epsilon (`1e-14` to `5.55e-17`), with **zero** binary flag mismatches across all `104,897` rows.

---

## 6. Reference Prediction Files Compared Against

- **Classification:** `Results/Unified_Classification/Predictions/official_test_FD00{1..4}_cycle_predictions.csv` (`prob`, `pred`)
- **Anomaly (Method C):** `Results/Official_NASA_Anomaly_Test_Evaluation/Predictions/official_test_FD00{1..4}__Method_C_IndepCal__cycle_preds.csv` (`score`, `pred_MethodC_cal_p99`, `pred_MethodC_cal_p995`)
- **RUL FD001:** `Results/RUL_Prediction/FD001/official_test_cycle_predictions.csv` (`RUL_pred`)
- **RUL FD002:** `Results/RUL_Prediction/FD002/official_test_cycle_predictions.csv` (`predicted_RUL`)
- **RUL FD003:** `Results/FD003/RUL/Predictions/official_test_cycle_predictions.csv` (`pred_rul_raw`)
- **RUL FD004:** `Results/FD004/RUL/Predictions/official_test_cycle_predictions.csv` (`Branch_B_pred_raw`)

---

## 7. Missing Dependencies

- **None.** All required runtime libraries (`streamlit 1.58.0`, `plotly 6.7.0`, `altair 6.0.0`, `scikit-learn 1.9.0`, `xgboost 3.4.1`, `joblib 1.5.3`, `pandas 3.0.3`, `numpy 2.4.6`, `scipy 1.18.0`) are installed and verified in `C:\Users\tagor\anaconda3\python.exe`.
- No external preprocessing or schema files are missing.

---

## 8. Remaining Warnings & Notes

1. **Benign scikit-learn `UserWarning`:** `X has feature names, but SimpleImputer was fitted without feature names` appeared during `FD003` RUL and Anomaly `SimpleImputer.transform()` calls (those original imputers were fitted on NumPy arrays). Does not affect predictions (`max |diff| <= 1.421e-14`); left untouched to preserve strict DataFrame column-order enforcement.
2. **Baseline-cycle requirement for uploaded custom CSVs:** Engines whose histories begin after `time_cycles = 10` are intentionally rejected by `build_causal_trend_features` for Classification and RUL because `*_dbase` depends on cycles `1..10`. The future Streamlit UI should inform users clearly when uploading custom CSVs.
3. **Anomaly score interpretation:** Anomaly scores from `score_anomalies()` represent statistical deviation from the experimental `cycles 1..30` healthy-reference assumption — **never** calibrated failure probabilities. Display `score_interpretation` prominently in the Streamlit UI.
4. **Raw NASA data location:** `RAW_DATA_DIR` resolves to the project root (since `Dataset/CMaps/` does not exist).
5. **Ready for Phase 3 (Streamlit UI):** All three independent Python inference modules are verified, deterministic, hash-checked, and ready to import directly into a Streamlit app.

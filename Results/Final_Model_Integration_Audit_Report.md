# Final Model Integration Readiness Audit Report — Streamlit Deployment

- **Project Root:** `C:\Users\tagor\ML\Predictive Maintenance System for Industrial Machinery`
- **Audit Scope:** **AUDIT-ONLY** — zero training, retraining, fine-tuning, modification, overwriting, or deletion of any model, notebook, dataset, report, or artifact.
- **Overall Audit Status:** **`PASS WITH WARNING`**

> [!IMPORTANT]
> **Summary Verdict:** All **three independent ML pipelines** load cleanly, match their verified SHA-256 hashes, and are compatible with the installed Python/Streamlit stack (`streamlit 1.58.0`, `sklearn 1.9.0`, `xgboost 3.4.1`). The **`PASS WITH WARNING`** status reflects **four concrete integration caveats** that must be handled before or during Streamlit app construction — most notably that **no single all-709-engine unified Isolation Forest deployment bundle exists yet** on disk.

---

## 1. Executive Summary & Readiness Matrix

| Pipeline | Selected Final Approach | Dataset Selector Needed? | Self-Contained Bundle? | Feature Count & Schema | Output Format & Meaning | Streamlit Readiness |
|---|---|---|---|---|---|---|
| **1. Classification** | **Unified Branch B `XGBClassifier`** (`v1.0.0`, trained on all `709` engines / `160,359` rows) | **No** (single model for `FD001–FD004`) | **Yes** (`dict` bundle with scaler, `KMeans(6)`, regime params, schema, threshold) | `72` features (`14` common sensors, causal) | Probability `p(failure_within_30)` + binary alert at frozen threshold `0.7350` | **READY** |
| **2. Anomaly Detection** | **Unified Isolation Forest** (`Strategy_B_FullTrain`, Branch B; **NOT** individual `FD001–FD004` detectors) | **Depends on bundle choice** (No for Protocol A `567`-eng bundle; Yes for `LODO_{ds}` bundles) | **Yes** (every Protocol A / Protocol B / Method C `.joblib` embeds `branch_b_prep` + `feature_pipeline` + `detector` + `thresholds`) | `28` features (`14` sensors + `14` causal `_rmean10`) | Anomaly score `-score_samples(X)` (higher = more anomalous; **NOT** failure probability) + empirical `p99`/`p995` flag | **READY WITH ARCHITECTURAL DECISION** *(no single 709-eng unified bundle)* |
| **3. RUL Prediction** | **Dataset-Specific `XGBRegressor`** (`FD001`, `FD002`, `FD003`, `FD004`; `RUL_capped = 125`) | **Yes** (mandatory: `FD001–FD004` differ in preprocessing & feature count) | **Partial** (`FD001` self-contained; `FD002`, `FD003`, `FD004` require external files) | `72` (`FD001`, `FD002`) / `82` (`FD003`, `FD004` incl. `s6, s10`) | Predicted operating cycles remaining (recommend clipping `[0, 125]` for display) | **READY WITH EXTERNAL WIRING** |

---

## 2. Environment & Raw Dataset Audit

### 2.1 Verified Python Runtime (`C:\Users\tagor\anaconda3\python.exe`)
All required ML, serialization, and Streamlit packages are installed and importable:

| Package | Installed Version | Role |
|---|---|---|
| `python` | `3.14.6` | Runtime interpreter |
| `streamlit` | `1.58.0` | Web UI framework |
| `plotly` | `6.7.0` | Interactive degradation/score charts |
| `altair` | `6.0.0` | Declarative charts (bundled with Streamlit) |
| `matplotlib` / `seaborn` | `3.11.0` / `0.13.2` | Optional static plotting |
| `scikit-learn` | `1.9.0` | `StandardScaler`, `KMeans`, `SimpleImputer`, `IsolationForest`, `Pipeline` |
| `xgboost` | `3.4.1` | `XGBClassifier` / `XGBRegressor` |
| `joblib` | `1.5.3` | Model/artifact deserialization |
| `pandas` / `numpy` / `scipy` | `3.0.3` / `2.4.6` / `1.18.0` | Data wrangling & numerical operations |

### 2.2 Raw NASA File Location Warning
- **Verified Fact:** `Dataset/CMaps/` **does NOT exist** (`Dataset/CMaps exists: False`).
- All **13 raw NASA files** (`train_FD001.txt`–`train_FD004.txt`, `test_FD001.txt`–`test_FD004.txt`, `RUL_FD001.txt`–`RUL_FD004.txt`, `readme.txt`) sit directly at the **project root**.
- **Integration Requirement:** The Streamlit app's data loader must read from the project root (with optional fallback check for `Dataset/CMaps/` if the user reorganizes later). Never hardcode `Dataset/CMaps/`.

---

## 3. Pipeline 1 — Machine Failure Prediction (Classification)

- **Status:** **`READY`** *(minor calibration warning inherited from verification report `PASS WITH WARNING`, `14/1/0`)*
- **Source of Selection Proof:** `Results/Final_Unified_Classification_Verification_Report.md` and `Notebooks/29_Final_Unified_Classification_Model.ipynb`. The unified model outperformed every individual in-domain classifier (`FD001–FD004`) on both cycle-level and final-cycle F1/PR-AUC (`FD001` FC F1 `1.0000`, `FD002` `0.9839`, `FD003` `0.9500`, `FD004` `0.9174`).
- **Final Model Bundle (Self-Contained):**
  - Path: `Models/Unified_Classification/unified_cmapss_cls_deployment_bundle.joblib` (`996,553` B)
  - SHA-256: `24a25ed6bee9e5ea7313b0dcf4a177973acf7cbb47acc34fc25cc76cbf721774` *(matches verification report)*
  - `model_name`: `Unified NASA C-MAPSS Failure Predictor (Branch B XGBoost)` | `model_version`: `1.0.0`
- **Internal Bundle Keys (Verified):**
  `model_name`, `model_version`, `created_utc`, `target`, `model` (`XGBClassifier`), `operating_setting_scaler` (`StandardScaler`, `n_samples_seen_ = 160,359`), `operating_regime_kmeans` (`KMeans(n_clusters=6, n_init=20, random_state=42)`), `regime_normalisation_params` (`14` sensors, UK spelling), `common_sensors_14`, `feature_names` (`72`), `n_features` (`72`), `hyperparameters`, `frozen_threshold` (`0.735`), `threshold_criterion`, `recall_constraint_met`, `preprocessing_config`, `training_datasets_metadata`, `oof_metrics`.
- **Hyperparameters:** `n_estimators=200`, `max_depth=4`, `learning_rate=0.1`, `subsample=0.8`, `colsample_bytree=0.8`, `min_child_weight=1`, `scale_pos_weight=6.296009827562673`, `tree_method='hist'`, `random_state=42`.
- **Exact Preprocessing & Feature Engineering (`preprocessing_config` verified):**
  1. Sort engine rows chronologically by `time_cycles`.
  2. Compute **`hpc_temp_rise = s3 - s2` from RAW physical sensors BEFORE regime z-score normalisation**.
  3. Transform `['setting_1', 'setting_2', 'setting_3']` using `bundle["operating_setting_scaler"]` and assign regime via `bundle["operating_regime_kmeans"].predict(...)`.
  4. Apply per-regime z-score normalisation `(x - mean[r]) / std[r]` to the `14` common sensors (`s2, s3, s4, s7, s8, s9, s11, s12, s13, s14, s15, s17, s20, s21`) using `bundle["regime_normalisation_params"]`.
  5. Compute causal per-engine features:
     - `*_rmean10`: `rolling(10, min_periods=1).mean()`
     - `*_rstd10`: `rolling(10, min_periods=2).std().fillna(0.0)`
     - `*_slope20`: causal rolling OLS slope over window `20`, `min_periods=5` (`fillna(0.0)`)
     - `*_dbase`: `*_rmean10 - baseline_mean`, where `baseline_mean` is the mean of the first `10` cycles (per engine, causal).
  6. Order exact **`72` features**:
     `['time_cycles'] + SENSORS_14 + ['hpc_temp_rise'] + [f'{s}_rmean10'] + [f'{s}_rstd10'] + [f'{s}_slope20'] + [f'{s}_dbase']`.
  7. Never include `unit`, `dataset_id`, `RUL`, or target columns.
- **Frozen Threshold & Output:** `probability = model.predict_proba(X)[:, 1]`, `alert = (probability >= 0.735)`.
- **Known Caveat:** Threshold `0.7350` was selected on `4/5`-fold `GroupKFold` OOF predictions (`~567` engines) and transferred to the final `709`-engine refit; minor probability calibration shift is possible.
- **Do NOT Use:** Individual classifiers in `Models/Classification/best_fd001_classifier_pipeline.joblib`, `Models/Classification/fd002_final_selected_pipeline.joblib`, `Results/FD003/Classification/fd003_best_classifier_bundle.joblib`, or `Results/FD004/Classification/Models/FD004_final_selected_model_bundle.joblib`.

---

## 4. Pipeline 2 — Unsupervised Anomaly Detection (Unified Isolation Forest)

- **Status:** **`PASS WITH WARNING` — KEY ARCHITECTURAL GAP IDENTIFIED**
- **Selected Algorithm:** **Unified Isolation Forest** (`n_estimators=200`, `contamination='auto'`, `random_state=42`), **`Strategy_B_FullTrain`**, Branch B, exact **`28` common features**.
- **Benchmark Proof (Official NASA Test Sets):** Isolation Forest beat both `LOF_k35` (`Models/Unified_LOF/`) and `One-Class SVM` (`Models/Unified_OCSVM/`) on official test PR-AUC, ROC-AUC, F1, balanced accuracy, lowest false-alarm rate, and useful early-warning counts (Category A: `10–30` cycles before failure).
- **Strict Exclusion:** Individual dataset anomaly detectors (`Models/Anomaly_Detection/FD001/`, `Models/Anomaly_Detection/fd002_best_anomaly_detector_bundle.joblib`, `Results/FD003/Anomaly_Detection/`, `Results/FD004/Anomaly_Detection/`) **MUST NOT** be selected for the unified Streamlit pipeline.

### 4.1 Critical Gap: No Single All-`709`-Engine Unified Isolation Forest Bundle Exists
Across all **`70`** anomaly/unified `.joblib` files discovered on disk, **there is NO single deployment bundle trained on all `709` training engines** (unlike Classification's `unified_cmapss_cls_deployment_bundle.joblib`).

Three valid, already-frozen unified Isolation Forest options exist on disk — each self-contained with its own `branch_b_prep`, `feature_pipeline`, `detector`, `feature_names` (`28`), and frozen `thresholds`:

| Option | Path(s) | Training Coverage | Official Test Evaluated? | Threshold Keys & Values | Dict-Key Notes |
|---|---|---|---|---|---|
| **A. Protocol A (Single All-4-Dataset Bundle)** | `Results/Unified_Anomaly_Protocol_A/Models/Strategy_B_FullTrain__Isolation_Forest.joblib` (`2,720,707` B) | **`567` engines** across **all 4 datasets** (`127,864` prep rows, `17,010` healthy-ref rows) | **No** (validated on `142` unseen engines only) | `train_p99_oof = 0.60306`<br>`train_p995_oof = 0.61909`<br>`val_opt_f1 = 0.58411` | `branch_b_prep` has `op_scaler`, `op_kmeans`, `reg_params`, plus metadata |
| **B. Protocol B LODO (4 Bundles)** | `Models/Anomaly_Detection/Protocol_B/LODO_FD00{1..4}__Strategy_B_FullTrain__Isolation_Forest.joblib` | `3` datasets each (`359–487` `inner_tr` eng) | **Yes** (zero-shot `LODO_{ds} → test_{ds}.txt`) | `train_p99_oof` (`0.59066–0.61360`)<br>`train_p995_oof` (`0.60713–0.62927`)<br>`val_opt_f1` (`0.57636–0.61256`) | Same `branch_b_prep` & `thresholds` schema as Option A |
| **C. Method C Independent Calibration (4 Bundles)** | `Models/Anomaly_Detection/Protocol_B_Calibration_Audit/LODO_FD00{1..4}__MethodC_IndepCal__Isolation_Forest.joblib` | `3` datasets each (`287–389` `fit_eng` + `72–98` `cal_eng`) | **Yes** (zero-shot `LODO_{ds} → test_{ds}.txt`) | `cal_p99` (`0.58884–0.61372`)<br>`cal_p995` (`0.60517–0.62076`)<br>+ conformal thresholds | `branch_b_prep` has only `['op_scaler', 'op_kmeans', 'reg_params']` |

- **Recommendation for Streamlit Integration:**
  - **Immediate demo (zero retraining):** Use **Option A** (`Strategy_B_FullTrain__Isolation_Forest.joblib`) when you want a **single dataset-agnostic model** covering all 4 operating/fault families (explicitly label in UI: *"567-engine Protocol A unified model; not evaluated on official NASA test sets"*), **OR** offer a clearly labeled **"Zero-Shot LODO Benchmark Mode"** using **Option C** (`MethodC_IndepCal`) when viewing `FD001–FD004` official test engines (matching `Results/Official_NASA_Anomaly_Detection_Test_Evaluation_Report.md`, with non-pooled independent healthy calibration).
  - **Long-term clean parity with Classification (separate future task — NOT executed here):** Train and verify a single `709`-engine unified Isolation Forest deployment bundle with frozen calibration threshold if you want one final production bundle for arbitrary unseen inputs.

### 4.2 Exact Verified Schema, Preprocessing & Scoring
- **Exact `28` features (verified identical across Protocol A, Protocol B, and Method C):**
  - `14` regime-normalised sensors: `s2, s3, s4, s7, s8, s9, s11, s12, s13, s14, s15, s17, s20, s21`
  - `14` causal rolling means (`window=10, min_periods=1`): `s2_rmean10, s3_rmean10, s4_rmean10, s7_rmean10, s8_rmean10, s9_rmean10, s11_rmean10, s12_rmean10, s13_rmean10, s14_rmean10, s15_rmean10, s17_rmean10, s20_rmean10, s21_rmean10`
- **Inference Steps:**
  1. Sort engine rows by `time_cycles`.
  2. Transform `['setting_1', 'setting_2', 'setting_3']` with `bundle["branch_b_prep"]["op_scaler"]` and assign regime via `bundle["branch_b_prep"]["op_kmeans"].predict(...)`.
  3. Z-score the `14` sensors using `bundle["branch_b_prep"]["reg_params"]`.
  4. Compute causal `*_rmean10` per engine (`window=10, min_periods=1`).
  5. Transform the exact `28`-column matrix with `bundle["feature_pipeline"]` (`SimpleImputer(median) -> StandardScaler`).
  6. Compute score: **`anomaly_score = -bundle["detector"].score_samples(X_scaled)`** (higher = more anomalous).
  7. Compare against the **matching bundle's own** frozen threshold (never mix thresholds across bundles!).
- **Mandatory Scientific Caveats (Display in UI):**
  - Anomaly scores represent statistical deviation from the experimental `cycles 1..30` healthy-reference assumption — **NOT** calibrated failure probabilities.
  - `RUL <= 30` is a **proxy evaluation label**, not certified anomaly ground truth.
  - `p99`/`p995` are **empirical** thresholds, not formal `1%`/`0.5%` false-alarm guarantees.
  - Audit Check 7 in `Results/Protocol_B_Threshold_Calibration_Audit_Report.md` remains honestly `WARNING` because scikit-learn's `IsolationForest` does not persist training row IDs.

---

## 5. Pipeline 3 — Remaining Useful Life (RUL) Prediction

- **Status:** **`READY WITH EXTERNAL PREPROCESSING WIRING`**
- **Target & Output Convention:** All four models predict **`RUL_capped`** (`cap = 125` operating cycles). Raw predictions can slightly exceed `[0, 125]`; clip to `[0, 125]` for Streamlit display (with optional raw-vs-clipped caption).
- **NASA PHM08 Scoring Convention (Consistent Across All 4 Datasets):** `d = pred - true; exp(-d/13) - 1 if d < 0 else exp(d/10) - 1` (overestimating RUL / late warning incurs the heavier penalty).
- **Important:** Do **NOT** pass anomaly scores into RUL models — keep Pipeline 3 strictly independent.

### 5.1 Dataset-Specific Artifact Map (All 4 Verified)

| Dataset | Model File & Object Type | Preprocessing Branch & External Files Required | Feature Count & Schema Notes | Key Test FC Metrics (`RUL_capped=125`) |
|---|---|---|---|---|
| **FD001** | `Models/RUL_Prediction/FD001/fd001_final_rul_pipeline.joblib` (`dict` bundle; `pipeline` = `SimpleImputer -> XGBRegressor`) | **Raw single-condition** (NO regime norm). **Self-contained** (`model_features` embedded). Optional ref: `Models/RUL_Prediction/FD001/model_config.json`. | **`72`** features — **exact match** to Unified CLS feature list & order. | RMSE `10.2016`, MAE `7.5480`, R² `0.9352`, NASA `153.8` |
| **FD002** | `Models/RUL_Prediction/FD002/fd002_final_rul_pipeline.joblib` (bare sklearn `Pipeline`: `SimpleImputer -> XGBRegressor`) | **Branch B** (6-regime z-score). **External required:**<br>• `Dataset/Processed/FD002/artifacts/operating_setting_scaler.joblib` (`n=43,464`)<br>• `Dataset/Processed/FD002/artifacts/operating_regime_kmeans.joblib` (`KMeans(6, n_init=20, rs=42)`)<br>• `Dataset/Processed/FD002/artifacts/preprocessing_config.json` (key: **`"regime_normalization_params"`** — US spelling!) | **`72`** features — **exact match** to Unified CLS & FD001 (`feature_names_in_` present on pipeline). `hpc_temp_rise` = raw `s3 - s2` **BEFORE** z-score! | RMSE `11.1249`, MAE `7.5615`, R² `0.9329`, NASA `624.8` |
| **FD003** | `Results/FD003/RUL/Models/fd003_best_rul_pipeline.joblib` (bare sklearn `Pipeline`: `SimpleImputer -> XGBRegressor`) | **Raw single-condition** (NO regime norm). **External required:**<br>• `Results/FD003/RUL/Models/rul_feature_schema.json` (key: `"model_features"` — **mandatory** because `pipeline.feature_names_in_` is missing, `len=0`!)<br>⚠️ **Do NOT apply** `fd003_rul_preprocessing_pipeline.joblib` (contains `StandardScaler` for linear baselines, NOT XGBoost!). | **`82`** features (`16` sensors incl. **`s6, s10`** + causal `_rmean10`, `_rstd10`, `_slope20`, `_dbase`). | RMSE `10.4808`, MAE `7.3328`, R² `0.9284`, NASA `211.10` *(raw)* |
| **FD004** | `Results/FD004/RUL/Models/FD004_final_selected_rul_bundle.joblib` (`dict` bundle; `model` = **bare `XGBRegressor`**, NO `SimpleImputer`!) | **Branch B** (6-regime z-score). **External required:**<br>• `Results/FD004/Preprocessing/Common/operating_setting_scaler.joblib` (`n=49,294`)<br>• `Results/FD004/Preprocessing/Common/operating_regime_kmeans.joblib` (`KMeans(6, n_init=20, rs=42)`)<br>• `Results/FD004/Preprocessing/Common/regime_normalisation_params.json` (top-level dict — UK spelling!) | **`82`** features — **exact match** to FD003 feature list & order. `hpc_temp_rise` = raw `s3 - s2` **BEFORE** z-score! | RMSE `11.3941`, MAE `7.4865`, R² `0.9297`, NASA `669.44` |

### 5.2 Key Subtle Schema & Naming Pitfalls Found
1. **72f vs 82f difference (verified exact):** The 10 extra features in `FD003` and `FD004` are strictly `s6, s10, s6_rmean10, s10_rmean10, s6_rstd10, s10_rstd10, s6_slope20, s10_slope20, s6_dbase, s10_dbase`.
2. **Spelling inconsistency in regime stats keys/filenames (verified exact):**
   - Unified CLS bundle: key `regime_normalisation_params` (UK `s`).
   - FD002 `preprocessing_config.json`: key `regime_normalization_params` (US `z`).
   - FD004 `regime_normalisation_params.json`: standalone top-level dict (UK `s`).
   - Unified IF bundles: nested key `branch_b_prep["reg_params"]`.
3. **Missing `feature_names_in_` on FD003 RUL pipeline:** Enforce explicit DataFrame column ordering from `rul_feature_schema.json` before calling `.predict()`.
4. **No `SimpleImputer` inside FD004 RUL bundle:** Validate zero `NaN`/`Inf` in the constructed 82-feature frame before calling `bundle["model"].predict()`.
5. **`hpc_temp_rise` physical ordering (verified from NB 29, NB 04, NB 20, NB 12):** Always compute `s3 - s2` on the **original physical readings** *before* applying regime z-score normalisation (for Branch B pipelines).
6. **New engine inference requirement:** Rolling features (`rmean10`, `rstd10`, `slope20`, `dbase`) require the engine's **historical cycle sequence**, not a single isolated sensor row. With `< 5` cycles, `slope20` defaults to `0.0` (`min_periods=5`); with `1` cycle, `rstd10` defaults to `0.0` (`min_periods=2`). For uploaded CSVs, require columns `unit, time_cycles, setting_1..3, s1..s21` sorted ascending by `time_cycles`.

---

## 6. Complete SHA-256 Verification Table

| Pipeline | Artifact Path (relative to project root) | Size (Bytes) | Verified SHA-256 | Matches Report? |
|---|---|---:|---|---|
| **Cls (Unified)** | `Models/Unified_Classification/unified_cmapss_cls_deployment_bundle.joblib` | `996,553` | `24a25ed6bee9e5ea7313b0dcf4a177973acf7cbb47acc34fc25cc76cbf721774` | **Yes** |
| **Anom (Prot A)** | `Results/Unified_Anomaly_Protocol_A/Models/Strategy_B_FullTrain__Isolation_Forest.joblib` | `2,720,707` | `ff9c221cbaa8f43c493456070c0f5504ddbdfb5a381c3eb6c0e1584179b5c498` | Verified on disk |
| **Anom (PB FD001)** | `Models/Anomaly_Detection/Protocol_B/LODO_FD001__Strategy_B_FullTrain__Isolation_Forest.joblib` | `2,646,289` | `1abaccd98a631d2c9d8c2c885f14a107ee32e4295ce23cfdbda260131a0deaa5` | **Yes** |
| **Anom (PB FD002)** | `Models/Anomaly_Detection/Protocol_B/LODO_FD002__Strategy_B_FullTrain__Isolation_Forest.joblib` | `2,584,369` | `f8c2ad443ebd1ed8371b41bf622a76812d071a1f3160ce8e6779e8061ca0f450` | **Yes** |
| **Anom (PB FD003)** | `Models/Anomaly_Detection/Protocol_B/LODO_FD003__Strategy_B_FullTrain__Isolation_Forest.joblib` | `2,713,937` | `55fb2bb111f681e773695d921b4c8d5799ba785d75320c98c4a17e7176408c86` | **Yes** |
| **Anom (PB FD004)** | `Models/Anomaly_Detection/Protocol_B/LODO_FD004__Strategy_B_FullTrain__Isolation_Forest.joblib` | `2,526,929` | `0b6b1b97038025a253462927e0efcf0a1afe1180a90ac40456a8c16fc40d034d` | **Yes** |
| **Anom (MC FD001)** | `Models/Anomaly_Detection/Protocol_B_Calibration_Audit/LODO_FD001__MethodC_IndepCal__Isolation_Forest.joblib` | `2,548,707` | `d004b9038113b899c7d7d80ec3e4b4e99e5315b36fd81999cc098359ab7c3b3e` | **Yes** |
| **Anom (MC FD002)** | `Models/Anomaly_Detection/Protocol_B_Calibration_Audit/LODO_FD002__MethodC_IndepCal__Isolation_Forest.joblib` | `2,526,691` | `32640fd09b2b76ef8876becb370ca5e551f403768a6afad8560cdc333b78e352` | **Yes** |
| **Anom (MC FD003)** | `Models/Anomaly_Detection/Protocol_B_Calibration_Audit/LODO_FD003__MethodC_IndepCal__Isolation_Forest.joblib` | `2,552,499` | `9054bac2f55ac03fbde1cba4244f002a1bb88cb64700d9dba6056b25d00b16d0` | **Yes** |
| **Anom (MC FD004)** | `Models/Anomaly_Detection/Protocol_B_Calibration_Audit/LODO_FD004__MethodC_IndepCal__Isolation_Forest.joblib` | `2,444,723` | `679136612257632fc99d50d557d1a7715b8d80e924202851c88516d439401ae6` | **Yes** |
| **RUL (FD001)** | `Models/RUL_Prediction/FD001/fd001_final_rul_pipeline.joblib` | `437,948` | `cfadf0b44c3ce474f1da2460084e83bd2ae110f1f7cfc90b36e253d8098f3ec9` | **Yes** |
| **RUL (FD002)** | `Models/RUL_Prediction/FD002/fd002_final_rul_pipeline.joblib` | `440,300` | `b239a771ec26c29d0268f4591a18f66a887fd2648c472ba4069faafe1a2620bc` | **Yes** |
| **RUL (FD002 Prep)** | `Dataset/Processed/FD002/artifacts/operating_setting_scaler.joblib` | — | `502fe13ae58c6a356bbe4f01ec284dfb7385fa786c09be602e7664b368fbdb26` | Verified on disk |
| **RUL (FD002 Prep)** | `Dataset/Processed/FD002/artifacts/operating_regime_kmeans.joblib` | — | `76d51116ed2b2d222efc0b14e3b497a257acf5aded5d2f9501094d2333fb0137` | Verified on disk |
| **RUL (FD002 Prep)** | `Dataset/Processed/FD002/artifacts/preprocessing_config.json` | — | `a5bee928086c349c93b086701ea320f933ca92d9671635aa6b8a61626893737c` | Verified on disk |
| **RUL (FD003)** | `Results/FD003/RUL/Models/fd003_best_rul_pipeline.joblib` | `1,615,301` | `45168a9431ca18b9a08bfb3d705c36e4728a3c632215fad1f1b0c1e5fc52bb61` | **Yes** |
| **RUL (FD004)** | `Results/FD004/RUL/Models/FD004_final_selected_rul_bundle.joblib` | `833,389` | `e471efa94a31ee51e93738c4034bdad021e2e4512eecbd21da701beb1e3611bd` | **Yes** |
| **RUL (FD004 Prep)** | `Results/FD004/Preprocessing/Common/operating_setting_scaler.joblib` | — | `b8451894908c06b3f5fb4e5c147b581da7f82a45f652feb896cd492ce52ef292` | Verified on disk |
| **RUL (FD004 Prep)** | `Results/FD004/Preprocessing/Common/operating_regime_kmeans.joblib` | — | `ec9108ecdac1dcc848edcd4b7d6e32ed41e21a4548c923b14d16afd27703d6e8` | Verified on disk |
| **RUL (FD004 Prep)** | `Results/FD004/Preprocessing/Common/regime_normalisation_params.json` | — | `cadbd9f69c355a41ea0d5b2114e565867604c87ceff9026d7acd029d2f5fb2c1` | Verified on disk |

*(Zero individual anomaly bundles or benchmark LOF/OCSVM bundles are listed as deployment targets above.)*

---

## 7. Recommended Clean Python Module Structure for Streamlit

Keep the **three ML pipelines strictly independent** — never feed anomaly scores into RUL or classification models, and never alter frozen feature schemas or thresholds:

```text
app/
├── streamlit_app.py              # UI layout, navigation, engine selector/CSV upload, Plotly charts
└── pipelines/
    ├── __init__.py
    ├── config.py                 # Exact verified artifact paths, SHA-256 checks, raw NASA root fallback
    ├── common_features.py        # Pure read-only causal helpers (regime z-score, hpc_temp_rise raw,
    │                             #   rmean10, rstd10, slope20 [min_periods=5], dbase [cycles 1..10])
    ├── classification.py         # Unified 72f Branch B XGBoost loader & predict_failure_prob()
    ├── anomaly.py                # Unified 28f Branch B Isolation Forest loader & score_anomalies()
    │                             #   (explicit mode selector: Protocol A vs Method C LODO)
    └── rul.py                    # FD001–FD004 XGBoost router & predict_rul()
                                  #   (raw vs Branch B, 72f vs 82f, schema loading, [0,125] clipping)
```

### Guardrails for `app/pipelines/`
1. Use `@st.cache_resource` per loader so `.joblib` artifacts load once per session (no refitting).
2. Add optional startup SHA-256 verification against Section 6.
3. Validate required input columns (`unit, time_cycles, setting_1..3, s1..s21`), sort by `(unit, time_cycles)`, reject non-positive cycles or missing required sensors, and enforce exact feature column order before `.predict()`.
4. Never call `.fit()`, `.fit_transform()`, or `.fit_predict()` anywhere inside `app/`.
5. Display clear UI disclaimers distinguishing: (a) failure **probability** (Classification), (b) statistical **deviation score** (Anomaly Detection, NOT failure probability), and (c) **capped remaining cycles** (`[0, 125]`, RUL Prediction).

---

## 8. Open Decisions Before Building the Streamlit App

1. **Unified Anomaly Detection bundle choice:**
   - Use **Protocol A** (`567`-engine single model across all 4 datasets, not tested on official NASA test sets), **OR**
   - Use **Method C LODO** (`4` dataset-mapped zero-shot bundles matching the official NASA test report), **OR**
   - Train a new verified **`709`-engine unified Isolation Forest deployment bundle** in a *separate* notebook first for clean parity with Classification.
2. **Dataset folder convention:** Keep reading raw `.txt` files from the project root (no files moved).

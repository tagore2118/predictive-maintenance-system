# NASA C-MAPSS — Multi-Dataset LODO Classification Verification Report (Audit-Corrected)

- **Overall Status:** **`PASS WITH WARNING`** (`10` PASS, `2` WARNING, `0` FAIL / `12` total)
- **Audit Scope:** Read-only code, fitted-object, SHA-256, and saved-prediction audit (zero retraining, zero tuning, zero refitting, zero metric/prediction changes).
- **Updated UTC:** `2026-12-26`

> **Why `PASS WITH WARNING` instead of `PASS`:**
> 1. **Per-call runtime fit-log limitation (Check 3):** `lodo_fit_audit_log.csv` recorded `16` *stage-level summary* entries rather than all `256` individual `.fit()` calls (`24` preprocessing sub-ops + `32` screening fits + `200` CV/final model fits, plus `96` inner LR pipeline transformer fits). Static code inspection and fitted-object row counts confirm zero held-out exposure, but per-call historical engine-ID fit logs do not exist.
> 2. **CV-only preprocessing scope (Check 4):** Within each 3-dataset training pool, `op_scaler`, `KMeans(6)`, and within-regime z-score parameters were fitted on all training engines of that pool *before* `GroupKFold(3)` (mild CV-only optimism possible; **zero** validation-engine or held-out-dataset leakage).

---

## 1. Corrected Engine-Wise Validation Split Description
The prior report inaccurately labelled the split `"Stratified GroupShuffleSplit(0.20, 42)"`. Inspecting `Notebooks/27_Multi_Dataset_LODO_Classification.ipynb` (Cell 3, line 132) confirms the actual implementation is:

- **Per-source-dataset `GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)`**, grouped by globally unique engine ID **`global_unit = f"{dataset}_u{unit}"`**, executed independently inside each of the `3` source datasets and then concatenated.
- **No class stratification** (`StratifiedGroupKFold` was **not** used). Applying `GroupShuffleSplit` per dataset ensured each source dataset contributed ~80%/20% of its engines to train/validation and kept class rates closely aligned (`|Δ| ≤ 0.46%`). *Class-level stratification via `StratifiedGroupKFold` is noted as a possible future improvement.*

| Experiment | Train Datasets | Train Engines (Rows) | Train Pos (`%`) | Val Engines (Rows) | Val Pos (`%`) | Engine Overlap | Held-Out Present? |
|---|---|---:|---:|---:|---:|---:|---:|
| **LODO_FD001** | `FD002+FD003+FD004` | `487` (`111,272`) | `15,097` (`13.57%`) | `122` (`28,456`) | `3,782` (`13.29%`) | `0` | `False` |
| **LODO_FD002** | `FD001+FD003+FD004` | `359` (`84,614`) | `11,129` (`13.15%`) | `90` (`21,986`) | `2,790` (`12.69%`) | `0` | `False` |
| **LODO_FD003** | `FD001+FD002+FD004` | `487` (`108,121`) | `15,097` (`13.96%`) | `122` (`27,518`) | `3,782` (`13.74%`) | `0` | `False` |
| **LODO_FD004** | `FD001+FD002+FD003` | `368` (`79,585`) | `11,408` (`14.33%`) | `92` (`19,525`) | `2,852` (`14.61%`) | `0` | `False` |

---

## 2. Strengthened Fit-Operation Audit (Read-Only Code & Fitted-Object Trace)
The original report cited `"16 audited fit operations"`. Actually, `lodo_fit_audit_log.csv` contains **`16` summary entries** (`4` per LODO: `BranchB_prep_14s`, `BranchB_prep_16s`, `Models_BrA_*`, `Models_BrB_*`). A complete line-by-line audit of every `.fit()` call in `Notebooks/27_Multi_Dataset_LODO_Classification.ipynb` accounts for **`256` total fit operations** across the `4` LODO experiments:

| Category | Operation | Type | Count / LODO | Total (`×4`) | Scope (Datasets & Engines) | Held-Out Excluded? | Logged Individually? |
|---|---|---|---:|---:|---|---|---|
| Preprocessing | `StandardScaler.fit(train_df[SETTING_COLS])` | Prep | `2` (`14s, 16s`) | `8` | 3 source train splits (`487/359/487/368` eng) | **YES** (`n_samples_seen_` exact!) | Summarised (8 rows) |
| Preprocessing | `KMeans(6, n_init=20, 42).fit(X_op)` | Prep | `2` (`14s, 16s`) | `8` | 3 source train splits (`487/359/487/368` eng) | **YES** (`len(labels_)` exact!) | Summarised (8 rows) |
| Preprocessing | Within-regime z-score means/stds (`groupby`) | Prep | `2` (`14s, 16s`) | `8` | 3 source train splits (`487/359/487/368` eng) | **YES** (`assert` before fit) | Summarised (8 rows) |
| Feature selection | Fixed schemas (`72` common / `82` extended) | N/A | `0` | `0` | Pre-defined fixed sensor lists | **YES** | N/A (stateless) |
| Screening fits | `LR` + `XGB` × `4` configs (`BrA/B × 72/82`) | Model | `8` | `32` | 3 source train splits (`Xtr, ytr`) | **YES** (static code check) | **NO** (unlogged) |
| CV + Final LR | `3 C × 3 folds + 1 full` × `2` branches | Model | `20` | `80` | Train fold / full train split (`GroupKFold(3)`) | **YES** (static code check) | Summarised |
| Final RF | `RandomForestClassifier.fit` × `2` branches | Model | `2` | `8` | 3 source train splits (`Xtr, ytr`) | **YES** (static code check) | Summarised |
| Final GB | `GradientBoostingClassifier.fit` × `2` branches | Model | `2` | `8` | 3 source train splits (`Xtr, ytr`) | **YES** (static code check) | Summarised |
| CV + Final XGB | `4 cfgs × 3 folds + 1 full` × `2` branches | Model | `26` | `104` | Train fold / full train split (`GroupKFold(3)`) | **YES** (static code check) | Summarised |
| **Grand Total** | **All preprocessing + model `.fit()` calls** | — | **`64`** | **`256`** | **Strictly 3 source train splits** | **YES (0 leakage found)** | **Partial (`16` summaries)** |

*(Inside each `Logistic Regression` `Pipeline`, `SimpleImputer` and `StandardScaler` were fitted strictly on that call's training fold/split — `96` inner transformer fits across screening + CV + final, zero leakage.)*

### Evidence Confirming Held-Out Exclusion
1. **Static code assertions:** `assert held_out not in set(train_df["dataset"].unique())`, `assert held_out not in set(tr_raw["dataset"]) and held_out not in set(va_raw["dataset"])`, and `assert len(set(tr_raw["global_unit"]) & set(va_raw["global_unit"])) == 0` guard every fit; `RAW_TEST[held_out]` is only loaded **after** `joblib.dump()` and `freeze_ts`.
2. **Direct fitted-object verification (all `4` saved `.joblib` bundles):**
   - `LODO_FD001`: `op_scaler.n_samples_seen_ = 111,272`, `len(op_kmeans.labels_) = 111,272` (`== FD002+3+4` train rows)
   - `LODO_FD002`: `op_scaler.n_samples_seen_ = 84,614`, `len(op_kmeans.labels_) = 84,614` (`== FD001+3+4` train rows)
   - `LODO_FD003`: `op_scaler.n_samples_seen_ = 108,121`, `len(op_kmeans.labels_) = 108,121` (`== FD001+2+4` train rows)
   - `LODO_FD004`: `op_scaler.n_samples_seen_ = 79,585`, `len(op_kmeans.labels_) = 79,585` (`== FD001+2+3` train rows)
3. **Audit Limitation:** Individual runtime fit-event logs (per-call engine ID lists) were not persisted for the `32` screening fits or `200` CV/final model fits. No models were retrained solely to manufacture retrospective logs.

---

## 3. Verification of Existing LODO Results (100% Unchanged)
All `4` saved bundles, SHA-256 hashes, feature schemas, thresholds, confusion matrices, and metrics were independently recomputed from the saved prediction CSVs (`max_metric_diff = 1.110e-16` across all `4` experiments, `cm_ok = True` on all `8` protocols).

| Held-Out | Train Datasets | Branch | Model | Feats | `thr*` | Bundle SHA-256 | HO Cyc F1 | HO Cyc PR-AUC | HO FC F1 | HO FC PR-AUC | HO FC CM | Recomputation Diff |
|---|---|---|---|---:|---:|---|---:|---:|---:|---:|---|---:|
| **FD001** | `FD002+FD003+FD004` | Branch_B | Logistic Regression | `72` | `0.810` | `b1d9c812fe321b0ee4b9df311c1da1e08ab2d9833136ba1f514045641d5a646a` | `0.8341` | `0.9373` | `0.9362` | `1.0000` | `75/0/3/22` | `1.110e-16` |
| **FD002** | `FD001+FD003+FD004` | Branch_B | XGBoost | `82` | `0.780` | `93a1f91c1df0a4ad81d45b44d90f82867c7c269d70c786051b0abd7e444e0d5e` | `0.8781` | `0.9601` | `0.9677` | `0.9981` | `195/3/1/60` | `1.110e-16` |
| **FD003** | `FD001+FD002+FD004` | Branch_B | XGBoost | `82` | `0.700` | `6c10c84610e5242ead6339190fd923d3cee136370ca480d0fe36a205f12aa32a` | `0.8955` | `0.9642` | `0.9500` | `0.9897` | `79/1/1/19` | `1.110e-16` |
| **FD004** | `FD001+FD002+FD003` | Branch_B | XGBoost | `72` | `0.700` | `21fa63c487e5f60ee6bdc4ac014be8c986ce3c0df19b4b4882b361eaf02e3393` | `0.8333` | `0.8681` | `0.9074` | `0.9739` | `189/6/4/49` | `1.110e-16` |

### Baseline Comparison (Unchanged)
| Held-Out | Mean 1-Src Off-Diag F1 | Best 1-Src Off-Diag F1 (Src) | **LODO F1** | In-Domain F1 | Δ vs Mean 1-Src | Δ vs Best 1-Src | Δ vs In-Domain |
|---|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | `0.9539` | `0.9796` (`FD002`) | `0.9362` | `0.9412` | `-0.0178` | `-0.0434` | `-0.0050` |
| **FD002** | `0.5358` | `0.9683` (`FD004`) | **`0.9677`** | `0.9760` | `+0.4319` | `-0.0005` | `-0.0083` |
| **FD003** | `0.6333` | `0.9000` (`FD004`) | **`0.9500`** | `0.9268` | `+0.3167` | `+0.0500` | `+0.0232` |
| **FD004** | `0.4287` | `0.7416` (`FD002`) | **`0.9074`** | `0.9009` | `+0.4787` | `+0.1658` | `+0.0065` |

---

## 4. Updated Verification Checklist (`10` PASS, `2` WARNING, `0` FAIL)
- **`[PASS]`** 1. All four LODO experiments completed — *`LODO_FD001..FD004` present & verified*
- **`[PASS]`** 2. Every dataset held out exactly once — *`FD001, FD002, FD003, FD004`*
- **`[WARNING]`** 3. Fit-operation audit completeness — *`16` stage summaries logged vs `256` actual `.fit()` calls (`24` prep + `32` screening + `200` CV/final). Static code & saved `n_samples_seen_` confirm zero held-out exposure, but per-call historical runtime fit logs were not emitted*
- **`[WARNING]`** 4. Preprocessing fit scope relative to CV folds — *`op_scaler`, `KMeans(6)`, and regime stats fitted on full 3-dataset training split prior to `GroupKFold(3)` (mild CV-only optimism possible; zero validation or held-out leakage)*
- **`[PASS]`** 5. No target leakage — *Zero `unit`/`global_unit`/`RUL`/`failure_within_30` columns in feature schemas*
- **`[PASS]`** 6. No future-cycle leakage — *Prior verified `causal_max_diff = 0.000e+00`*
- **`[PASS]`** 7. Engine-wise validation respected (corrected description) — *Per-source-dataset `GroupShuffleSplit(0.20, 42)` using `global_unit` (NOT stratified); `0` engine overlap verified*
- **`[PASS]`** 8. Feature schema identical within each experiment — *`feature_schema.json` matches bundle `feature_names` on all `4` bundles*
- **`[PASS]`** 9. Thresholds selected using validation only — *Frozen prior to held-out evaluation (`0.810 / 0.780 / 0.700 / 0.700`)*
- **`[PASS]`** 10. Held-out metrics verified unchanged from official RUL predictions — *`max_metric_diff = 1.110e-16`, `cm_ok = True` across all `8` protocols*
- **`[PASS]`** 11. Saved model bundles match original SHA-256 hashes — *All `4` LODO bundle hashes identical to original report*
- **`[PASS]`** 12. Original baseline artifacts unchanged — *`FD001/FD002/FD003/FD004` baseline model SHA-256 hashes identical (`6cbd7a55...`, `e2c82939...`, `3b742486...`, `51b9b561...`)*

---

## 5. Companion Read-Only Audit Artifacts
- `Results/LODO_Classification/Comparison/lodo_readonly_audit_correction.json`
- `Results/LODO_Classification/Comparison/lodo_split_class_distributions.csv`

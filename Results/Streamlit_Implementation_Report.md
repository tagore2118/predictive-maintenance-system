# Streamlit Dashboard Implementation Report — Phase 3

- **Project Root:** `C:\Users\tagor\ML\Predictive Maintenance System for Industrial Machinery`
- **Overall Status:** **`PASS`** *(zero exceptions, zero model modifications, full parity & UI tests passed)*
- **Local Launch Command:** `C:\Users\tagor\anaconda3\python.exe -m streamlit run app/streamlit_app.py`
- **Scope:** Application UI integrating the three independent, audited, SHA-256-verified ML inference pipelines from Phase 2. **No models retrained, no preprocessing or thresholds changed, no existing notebooks or results modified.**

---

## 1. Application Structure

### New Files Created (Phase 3)
| File | Purpose |
|---|---|
| `app/components/__init__.py` | Public UI component exports |
| `app/components/sidebar.py` | Navigation (`5` pages), dataset selector (`FD001–FD004`), Method C threshold toggle (`cal_p99`/`cal_p995`), sample-data/CSV upload input, multi-engine selector, strict cached parsing |
| `app/components/metrics.py` | Responsive bordered KPI cards (`st.metric` with sparklines) and Material Symbol status badges (`st.badge`) |
| `app/components/charts.py` | Theme-neutral dark/light-compatible Plotly charts (transparent backgrounds, readable gridlines, interactive hover) |
| `app/streamlit_app.py` | Main 5-page dashboard entrypoint with `@st.cache_resource` model loaders and user-friendly error handling |
| `requirements.txt` | Exact verified runtime package versions matching `C:\Users\tagor\anaconda3\python.exe` |
| `README.md` | Local setup, launch, verification commands, CSV contract, and scientific caveats |
| `tests/test_ui_app.py` | Automated `streamlit.testing.v1.AppTest` verification suite (separate from untouched `tests/test_inference.py`) |

### Existing Files Reused Untouched
- `app/__init__.py`, `app/pipelines/__init__.py`, `app/pipelines/config.py`, `app/pipelines/common_features.py`, `app/pipelines/classification.py`, `app/pipelines/anomaly.py`, `app/pipelines/rul.py`
- `tests/test_inference.py`
- All original notebooks, model bundles, external preprocessing artifacts, reports, and raw NASA files (`20/20` guarded SHA-256 hashes verified unchanged).

---

## 2. Features Implemented (5 Sidebar Pages)

1. **Dashboard Overview:**
   - Displays selected dataset, engine ID, total operating cycles, latest observed cycle.
   - Side-by-side Plotly health indicator gauges on **separate independent scales** (failure probability `%`, anomaly deviation score, predicted RUL cycles).
   - Three separate bordered prediction cards — explicitly separating anomaly deviation score from failure probability.
   - Interactive raw sensor history chart with `st.multiselect` sensor selector (`14` sensors for `FD001/FD002`, `16` sensors incl. `s6, s10` for `FD003/FD004`).
2. **Classification:**
   - Calls `predict_failure_probability(engine_df, bundle=...)` directly.
   - Displays failure probability (`%`), alert status badge, frozen threshold **`0.735`**, flagged cycle count, Plotly probability trend with threshold line, and expandable cycle-level table.
3. **Anomaly Detection:**
   - Calls `score_anomalies(engine_df, dataset_id, threshold_key, bundle=...)` directly.
   - Toggle between frozen **`cal_p99`** and **`cal_p995`** from the selected dataset's Method C LODO Isolation Forest bundle.
   - Prominent scientific warning: higher score = greater statistical deviation from cycles `1–30` healthy reference (**NOT** failure probability); `RUL <= 30` is a proxy evaluation label; empirical thresholds are not formal false-alarm guarantees.
   - Plotly anomaly score trend with threshold reference line and expandable cycle-level table.
4. **RUL Prediction:**
   - Calls `predict_rul(engine_df, dataset_id, bundle=...)` directly.
   - Displays raw predicted RUL, clipped predicted RUL (`[0, 125]` operating cycles), model cap (`125`), Plotly degradation trajectory with 30-cycle warning line and 125-cycle cap line, and expandable cycle-level table.
   - Explicitly notes that RUL estimates remaining operating cycles (not calendar days) and never uses anomaly scores as inputs.
5. **About Project:**
   - Read-only table of all deployed frozen model bundles, feature counts, branches, and methodological caveats.

---

## 3. Model Integration & Caching Details

- **Frozen loaders wrapped in `@st.cache_resource`:**
  - `get_classification_bundle()` → `load_classification_model(verify_hash=True)`
  - `get_anomaly_bundle(dataset_id)` → `load_anomaly_model(dataset_id, verify_hash=True)`
  - `get_rul_bundle(dataset_id)` → `load_rul_model(dataset_id, verify_hash=True)`
- **Data parsing wrapped in `@st.cache_data(max_entries=...)`:**
  - `load_sample_test_dataset(dataset_id)` (`max_entries=8`)
  - `parse_uploaded_csv(file_bytes)` (`max_entries=16`)
- **Per-engine prediction calls are NOT cached globally across engines/datasets**, preventing cross-engine or cross-dataset contamination.
- **No `.fit()`, `.fit_transform()`, or `.fit_predict()` calls exist anywhere in `app/`** (`12/12` files AST-verified).

---

## 4. Input Data Handling & Error Protection

- Supports both **Sample NASA test file** (`test_FD001.txt`–`test_FD004.txt` at project root) and **Upload CSV file**.
- Explicit dataset selector (`FD001`, `FD002`, `FD003`, `FD004`) explains that it selects the dataset-matched anomaly and RUL models.
- Validates: all 26 required columns, numeric conversion, zero `NaN`/`Inf`, positive integer `time_cycles`, integer `unit`, unique `(unit, time_cycles)`, non-empty file, headers-only CSV, and baseline cycles (`time_cycles <= 10`).
- Multi-engine CSVs expose a sidebar **Engine ID** selector so predictions strictly operate on **one engine's isolated chronological history**.
- All exceptions surface as clear `st.error()` messages — zero silent exception swallowing.

---

## 5. Verification & Test Results

### 5.1 Existing Inference Suite (`tests/test_inference.py` — untouched, exit code `0`)
- **AST `.fit()`-ban:** **`12/12`** files under `app/` scanned (including new UI files), **`0`** fit calls found.
- **Loading & SHA-256:** All `1` CLS + `4` Method C IF + `4` RUL + `6` FD002/FD004 external artifacts loaded and verified.
- **Input validation:** **`15/15`** checks passed (including shuffled == sorted exact match).
- **Official test parity (`104,897` rows):**
  - `FD001` (`13,096`): CLS `1.110e-16` (`0` mm) | ANOM `5.551e-17` (`0/0` mm) | RUL `7.544e-06`
  - `FD002` (`33,991`): CLS `1.110e-16` (`0` mm) | ANOM `5.551e-17` (`0/0` mm) | RUL `7.593e-06`
  - `FD003` (`16,596`): CLS `1.110e-16` (`0` mm) | ANOM `5.551e-17` (`0/0` mm) | RUL `1.421e-14`
  - `FD004` (`41,214`): CLS `1.110e-16` (`0` mm) | ANOM `5.551e-17` (`0/0` mm) | RUL `1.421e-14`
- **Post-test artifact integrity:** **`20/20`** guarded model, external preprocessing, and raw test files SHA-256 unchanged.

### 5.2 Automated Streamlit UI Suite (`tests/test_ui_app.py` — exit code `0`)
- **CSV parser validation:** Valid multi-engine CSV + `4` invalid cases (`empty`, `missing_col`, `nan_value`, `headers_only`) passed.
- **Pages (`5/5` zero exceptions):** `Dashboard Overview`, `Classification`, `Anomaly Detection`, `RUL Prediction`, `About Project`.
- **Datasets (`4/4` zero exceptions):** `FD001`, `FD002`, `FD003`, `FD004` (each rendered `13` live metric cards from actual model outputs).
- **Method C threshold toggle:** `cal_p99` ↔ `cal_p995` verified on `Anomaly Detection`.
- **Multi-engine switching:** Engine selector switch (`Unit 1` → `Unit 2`) verified on `RUL Prediction`.
- **Post-UI-test integrity:** **`13/13`** guarded files SHA-256 unchanged.

### 5.3 Screenshots
- Automated headless browser screenshots were not captured during this turn; all interactive pages, Plotly charts, metrics, and threshold toggles were verified directly via `streamlit.testing.v1.AppTest`.

---

## 6. Known Limitations & Notes

1. **Benign scikit-learn `UserWarning`:** `X has feature names, but SimpleImputer was fitted without feature names` (from frozen `FD003`/Anomaly imputers fitted on NumPy arrays). Zero impact on predictions (`max |diff| <= 1.421e-14`).
2. **Baseline-cycle requirement (`time_cycles <= 10`):** Custom uploaded CSVs whose engine histories start after cycle `10` are intentionally rejected for Classification and RUL rather than fabricating shifted baseline deltas.
3. **Method C dataset selection:** Users uploading custom data must select the matching `FD001–FD004` profile explicitly so the appropriate Method C anomaly and RUL models are chosen.
4. **Local-only execution:** Application runs locally on `http://localhost:8501` and is not publicly deployed.

---

## 7. Instructions to Run Locally

```powershell
Set-Location "C:\Users\tagor\ML\Predictive Maintenance System for Industrial Machinery"
C:\Users\tagor\anaconda3\python.exe -m streamlit run app/streamlit_app.py
```

Open **`http://localhost:8501`** in a browser.

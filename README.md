# Predictive Maintenance System for Industrial Machinery (NASA C-MAPSS)

Local Streamlit dashboard integrating three strictly independent, audited, and SHA-256-verified ML pipelines trained on the NASA C-MAPSS turbofan engine degradation datasets (`FD001`, `FD002`, `FD003`, `FD004`).

## Pipelines

| Pipeline | Model Family | Scope | Features | Output |
|---|---|---|---|---|
| **Classification** | Unified Branch B `XGBClassifier` (`v1.0.0`) | All datasets (`FD001–FD004`) | `72` (`14` common sensors) | Probability of `RUL <= 30` cycles; frozen alert threshold `0.735` |
| **Anomaly Detection** | Method C IndepCal LODO `IsolationForest` | Dataset-matched (`FD001–FD004`) | `28` (`14` sensors + `*_rmean10`) | Deviation score (`-score_samples`, **NOT** a failure probability); frozen `cal_p99` / `cal_p995` |
| **RUL Prediction** | Dataset-specific `XGBRegressor` | Dataset-matched (`FD001–FD004`) | `72` (`FD001–FD002`) / `82` (`FD003–FD004`) | Raw & clipped remaining operating cycles (`cap = 125`) |

## Project Structure

```text
app/
├── streamlit_app.py        # Main 5-page Streamlit application
├── components/
│   ├── sidebar.py          # Navigation, dataset/threshold selectors, CSV upload & engine picker
│   ├── metrics.py          # KPI cards and status badges
│   └── charts.py           # Dark/light-compatible Plotly charts
└── pipelines/
    ├── config.py           # Verified model paths, SHA-256 hashes, constants
    ├── common_features.py  # Read-only validation & causal feature engineering
    ├── classification.py   # Unified Branch B XGBoost inference
    ├── anomaly.py          # Method C LODO Isolation Forest inference
    └── rul.py              # FD001–FD004 XGBoost RUL inference
tests/
├── test_inference.py       # Full 104,897-row parity, AST fit-ban & SHA-256 integrity suite
└── test_ui_app.py          # Automated Streamlit AppTest suite
```

## Run Locally

Using the project's Conda Python environment:

```powershell
C:\Users\tagor\anaconda3\python.exe -m streamlit run app/streamlit_app.py
```

Or if that environment is already active:

```powershell
python -m streamlit run app/streamlit_app.py
```

## Run Verification Tests

```powershell
C:\Users\tagor\anaconda3\python.exe tests/test_inference.py
C:\Users\tagor\anaconda3\python.exe tests/test_ui_app.py
```

## CSV Upload Requirements

Uploaded CSV files must contain all **26 numeric columns** with zero `NaN`/`Inf` values, unique `(unit, time_cycles)` pairs, and baseline cycles (`time_cycles <= 10`) included per engine:

`unit, time_cycles, setting_1, setting_2, setting_3, s1, s2, ..., s21`

## Important Scientific Caveats

- **Anomaly scores are NOT failure probabilities.** They measure statistical deviation from the experimental first-30-cycle healthy-reference assumption.
- **`RUL <= 30` is a proxy evaluation label**, not certified anomaly ground truth.
- **RUL estimates operating cycles**, not calendar days; clipped predictions apply the original cap of `125` cycles.
- **No model retraining occurs** in this application; all artifacts load read-only with SHA-256 verification.

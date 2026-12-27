# Predictive Maintenance System for Industrial Machinery

An end-to-end Machine Learning project that predicts potential engine failures, detects abnormal operating behaviour, and estimates Remaining Useful Life (RUL) using the NASA C-MAPSS turbofan engine degradation dataset.

The project integrates three independent machine learning pipelines into an interactive Streamlit dashboard, providing a complete predictive maintenance workflow.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Project Objectives](#project-objectives)
- [Dataset Description](#dataset-description)
- [System Architecture](#system-architecture)
- [Machine Learning Pipelines](#machine-learning-pipelines)
- [Feature Engineering and Preprocessing](#feature-engineering-and-preprocessing)
- [Model Evaluation and Validation](#model-evaluation-and-validation)
- [Streamlit Dashboard](#streamlit-dashboard)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [Dataset Preparation](#dataset-preparation)
- [Testing and Verification](#testing-and-verification)
- [Important Design Decisions](#important-design-decisions)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Technologies Used](#technologies-used)
- [References](#references)

---

## Project Overview

Unexpected machinery failures can lead to production downtime, increased maintenance costs, and operational inefficiencies.

Predictive maintenance uses historical sensor measurements and machine learning techniques to identify potential failures before they occur.

This project implements three complementary predictive maintenance tasks:

1. **Failure Classification:** Predict whether an engine is approaching the failure region within the next 30 operational cycles.
2. **Anomaly Detection:** Identify unusual operating behaviour using unsupervised machine learning.
3. **Remaining Useful Life Prediction:** Estimate the number of operational cycles remaining before engine failure.

The system supports all four NASA C-MAPSS datasets: FD001, FD002, FD003, and FD004.

## Project Objectives

- Develop independent ML pipelines for three predictive maintenance tasks.
- Perform sensor data preprocessing and feature engineering.
- Investigate operating-condition-aware feature normalisation.
- Evaluate model performance across different operating conditions and fault scenarios.
- Study cross-dataset generalisation.
- Integrate trained models into a Streamlit application.
- Build a reproducible inference workflow without retraining models during prediction.

---

## Dataset Description

### NASA C-MAPSS Dataset

This project uses the **Commercial Modular Aero-Propulsion System Simulation (C-MAPSS)** turbofan engine degradation dataset provided by NASA.

The dataset consists of multivariate time-series data generated from simulated turbofan engines operating under different conditions and degradation scenarios.

### Dataset Configurations

| Dataset | Training Engines | Test Engines | Operating Conditions | Fault Modes |
|---|---:|---:|---|---|
| FD001 | 100 | 100 | 1 (Sea Level) | 1 (HPC Degradation) |
| FD002 | 260 | 259 | 6 | 1 (HPC Degradation) |
| FD003 | 100 | 100 | 1 (Sea Level) | 2 (HPC and Fan Degradation) |
| FD004 | 248 | 249 | 6 | 2 (HPC and Fan Degradation) |

### Experimental Scenario

Each dataset contains multiple multivariate time series. Each time series represents a different engine from a fleet of engines of the same type.

Important characteristics:

- Engines begin with different initial wear levels and manufacturing variations.
- Initial wear and manufacturing variation are considered normal operating characteristics.
- Three operational settings influence engine performance.
- Sensor measurements contain noise.
- Engines begin in normal operating conditions and develop faults as operational cycles progress.
- Training trajectories continue until system failure.
- Test trajectories terminate before system failure.
- True Remaining Useful Life (RUL) values are provided separately for the test engines.

The original prognostics benchmark aims to estimate the number of operational cycles remaining before failure for each test engine.

### Raw Data Format

The original NASA dataset is distributed as whitespace-separated text files containing 26 numerical columns.

| Columns | Description |
|---|---|
| 1 | Engine unit number |
| 2 | Operational cycle |
| 3–5 | Operational settings |
| 6–26 | Sensor measurements (21 sensors) |

Each row represents one operational cycle of an engine.

---

## System Architecture

```mermaid
flowchart TD
    A[NASA C-MAPSS Dataset] --> B[Data Preprocessing]
    B --> C[Feature Engineering]
    C --> D[Independent ML Pipelines]

    D --> E[Failure Classification]
    D --> F[Anomaly Detection]
    D --> G[RUL Prediction]

    E --> H[Trained Model Artifacts]
    F --> H
    G --> H

    H --> I[Inference Modules]
    I --> J[Streamlit Dashboard]

    J --> K[Failure Probability and Alert]
    J --> L[Anomaly Score and Flag]
    J --> M[Remaining Useful Life]
```

---

## Machine Learning Pipelines

### 1. Failure Classification

**Objective:** Determine whether an engine is within the 30-cycle failure-proximity region.

- Target definition: `failure_within_30 = 1` when RUL is less than or equal to 30 cycles.
- Selected model: Unified XGBoost Classifier.
- Approach: Unified Branch B.
- Feature set: 72 common engineered features.
- Frozen decision threshold: 0.735.

The classification pipeline uses one unified model across all four C-MAPSS datasets.

**Outputs:**
- Failure probability.
- Binary failure-proximity alert.

### 2. Anomaly Detection

**Objective:** Identify unusual operating behaviour from sensor measurements.

Algorithms investigated:

- Isolation Forest
- Local Outlier Factor (LOF)
- One-Class Support Vector Machine (OCSVM)

**Selected algorithm:** Isolation Forest.

The deployment strategy uses **Method C Independent Calibration with Leave-One-Dataset-Out (LODO)** evaluation.

Four separately calibrated deployment bundles are maintained, one for each held-out dataset.

The pipeline uses:

- 14 selected sensor measurements.
- Causal rolling mean features.
- Operating-condition-aware preprocessing.
- Frozen empirical anomaly thresholds.

Two threshold options are available:

- `cal_p99`
- `cal_p995`

**Important:** An anomaly score indicates statistical deviation from the healthy-reference distribution. It is not a failure probability.

### 3. Remaining Useful Life Prediction

**Objective:** Estimate the remaining operational cycles before engine failure.

- Selected algorithm: XGBoost Regressor.
- Prediction target: Capped Remaining Useful Life (`RUL_capped`).
- RUL cap: 125 cycles.
- Approach: Dataset-specific model pipelines.

Separate trained models are maintained for FD001, FD002, FD003, and FD004.

The preprocessing strategy accounts for differences in operating conditions and feature schemas across datasets.

**Outputs:**
- Predicted Remaining Useful Life.
- Raw and capped RUL estimates, where available in the inference interface.

---

## Feature Engineering and Preprocessing

The project incorporates several preprocessing and feature engineering techniques:

- Data cleaning and validation.
- Sensor selection.
- Constant sensor identification.
- Operational setting scaling.
- Operating-regime clustering using K-Means.
- Operating-condition-aware normalisation.
- Causal rolling mean features.
- Engine-level baseline features.
- Feature schema consistency checks.

Causal rolling features are constructed using historical observations rather than future sensor measurements, supporting a realistic inference workflow.

---

## Model Evaluation and Validation

Model development involved experimentation across FD001–FD004 rather than relying exclusively on a single dataset.

The evaluation process included:

- Classification model evaluation.
- Anomaly detection benchmark comparison.
- RUL regression evaluation.
- Cross-dataset verification.
- Leave-One-Dataset-Out evaluation for anomaly detection.
- Inference consistency checks.

### Evaluation Metrics

| Task | Evaluation Metrics |
|---|---|
| Classification | Precision, Recall, F1-score, ROC-AUC, PR-AUC, Balanced Accuracy |
| Anomaly Detection | PR-AUC, ROC-AUC, F1-score, Balanced Accuracy, False Alarm Rate |
| RUL Prediction | RMSE, MAE, R² |

Detailed numerical evaluation results are documented in the experiment reports inside the `Results/` directory.

---

## Streamlit Dashboard

The trained models are integrated into an interactive Streamlit application.

### Dashboard Pages

**1. Dashboard Overview**
- Project overview.
- Dataset selection.
- General predictive maintenance information.

**2. Failure Classification**
- Failure probability.
- Failure-proximity alert.
- Engine-level prediction results.

**3. Anomaly Detection**
- Anomaly score.
- Anomaly flag.
- `cal_p99` and `cal_p995` threshold selection.

**4. RUL Prediction**
- Remaining Useful Life estimates.
- Engine-level prediction visualisation.

**5. About Project**
- Project methodology.
- Dataset information.
- Model details.

The application supports CSV input and engine selection for multi-engine datasets.

---

## Project Structure

```text
Predictive-Maintenance-System/
│
├── app/
│   ├── components/
│   ├── pipelines/
│   └── streamlit_app.py
│
├── Dataset/
│   └── Processed/
│
├── Models/
│   ├── Unified_Classification/
│   ├── Anomaly_Detection/
│   └── RUL_Prediction/
│
├── Notebooks/
│
├── Results/
│
├── tests/
│   ├── test_inference.py
│   └── test_ui_app.py
│
├── convert_nasa_to_csv.py
├── requirements.txt
├── README.md
└── .gitignore
```

*This is a simplified representation of the main project components. Refer to the repository for the complete directory structure.*

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/tagore2118/predictive-maintenance-system.git
```

### 2. Navigate to the Project Directory

```bash
cd predictive-maintenance-system
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit Application

```bash
python -m streamlit run app/streamlit_app.py
```

Open the local URL displayed in the terminal, normally:

```text
http://localhost:8501
```

---

## Dataset Preparation

The application expects CSV files containing the required raw NASA sensor columns.

The original NASA test files are whitespace-separated text files.

A conversion utility is included:

```bash
python convert_nasa_to_csv.py
```

The resulting CSV files use the dashboard's expected column names:

- `unit`
- `time_cycles`
- `setting_1`
- `setting_2`
- `setting_3`
- `s1` through `s21`

Uploaded datasets must satisfy the application's input validation requirements.

For features requiring engine baseline information, uploaded data must contain the necessary initial cycles for each engine.

---

## Testing and Verification

The project includes automated tests for inference and dashboard behaviour.

### Inference Tests

```bash
python -m pytest tests/test_inference.py -v
```

### Dashboard Tests

```bash
python -m pytest tests/test_ui_app.py -v
```

The implementation verification included:

- Input validation and sorting invariance.
- Prediction parity against saved reference outputs.
- Batch and single-engine prediction consistency.
- Dashboard page rendering.
- Dataset selection.
- Anomaly threshold switching.
- Multi-engine selection.
- Model and data artifact integrity checks.

The implementation reports document detailed test results.

---

## Important Design Decisions

- The three ML pipelines are independent and produce separate outputs.
- Anomaly scores are not used as inputs to classification or RUL prediction.
- The unified classification model is used across all four datasets.
- Anomaly detection uses separately calibrated LODO deployment bundles.
- RUL prediction uses dataset-specific models.
- Model inference does not retrain models.
- Preprocessing configurations and feature schemas must match their corresponding trained models.

---

## Limitations

- NASA C-MAPSS is a simulated turbofan engine dataset, not a real-world factory machinery dataset.
- Performance on simulated data does not guarantee equivalent performance in industrial environments.
- Anomaly scores represent statistical deviation and should not be interpreted as direct failure probabilities.
- The anomaly evaluation uses RUL-based proxy labels rather than independently verified anomaly ground truth.
- RUL estimates are subject to the limitations of the training data and modelling assumptions.
- Real-world deployment would require validation using actual industrial sensor data.

---

## Future Improvements

- Deploy the dashboard to a cloud platform.
- Integrate real-time sensor data streams.
- Extend the system to additional industrial datasets.
- Add model monitoring and prediction drift detection.
- Improve dashboard reporting and maintenance recommendations.
- Evaluate performance on real industrial machinery data.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Jupyter Notebook
- Git and GitHub

---

## References

A. Saxena, K. Goebel, D. Simon, and N. Eklund, "Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation," Proceedings of the First International Conference on Prognostics and Health Management (PHM08), Denver, Colorado, October 2008.

**Dataset Source:** NASA Prognostics Data Repository

https://www.nasa.gov/content/prognostics-center-of-excellence-data-set-repository

---

## Project Information

**Project:** Predictive Maintenance System for Industrial Machinery

**Repository:** https://github.com/tagore2118/predictive-maintenance-system

**Domain:** Machine Learning | Predictive Maintenance | Anomaly Detection | Remaining Useful Life Prediction

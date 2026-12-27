"""Independent inference pipelines for NASA C-MAPSS Predictive Maintenance.

Pipelines:
1. classification: Unified Branch B XGBoost (72 features, frozen threshold 0.735)
2. anomaly: Method C Independent Calibration LODO Isolation Forest (28 features)
3. rul: Dataset-specific FD001-FD004 XGBoost regressors (72 or 82 features, cap=125)
"""

from .classification import load_classification_model, predict_failure_probability
from .anomaly import load_anomaly_model, score_anomalies
from .rul import load_rul_model, predict_rul

__all__ = [
    "load_classification_model",
    "predict_failure_probability",
    "load_anomaly_model",
    "score_anomalies",
    "load_rul_model",
    "predict_rul",
]

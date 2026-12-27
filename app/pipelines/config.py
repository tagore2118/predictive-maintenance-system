"""Central configuration, verified artifact paths, SHA-256 hashes, and constants.

All paths are resolved relative to PROJECT_ROOT without silent model fallbacks.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Dict, Tuple

# Resolve project root: <PROJECT_ROOT>/app/pipelines/config.py
PROJECT_ROOT: Path = Path(__file__).resolve().parents[2]

# Raw NASA C-MAPSS files sit at project root (fallback checked only for raw data dir)
RAW_DATA_DIR: Path = (
    PROJECT_ROOT / "Dataset" / "CMaps"
    if (PROJECT_ROOT / "Dataset" / "CMaps" / "test_FD001.txt").exists()
    else PROJECT_ROOT
)

SUPPORTED_DATASETS: Tuple[str, ...] = ("FD001", "FD002", "FD003", "FD004")

# Raw NASA C-MAPSS 26-column schema
SETTING_COLS: Tuple[str, ...] = ("setting_1", "setting_2", "setting_3")
SENSOR_COLS_ALL: Tuple[str, ...] = tuple(f"s{i}" for i in range(1, 22))
REQUIRED_RAW_COLUMNS: Tuple[str, ...] = ("unit", "time_cycles") + SETTING_COLS + SENSOR_COLS_ALL

# Verified sensor sets per pipeline
SENSORS_14: Tuple[str, ...] = (
    "s2", "s3", "s4", "s7", "s8", "s9", "s11",
    "s12", "s13", "s14", "s15", "s17", "s20", "s21",
)
SENSORS_16: Tuple[str, ...] = (
    "s2", "s3", "s4", "s6", "s7", "s8", "s9", "s10",
    "s11", "s12", "s13", "s14", "s15", "s17", "s20", "s21",
)

# Verified feature-engineering hyperparameters (frozen)
ROLL_WINDOW: int = 10
TREND_WINDOW: int = 20
TREND_MIN_PERIODS: int = 5
BASELINE_CYCLES: int = 10
RUL_CAP: int = 125

# Forbidden columns that must NEVER enter any model feature matrix
FORBIDDEN_FEATURE_COLUMNS = frozenset({
    "unit", "global_unit", "dataset", "dataset_id",
    "regime", "RUL", "RUL_capped", "failure_cycle",
    "estimated_failure_cycle", "failure_within_30",
    "anomaly_proxy", "healthy_ref", "target",
})

# ==============================================================================
# PIPELINE 1: UNIFIED CLASSIFICATION (Self-Contained Deployment Bundle)
# ==============================================================================
CLASSIFICATION_BUNDLE_PATH: Path = (
    PROJECT_ROOT / "Models" / "Unified_Classification" / "unified_cmapss_cls_deployment_bundle.joblib"
)
CLASSIFICATION_EXPECTED_SHA256: str = (
    "24a25ed6bee9e5ea7313b0dcf4a177973acf7cbb47acc34fc25cc76cbf721774"
)
CLASSIFICATION_EXPECTED_N_FEATURES: int = 72
CLASSIFICATION_EXPECTED_THRESHOLD: float = 0.735

# ==============================================================================
# PIPELINE 2: ANOMALY DETECTION (Method C Independent Calibration LODO IF)
# ==============================================================================
ANOMALY_DIR: Path = PROJECT_ROOT / "Models" / "Anomaly_Detection" / "Protocol_B_Calibration_Audit"
ANOMALY_BUNDLE_PATHS: Dict[str, Path] = {
    "FD001": ANOMALY_DIR / "LODO_FD001__MethodC_IndepCal__Isolation_Forest.joblib",
    "FD002": ANOMALY_DIR / "LODO_FD002__MethodC_IndepCal__Isolation_Forest.joblib",
    "FD003": ANOMALY_DIR / "LODO_FD003__MethodC_IndepCal__Isolation_Forest.joblib",
    "FD004": ANOMALY_DIR / "LODO_FD004__MethodC_IndepCal__Isolation_Forest.joblib",
}
ANOMALY_EXPECTED_SHA256: Dict[str, str] = {
    "FD001": "d004b9038113b899c7d7d80ec3e4b4e99e5315b36fd81999cc098359ab7c3b3e",
    "FD002": "32640fd09b2b76ef8876becb370ca5e551f403768a6afad8560cdc333b78e352",
    "FD003": "9054bac2f55ac03fbde1cba4244f002a1bb88cb64700d9dba6056b25d00b16d0",
    "FD004": "679136612257632fc99d50d557d1a7715b8d80e924202851c88516d439401ae6",
}
ANOMALY_SUPPORTED_THRESHOLDS: Tuple[str, ...] = ("cal_p99", "cal_p995")
ANOMALY_EXPECTED_N_FEATURES: int = 28

# ==============================================================================
# PIPELINE 3: RUL PREDICTION (Dataset-Specific XGBoost + External Artifacts)
# ==============================================================================
RUL_CONFIGS: Dict[str, dict] = {
    "FD001": {
        "model_path": PROJECT_ROOT / "Models" / "RUL_Prediction" / "FD001" / "fd001_final_rul_pipeline.joblib",
        "model_sha256": "cfadf0b44c3ce474f1da2460084e83bd2ae110f1f7cfc90b36e253d8098f3ec9",
        "branch": "raw_single_condition",
        "n_features": 72,
        "sensors": SENSORS_14,
        "external": {},
    },
    "FD002": {
        "model_path": PROJECT_ROOT / "Models" / "RUL_Prediction" / "FD002" / "fd002_final_rul_pipeline.joblib",
        "model_sha256": "b239a771ec26c29d0268f4591a18f66a887fd2648c472ba4069faafe1a2620bc",
        "branch": "Branch_B",
        "n_features": 72,
        "sensors": SENSORS_14,
        "external": {
            "op_scaler": PROJECT_ROOT / "Dataset" / "Processed" / "FD002" / "artifacts" / "operating_setting_scaler.joblib",
            "op_scaler_sha256": "502fe13ae58c6a356bbe4f01ec284dfb7385fa786c09be602e7664b368fbdb26",
            "op_kmeans": PROJECT_ROOT / "Dataset" / "Processed" / "FD002" / "artifacts" / "operating_regime_kmeans.joblib",
            "op_kmeans_sha256": "76d51116ed2b2d222efc0b14e3b497a257acf5aded5d2f9501094d2333fb0137",
            "reg_params_json": PROJECT_ROOT / "Dataset" / "Processed" / "FD002" / "artifacts" / "preprocessing_config.json",
            "reg_params_json_sha256": "a5bee928086c349c93b086701ea320f933ca92d9671635aa6b8a61626893737c",
            "reg_params_key": "regime_normalization_params",  # US spelling in FD002 config
        },
    },
    "FD003": {
        "model_path": PROJECT_ROOT / "Results" / "FD003" / "RUL" / "Models" / "fd003_best_rul_pipeline.joblib",
        "model_sha256": "45168a9431ca18b9a08bfb3d705c36e4728a3c632215fad1f1b0c1e5fc52bb61",
        "branch": "raw_single_condition",
        "n_features": 82,
        "sensors": SENSORS_16,
        "external": {
            "feature_schema_json": PROJECT_ROOT / "Results" / "FD003" / "RUL" / "Models" / "rul_feature_schema.json",
        },
    },
    "FD004": {
        "model_path": PROJECT_ROOT / "Results" / "FD004" / "RUL" / "Models" / "FD004_final_selected_rul_bundle.joblib",
        "model_sha256": "e471efa94a31ee51e93738c4034bdad021e2e4512eecbd21da701beb1e3611bd",
        "branch": "Branch_B",
        "n_features": 82,
        "sensors": SENSORS_16,
        "external": {
            "op_scaler": PROJECT_ROOT / "Results" / "FD004" / "Preprocessing" / "Common" / "operating_setting_scaler.joblib",
            "op_scaler_sha256": "b8451894908c06b3f5fb4e5c147b581da7f82a45f652feb896cd492ce52ef292",
            "op_kmeans": PROJECT_ROOT / "Results" / "FD004" / "Preprocessing" / "Common" / "operating_regime_kmeans.joblib",
            "op_kmeans_sha256": "ec9108ecdac1dcc848edcd4b7d6e32ed41e21a4548c923b14d16afd27703d6e8",
            "reg_params_json": PROJECT_ROOT / "Results" / "FD004" / "Preprocessing" / "Common" / "regime_normalisation_params.json",
            "reg_params_json_sha256": "cadbd9f69c355a41ea0d5b2114e565867604c87ceff9026d7acd029d2f5fb2c1",
            "reg_params_key": None,  # Top-level dict in FD004 JSON (UK spelling filename)
        },
    },
}


def normalize_dataset_id(dataset_id: str) -> str:
    """Validate and normalize a NASA C-MAPSS dataset identifier."""
    if not isinstance(dataset_id, str):
        raise ValueError(f"dataset_id must be a string, got {type(dataset_id).__name__}")
    ds = dataset_id.strip().upper()
    if ds not in SUPPORTED_DATASETS:
        raise ValueError(
            f"Unsupported dataset_id={dataset_id!r}. Must be one of {SUPPORTED_DATASETS}."
        )
    return ds


def compute_sha256(path: Path) -> str:
    """Compute SHA-256 hex digest of a file without modifying it."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_artifact(path: Path, expected_sha256: str | None = None, verify_hash: bool = True) -> Path:
    """Assert artifact file exists and optionally verify its SHA-256 digest."""
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"Required model/preprocessing artifact not found: {path}")
    if verify_hash and expected_sha256 is not None:
        actual = compute_sha256(path)
        if actual != expected_sha256:
            raise ValueError(
                f"SHA-256 mismatch for {path.name}: expected {expected_sha256}, got {actual}"
            )
    return path

"""Pipeline 3: Dataset-Specific Remaining Useful Life (RUL) Prediction.

Strictly preserves each dataset's verified XGBoost model, preprocessing branch,
feature schema/order, and RUL_capped=125 convention:
- FD001: Raw single-condition, 72 features (14 sensors), self-contained dict bundle
- FD002: Branch B (6 regimes), 72 features (14 sensors), bare Pipeline + 3 external artifacts
- FD003: Raw single-condition, 82 features (16 sensors incl. s6, s10), bare Pipeline + rul_feature_schema.json
         (Does NOT apply fd003_rul_preprocessing_pipeline.joblib which has a linear-model StandardScaler)
- FD004: Branch B (6 regimes), 82 features (16 sensors incl. s6, s10), bare XGBRegressor (no imputer) + 3 external artifacts
"""

from __future__ import annotations

import json
from functools import lru_cache
from typing import Dict

import joblib
import numpy as np
import pandas as pd

from .common_features import (
    apply_regime_normalisation,
    build_causal_trend_features,
    validate_engine_df,
)
from .config import (
    RUL_CAP,
    RUL_CONFIGS,
    normalize_dataset_id,
    verify_artifact,
)


@lru_cache(maxsize=8)
def load_rul_model(dataset_id: str, verify_hash: bool = True) -> dict:
    """Load and cache the frozen RUL model and all required external artifacts for dataset_id."""
    ds = normalize_dataset_id(dataset_id)
    cfg = RUL_CONFIGS[ds]
    ext = cfg["external"]

    model_path = verify_artifact(
        cfg["model_path"],
        expected_sha256=cfg["model_sha256"],
        verify_hash=verify_hash,
    )
    loaded_obj = joblib.load(model_path)

    artifact: dict = {
        "dataset_id": ds,
        "model_path": str(model_path),
        "branch": cfg["branch"],
        "sensors": list(cfg["sensors"]),
        "rul_cap": RUL_CAP,
        "n_features_expected": int(cfg["n_features"]),
        "prep": None,
        "has_internal_imputer": False,
    }

    if ds == "FD001":
        if not isinstance(loaded_obj, dict) or "pipeline" not in loaded_obj or "model_features" not in loaded_obj:
            raise ValueError("FD001 RUL artifact must be a dict containing 'pipeline' and 'model_features'.")
        artifact["estimator"] = loaded_obj["pipeline"]
        artifact["model_name"] = str(loaded_obj.get("model_name", "XGBoost (Tuned)"))
        artifact["feature_names"] = list(loaded_obj["model_features"])
        artifact["has_internal_imputer"] = True

    elif ds == "FD002":
        if not hasattr(loaded_obj, "predict") or not hasattr(loaded_obj, "feature_names_in_"):
            raise ValueError("FD002 RUL artifact must be a fitted sklearn Pipeline with feature_names_in_.")
        op_sc_path = verify_artifact(ext["op_scaler"], ext["op_scaler_sha256"], verify_hash)
        op_km_path = verify_artifact(ext["op_kmeans"], ext["op_kmeans_sha256"], verify_hash)
        reg_json_path = verify_artifact(ext["reg_params_json"], ext["reg_params_json_sha256"], verify_hash)
        reg_doc = json.loads(reg_json_path.read_text(encoding="utf-8"))
        reg_key = ext["reg_params_key"]
        if reg_key not in reg_doc:
            raise KeyError(f"Key '{reg_key}' not found in {reg_json_path.name}.")

        artifact["estimator"] = loaded_obj
        artifact["model_name"] = "XGBoost (Tuned, Branch B)"
        artifact["feature_names"] = list(loaded_obj.feature_names_in_)
        artifact["has_internal_imputer"] = True
        artifact["prep"] = {
            "op_scaler": joblib.load(op_sc_path),
            "op_kmeans": joblib.load(op_km_path),
            "reg_params": reg_doc[reg_key],
        }

    elif ds == "FD003":
        if not hasattr(loaded_obj, "predict"):
            raise ValueError("FD003 RUL artifact must be a fitted sklearn Pipeline.")
        schema_path = verify_artifact(ext["feature_schema_json"], None, False)
        schema_doc = json.loads(schema_path.read_text(encoding="utf-8"))
        if "model_features" not in schema_doc:
            raise KeyError(f"Key 'model_features' not found in {schema_path.name}.")

        artifact["estimator"] = loaded_obj
        artifact["model_name"] = "XGBoost (Tuned, FD003 Raw)"
        artifact["feature_names"] = list(schema_doc["model_features"])
        artifact["has_internal_imputer"] = True

    elif ds == "FD004":
        if not isinstance(loaded_obj, dict) or "model" not in loaded_obj or "feature_names" not in loaded_obj:
            raise ValueError("FD004 RUL artifact must be a dict containing 'model' and 'feature_names'.")
        op_sc_path = verify_artifact(ext["op_scaler"], ext["op_scaler_sha256"], verify_hash)
        op_km_path = verify_artifact(ext["op_kmeans"], ext["op_kmeans_sha256"], verify_hash)
        reg_json_path = verify_artifact(ext["reg_params_json"], ext["reg_params_json_sha256"], verify_hash)
        reg_params = json.loads(reg_json_path.read_text(encoding="utf-8"))

        artifact["estimator"] = loaded_obj["model"]
        artifact["model_name"] = str(loaded_obj.get("model_name", "XGBoost (Branch B)"))
        artifact["feature_names"] = list(loaded_obj["feature_names"])
        artifact["has_internal_imputer"] = False  # Bare XGBRegressor — strict NaN/Inf check mandatory
        artifact["prep"] = {
            "op_scaler": joblib.load(op_sc_path),
            "op_kmeans": joblib.load(op_km_path),
            "reg_params": reg_params,
        }

    if len(artifact["feature_names"]) != artifact["n_features_expected"]:
        raise ValueError(
            f"RUL feature count mismatch for {ds}: expected {artifact['n_features_expected']}, "
            f"got {len(artifact['feature_names'])}."
        )

    return artifact


def _run_rul_inference(df_sorted: pd.DataFrame, bundle: dict) -> pd.DataFrame:
    """Run dataset-specific preprocessing and XGBoost RUL regression."""
    sensors = bundle["sensors"]
    feature_names = bundle["feature_names"]
    rul_cap = int(bundle["rul_cap"])
    regimes = None

    if bundle["branch"] == "Branch_B":
        prep = bundle["prep"]
        if prep is None:
            raise ValueError(f"Branch B preprocessing artifacts missing for {bundle['dataset_id']}.")
        df_norm, regimes = apply_regime_normalisation(
            df_sorted=df_sorted,
            op_scaler=prep["op_scaler"],
            op_kmeans=prep["op_kmeans"],
            reg_params=prep["reg_params"],
            sensors=sensors,
        )
        X = build_causal_trend_features(
            df_sensors=df_norm,
            sensors=sensors,
            feature_names=feature_names,
            phys_raw_df=df_sorted,  # hpc_temp_rise MUST be raw physical s3 - s2
        )
    else:
        X = build_causal_trend_features(
            df_sensors=df_sorted,
            sensors=sensors,
            feature_names=feature_names,
            phys_raw_df=None,
        )

    # Exact schema order and explicit finite guard (especially critical for FD004 bare XGBRegressor)
    X = X[feature_names]
    if not np.isfinite(X.to_numpy(dtype=np.float64)).all():
        raise ValueError(f"NaN or Inf values detected entering {bundle['dataset_id']} RUL model.")

    raw_pred = np.asarray(bundle["estimator"].predict(X), dtype=np.float64)
    if not np.isfinite(raw_pred).all():
        raise ValueError(f"Non-finite prediction returned by {bundle['dataset_id']} RUL model.")

    clipped_pred = np.clip(raw_pred, 0.0, float(rul_cap))

    out_dict = {
        "unit": df_sorted["unit"].to_numpy(dtype=np.int64),
        "time_cycles": df_sorted["time_cycles"].to_numpy(dtype=np.int64),
        "rul_raw": raw_pred,
        "rul_clipped": clipped_pred,
    }
    if regimes is not None:
        out_dict["regime"] = regimes
    return pd.DataFrame(out_dict)


def predict_rul(
    engine_df: pd.DataFrame,
    dataset_id: str,
    bundle: dict | None = None,
) -> Dict[str, object]:
    """Predict Remaining Useful Life (capped at 125 cycles) for a single engine's full history."""
    ds = normalize_dataset_id(dataset_id)
    df_sorted = validate_engine_df(engine_df, allow_multiple_engines=False)
    loaded = load_rul_model(ds) if bundle is None else bundle

    if loaded["dataset_id"] != ds:
        raise ValueError(f"Refusing to mix RUL bundle ({loaded['dataset_id']}) with dataset_id={ds}.")

    preds = _run_rul_inference(df_sorted, loaded)
    last = preds.iloc[-1]
    latest_info = {
        "unit": int(last["unit"]),
        "time_cycles": int(last["time_cycles"]),
        "rul_raw": float(last["rul_raw"]),
        "rul_clipped": float(last["rul_clipped"]),
    }
    if "regime" in preds.columns:
        latest_info["regime"] = int(last["regime"])

    return {
        "pipeline": "rul_prediction",
        "dataset_id": ds,
        "model_name": str(loaded["model_name"]),
        "branch": str(loaded["branch"]),
        "n_features": int(len(loaded["feature_names"])),
        "rul_cap": int(loaded["rul_cap"]),
        "unit_label": "operating cycles",
        "unit": int(last["unit"]),
        "n_cycles": int(len(preds)),
        "cycle_predictions": preds,
        "latest": latest_info,
    }


def predict_rul_batch(
    df: pd.DataFrame,
    dataset_id: str,
    bundle: dict | None = None,
) -> pd.DataFrame:
    """Predict RUL across multiple engines while keeping rolling histories isolated per engine."""
    ds = normalize_dataset_id(dataset_id)
    df_sorted = validate_engine_df(df, allow_multiple_engines=True)
    loaded = load_rul_model(ds) if bundle is None else bundle
    if loaded["dataset_id"] != ds:
        raise ValueError(f"Refusing to mix RUL bundle ({loaded['dataset_id']}) with dataset_id={ds}.")
    return _run_rul_inference(df_sorted, loaded)

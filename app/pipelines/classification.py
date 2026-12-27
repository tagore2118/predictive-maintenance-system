"""Pipeline 1: Unified Machine Failure Prediction (Classification).

Model: Unified Branch B XGBoost Classifier (v1.0.0)
Bundle: Models/Unified_Classification/unified_cmapss_cls_deployment_bundle.joblib
Schema: Exact 72 Branch B features (14 common sensors, hpc_temp_rise raw before z-score)
Frozen Threshold: 0.735 (predicts failure_within_30 = 1 if prob >= 0.735)
"""

from __future__ import annotations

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
    BASELINE_CYCLES,
    CLASSIFICATION_BUNDLE_PATH,
    CLASSIFICATION_EXPECTED_N_FEATURES,
    CLASSIFICATION_EXPECTED_SHA256,
    CLASSIFICATION_EXPECTED_THRESHOLD,
    ROLL_WINDOW,
    TREND_MIN_PERIODS,
    TREND_WINDOW,
    verify_artifact,
)

REQUIRED_BUNDLE_KEYS = (
    "model",
    "operating_setting_scaler",
    "operating_regime_kmeans",
    "regime_normalisation_params",
    "common_sensors_14",
    "feature_names",
    "frozen_threshold",
)


@lru_cache(maxsize=2)
def load_classification_model(verify_hash: bool = True) -> dict:
    """Load and cache the frozen unified classification deployment bundle."""
    path = verify_artifact(
        CLASSIFICATION_BUNDLE_PATH,
        expected_sha256=CLASSIFICATION_EXPECTED_SHA256,
        verify_hash=verify_hash,
    )
    bundle = joblib.load(path)
    if not isinstance(bundle, dict):
        raise TypeError(f"Expected dict bundle at {path}, got {type(bundle).__name__}")

    missing_keys = [k for k in REQUIRED_BUNDLE_KEYS if k not in bundle]
    if missing_keys:
        raise KeyError(f"Classification bundle missing required keys: {missing_keys}")

    feature_names = list(bundle["feature_names"])
    if len(feature_names) != CLASSIFICATION_EXPECTED_N_FEATURES:
        raise ValueError(
            f"Expected {CLASSIFICATION_EXPECTED_N_FEATURES} classification features, got {len(feature_names)}."
        )

    thr = float(bundle["frozen_threshold"])
    if not np.isclose(thr, CLASSIFICATION_EXPECTED_THRESHOLD, atol=1e-9):
        raise ValueError(
            f"Unexpected frozen threshold in bundle: expected {CLASSIFICATION_EXPECTED_THRESHOLD}, got {thr}."
        )

    return bundle


def _run_classification_inference(df_sorted: pd.DataFrame, bundle: dict) -> pd.DataFrame:
    """Run exact frozen Branch B preprocessing and XGBoost probability inference."""
    sensors = list(bundle["common_sensors_14"])
    feature_names = list(bundle["feature_names"])
    cfg = bundle.get("preprocessing_config", {})
    thr = float(bundle["frozen_threshold"])

    df_norm, regimes = apply_regime_normalisation(
        df_sorted=df_sorted,
        op_scaler=bundle["operating_setting_scaler"],
        op_kmeans=bundle["operating_regime_kmeans"],
        reg_params=bundle["regime_normalisation_params"],
        sensors=sensors,
    )
    X = build_causal_trend_features(
        df_sensors=df_norm,
        sensors=sensors,
        feature_names=feature_names,
        phys_raw_df=df_sorted,  # hpc_temp_rise MUST be raw physical s3 - s2
        roll_window=int(cfg.get("roll_window", ROLL_WINDOW)),
        trend_window=int(cfg.get("trend_window", TREND_WINDOW)),
        trend_min_periods=int(cfg.get("trend_min_periods", TREND_MIN_PERIODS)),
        baseline_cycles=int(cfg.get("baseline_cycles", BASELINE_CYCLES)),
    )

    # Enforce exact feature ordering from bundle
    X = X[feature_names]
    probs = bundle["model"].predict_proba(X)[:, 1].astype(np.float64)
    if not np.isfinite(probs).all():
        raise ValueError("Non-finite probability encountered in classification inference.")
    alerts = (probs >= thr).astype(np.int64)

    return pd.DataFrame({
        "unit": df_sorted["unit"].to_numpy(dtype=np.int64),
        "time_cycles": df_sorted["time_cycles"].to_numpy(dtype=np.int64),
        "failure_probability": probs,
        "threshold": thr,
        "failure_alert": alerts,
        "regime": regimes,
    })


def predict_failure_probability(engine_df: pd.DataFrame, bundle: dict | None = None) -> Dict[str, object]:
    """Predict failure-within-30-cycles probability for a single engine's full history."""
    df_sorted = validate_engine_df(engine_df, allow_multiple_engines=False)
    loaded = load_classification_model() if bundle is None else bundle
    preds = _run_classification_inference(df_sorted, loaded)
    last = preds.iloc[-1]
    thr = float(loaded["frozen_threshold"])

    return {
        "pipeline": "classification",
        "model_name": str(loaded.get("model_name", "Unified Branch B XGBoost")),
        "model_version": str(loaded.get("model_version", "unknown")),
        "target": str(loaded.get("target", "failure_within_30 = 1 if RUL <= 30 else 0")),
        "unit": int(last["unit"]),
        "n_cycles": int(len(preds)),
        "n_features": int(len(loaded["feature_names"])),
        "threshold": thr,
        "threshold_criterion": str(loaded.get("threshold_criterion", "")),
        "cycle_predictions": preds,
        "latest": {
            "unit": int(last["unit"]),
            "time_cycles": int(last["time_cycles"]),
            "failure_probability": float(last["failure_probability"]),
            "threshold": thr,
            "failure_alert": int(last["failure_alert"]),
            "regime": int(last["regime"]),
        },
    }


def predict_failure_probability_batch(df: pd.DataFrame, bundle: dict | None = None) -> pd.DataFrame:
    """Predict failure probabilities across multiple engines while keeping histories strictly isolated."""
    df_sorted = validate_engine_df(df, allow_multiple_engines=True)
    loaded = load_classification_model() if bundle is None else bundle
    return _run_classification_inference(df_sorted, loaded)

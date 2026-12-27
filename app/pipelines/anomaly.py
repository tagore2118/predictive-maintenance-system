"""Pipeline 2: Unified Anomaly Detection (Method C Independent Calibration LODO IF).

Selects the exact dataset-matched Method C LODO Isolation Forest bundle:
    Models/Anomaly_Detection/Protocol_B_Calibration_Audit/
        LODO_FD00{1..4}__MethodC_IndepCal__Isolation_Forest.joblib

Each bundle contains its own Branch B preprocessing (op_scaler, op_kmeans, reg_params),
feature_pipeline (SimpleImputer + StandardScaler), IsolationForest detector, exact
28-feature schema, and frozen independent calibration thresholds (cal_p99, cal_p995).

IMPORTANT: Anomaly scores measure statistical deviation from the experimental
cycles 1..30 healthy-reference assumption (higher = more anomalous).
They are NOT failure probabilities.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Dict

import joblib
import numpy as np
import pandas as pd

from .common_features import (
    apply_regime_normalisation,
    build_causal_anomaly_features,
    validate_engine_df,
)
from .config import (
    ANOMALY_BUNDLE_PATHS,
    ANOMALY_EXPECTED_N_FEATURES,
    ANOMALY_EXPECTED_SHA256,
    ANOMALY_SUPPORTED_THRESHOLDS,
    ROLL_WINDOW,
    SENSORS_14,
    normalize_dataset_id,
    verify_artifact,
)

REQUIRED_BUNDLE_KEYS = (
    "branch_b_prep",
    "feature_pipeline",
    "detector",
    "feature_names",
    "thresholds",
    "held_out_dataset",
)
SCORE_INTERPRETATION = (
    "Statistical deviation score from healthy reference (cycles 1-30); "
    "higher = more anomalous. NOT a failure probability."
)


@lru_cache(maxsize=8)
def load_anomaly_model(dataset_id: str, verify_hash: bool = True) -> dict:
    """Load and cache the frozen Method C LODO Isolation Forest bundle for dataset_id."""
    ds = normalize_dataset_id(dataset_id)
    path = verify_artifact(
        ANOMALY_BUNDLE_PATHS[ds],
        expected_sha256=ANOMALY_EXPECTED_SHA256[ds],
        verify_hash=verify_hash,
    )
    bundle = joblib.load(path)
    if not isinstance(bundle, dict):
        raise TypeError(f"Expected dict bundle at {path}, got {type(bundle).__name__}")

    missing_keys = [k for k in REQUIRED_BUNDLE_KEYS if k not in bundle]
    if missing_keys:
        raise KeyError(f"Anomaly bundle for {ds} missing required keys: {missing_keys}")

    if str(bundle["held_out_dataset"]).strip().upper() != ds:
        raise ValueError(
            f"Bundle dataset mismatch: requested {ds}, bundle held_out_dataset={bundle['held_out_dataset']!r}"
        )

    prep = bundle["branch_b_prep"]
    for pk in ("op_scaler", "op_kmeans", "reg_params"):
        if pk not in prep:
            raise KeyError(f"Anomaly bundle branch_b_prep for {ds} missing key '{pk}'.")

    feature_names = list(bundle["feature_names"])
    if len(feature_names) != ANOMALY_EXPECTED_N_FEATURES:
        raise ValueError(
            f"Expected {ANOMALY_EXPECTED_N_FEATURES} anomaly features for {ds}, got {len(feature_names)}."
        )

    for tk in ANOMALY_SUPPORTED_THRESHOLDS:
        if tk not in bundle["thresholds"]:
            raise KeyError(f"Anomaly bundle for {ds} missing frozen threshold '{tk}'.")

    return {
        **bundle,
        "_bundle_path": str(path),
        "_bundle_name": path.name,
        "_dataset_id": ds,
    }


def _run_anomaly_scoring(
    df_sorted: pd.DataFrame,
    bundle: dict,
    threshold_key: str,
) -> pd.DataFrame:
    """Run exact frozen Method C Branch B preprocessing and IF anomaly scoring."""
    if threshold_key not in ANOMALY_SUPPORTED_THRESHOLDS:
        raise ValueError(
            f"Unsupported threshold_key={threshold_key!r}. Must be one of {ANOMALY_SUPPORTED_THRESHOLDS}."
        )

    prep = bundle["branch_b_prep"]
    feature_names = list(bundle["feature_names"])
    thr = float(bundle["thresholds"][threshold_key])

    df_norm, regimes = apply_regime_normalisation(
        df_sorted=df_sorted,
        op_scaler=prep["op_scaler"],
        op_kmeans=prep["op_kmeans"],
        reg_params=prep["reg_params"],
        sensors=SENSORS_14,
    )
    X = build_causal_anomaly_features(
        df_norm=df_norm,
        sensors=SENSORS_14,
        feature_names=feature_names,
        roll_window=ROLL_WINDOW,
    )

    # Exact frozen feature pipeline (SimpleImputer -> StandardScaler) and score direction
    X_scaled = bundle["feature_pipeline"].transform(X[feature_names])
    scores = (-bundle["detector"].score_samples(X_scaled)).astype(np.float64)
    if not np.isfinite(scores).all():
        raise ValueError("Non-finite anomaly score encountered during Isolation Forest scoring.")

    flags = (scores >= thr).astype(np.int64)

    return pd.DataFrame({
        "unit": df_sorted["unit"].to_numpy(dtype=np.int64),
        "time_cycles": df_sorted["time_cycles"].to_numpy(dtype=np.int64),
        "anomaly_score": scores,
        "threshold": thr,
        "anomaly_flag": flags,
        "regime": regimes,
    })


def score_anomalies(
    engine_df: pd.DataFrame,
    dataset_id: str,
    threshold_key: str = "cal_p99",
    bundle: dict | None = None,
) -> Dict[str, object]:
    """Score anomalies for a single engine's full history using its dataset-matched Method C bundle."""
    ds = normalize_dataset_id(dataset_id)
    if threshold_key not in ANOMALY_SUPPORTED_THRESHOLDS:
        raise ValueError(
            f"Unsupported threshold_key={threshold_key!r}. Must be one of {ANOMALY_SUPPORTED_THRESHOLDS}."
        )
    df_sorted = validate_engine_df(engine_df, allow_multiple_engines=False)
    loaded = load_anomaly_model(ds) if bundle is None else bundle

    # Safety check: never mix a bundle from another dataset
    if str(loaded["held_out_dataset"]).strip().upper() != ds:
        raise ValueError(
            f"Refusing to mix anomaly bundle ({loaded['held_out_dataset']}) with dataset_id={ds}."
        )

    scored = _run_anomaly_scoring(df_sorted, loaded, threshold_key)
    last = scored.iloc[-1]
    thr = float(loaded["thresholds"][threshold_key])
    avail_thr = {k: float(loaded["thresholds"][k]) for k in ANOMALY_SUPPORTED_THRESHOLDS}

    return {
        "pipeline": "anomaly_detection",
        "dataset_id": ds,
        "algorithm": str(loaded.get("algorithm", "Isolation Forest")),
        "protocol": str(loaded.get("protocol", "MethodC_IndepCal")),
        "bundle_name": str(loaded.get("_bundle_name", "")),
        "unit": int(last["unit"]),
        "n_cycles": int(len(scored)),
        "n_features": int(len(loaded["feature_names"])),
        "score_direction": "higher = more anomalous (-score_samples)",
        "score_interpretation": SCORE_INTERPRETATION,
        "threshold_key": threshold_key,
        "threshold": thr,
        "available_thresholds": avail_thr,
        "cycle_scores": scored,
        "latest": {
            "unit": int(last["unit"]),
            "time_cycles": int(last["time_cycles"]),
            "anomaly_score": float(last["anomaly_score"]),
            "threshold": thr,
            "anomaly_flag": int(last["anomaly_flag"]),
            "regime": int(last["regime"]),
        },
    }


def score_anomalies_batch(
    df: pd.DataFrame,
    dataset_id: str,
    threshold_key: str = "cal_p99",
    bundle: dict | None = None,
) -> pd.DataFrame:
    """Score anomalies across multiple engines while keeping rolling histories isolated per engine."""
    ds = normalize_dataset_id(dataset_id)
    if threshold_key not in ANOMALY_SUPPORTED_THRESHOLDS:
        raise ValueError(
            f"Unsupported threshold_key={threshold_key!r}. Must be one of {ANOMALY_SUPPORTED_THRESHOLDS}."
        )
    df_sorted = validate_engine_df(df, allow_multiple_engines=True)
    loaded = load_anomaly_model(ds) if bundle is None else bundle
    if str(loaded["held_out_dataset"]).strip().upper() != ds:
        raise ValueError(
            f"Refusing to mix anomaly bundle ({loaded['held_out_dataset']}) with dataset_id={ds}."
        )
    return _run_anomaly_scoring(df_sorted, loaded, threshold_key)

"""Pure read-only input validation and causal feature engineering helpers.

No .fit(), .fit_transform(), or .fit_predict() calls exist anywhere in this module.
Each ML pipeline passes its own exact sensor list, preprocessing objects, and
feature schema — no single feature schema is forced across pipelines.
"""

from __future__ import annotations

from typing import Dict, Sequence, Tuple

import numpy as np
import pandas as pd

from .config import (
    BASELINE_CYCLES,
    FORBIDDEN_FEATURE_COLUMNS,
    REQUIRED_RAW_COLUMNS,
    ROLL_WINDOW,
    SETTING_COLS,
    TREND_MIN_PERIODS,
    TREND_WINDOW,
)


def validate_engine_df(
    engine_df: pd.DataFrame,
    allow_multiple_engines: bool = False,
) -> pd.DataFrame:
    """Validate raw NASA C-MAPSS input dataframe and return a chronologically sorted copy.

    Enforces:
    - Non-empty pandas DataFrame
    - Presence of all 26 required columns (unit, time_cycles, setting_1..3, s1..s21)
    - Numeric, finite (no NaN/Inf) values in all required columns
    - Positive integer operating cycles and unique (unit, time_cycles) pairs
    - Single engine when allow_multiple_engines=False (engine-level inference default)
    """
    if not isinstance(engine_df, pd.DataFrame):
        raise TypeError(f"Expected pandas.DataFrame, got {type(engine_df).__name__}")
    if engine_df.empty:
        raise ValueError("Input engine_df is empty; at least one cycle record is required.")

    missing = [col for col in REQUIRED_RAW_COLUMNS if col not in engine_df.columns]
    if missing:
        raise ValueError(f"Input engine_df is missing required columns: {missing}")

    df = engine_df[list(REQUIRED_RAW_COLUMNS)].copy()

    # Check numeric conversion and finiteness for all required columns
    for col in REQUIRED_RAW_COLUMNS:
        series = pd.to_numeric(df[col], errors="coerce")
        if series.isna().any():
            raise ValueError(f"Column '{col}' contains non-numeric or missing (NaN) values.")
        arr = series.to_numpy(dtype=np.float64)
        if not np.isfinite(arr).all():
            raise ValueError(f"Column '{col}' contains infinite values.")
        df[col] = arr

    # Validate integer unit & positive integer time_cycles
    if not np.all(np.equal(np.mod(df["unit"].to_numpy(), 1.0), 0.0)):
        raise ValueError("Column 'unit' must contain integer engine IDs.")
    df["unit"] = df["unit"].astype(np.int64)

    if not np.all(np.equal(np.mod(df["time_cycles"].to_numpy(), 1.0), 0.0)):
        raise ValueError("Column 'time_cycles' must contain integer operating cycle numbers.")
    df["time_cycles"] = df["time_cycles"].astype(np.int64)

    if (df["time_cycles"] < 1).any():
        raise ValueError("Column 'time_cycles' must contain strictly positive integers (>= 1).")

    if not allow_multiple_engines and df["unit"].nunique() != 1:
        units = sorted(df["unit"].unique().tolist())
        raise ValueError(
            f"Expected records for exactly 1 engine, got {len(units)} engines ({units[:10]}). "
            "Never mix records from different engines in a single engine-level prediction."
        )

    # Sort chronologically per engine and verify no duplicate (unit, time_cycles)
    df = df.sort_values(["unit", "time_cycles"], kind="mergesort").reset_index(drop=True)
    if df.duplicated(subset=["unit", "time_cycles"]).any():
        dup = df.loc[df.duplicated(subset=["unit", "time_cycles"], keep=False), ["unit", "time_cycles"]].head(5)
        raise ValueError(f"Duplicate (unit, time_cycles) records detected:\n{dup}")

    return df


def apply_regime_normalisation(
    df_sorted: pd.DataFrame,
    op_scaler,
    op_kmeans,
    reg_params: Dict[str, dict],
    sensors: Sequence[str],
) -> Tuple[pd.DataFrame, np.ndarray]:
    """Apply frozen Branch B operating-condition-aware z-score normalisation.

    Does not mutate df_sorted and does not fit any preprocessing object.
    Handles both integer and string regime keys in reg_params.
    """
    out = df_sorted.copy()
    setting_cols = list(SETTING_COLS)
    X_op = op_scaler.transform(out[setting_cols])
    regimes = op_kmeans.predict(X_op).astype(np.int64)
    out["regime"] = regimes

    for s in sensors:
        if s not in reg_params:
            raise KeyError(f"Missing sensor '{s}' in regime normalisation parameters.")
        means_map = {int(k): float(v) for k, v in reg_params[s]["means"].items()}
        stds_map = {int(k): float(v) for k, v in reg_params[s]["stds"].items()}
        m_arr = out["regime"].map(means_map).to_numpy(dtype=np.float64)
        sd_arr = out["regime"].map(stds_map).to_numpy(dtype=np.float64)
        if not np.isfinite(m_arr).all() or not np.isfinite(sd_arr).all() or (sd_arr <= 0.0).any():
            raise ValueError(f"Invalid regime normalisation parameters encountered for sensor '{s}'.")
        out[s] = (out[s].to_numpy(dtype=np.float64) - m_arr) / sd_arr

    return out, regimes


def build_causal_trend_features(
    df_sensors: pd.DataFrame,
    sensors: Sequence[str],
    feature_names: Sequence[str],
    phys_raw_df: pd.DataFrame | None = None,
    roll_window: int = ROLL_WINDOW,
    trend_window: int = TREND_WINDOW,
    trend_min_periods: int = TREND_MIN_PERIODS,
    baseline_cycles: int = BASELINE_CYCLES,
) -> pd.DataFrame:
    """Build exact 72-feature (14 sensors) or 82-feature (16 sensors) causal matrix.

    Reproduces verified notebook formulas:
    - hpc_temp_rise = raw physical (s3 - s2) computed BEFORE regime normalisation
      when phys_raw_df is supplied (Branch B).
    - *_rmean10: causal rolling mean (window=10, min_periods=1)
    - *_rstd10: causal rolling std (window=10, min_periods=2, fillna=0.0)
    - *_slope20: causal rolling OLS slope (window=20, min_periods=5, fillna=0.0)
    - *_dbase: *_rmean10 - cumulative mean of sensor over cycles <= 10 (per engine)
    """
    sensor_list = list(sensors)
    feat_list = list(feature_names)
    expected_set = set(feat_list)

    forbidden_hits = expected_set & FORBIDDEN_FEATURE_COLUMNS
    if forbidden_hits:
        raise ValueError(f"Forbidden non-feature columns found in schema: {sorted(forbidden_hits)}")

    out = df_sensors.sort_values(["unit", "time_cycles"], kind="mergesort").reset_index(drop=True).copy()

    # Physical hpc_temp_rise = s3 - s2 BEFORE z-score normalisation for Branch B
    if phys_raw_df is not None:
        phys = phys_raw_df.sort_values(["unit", "time_cycles"], kind="mergesort").reset_index(drop=True)
        if not (
            (phys["unit"].to_numpy() == out["unit"].to_numpy()).all()
            and (phys["time_cycles"].to_numpy() == out["time_cycles"].to_numpy()).all()
        ):
            raise ValueError("phys_raw_df alignment mismatch with normalised dataframe.")
        out["hpc_temp_rise"] = phys["s3"].to_numpy(dtype=np.float64) - phys["s2"].to_numpy(dtype=np.float64)
    else:
        out["hpc_temp_rise"] = out["s3"].to_numpy(dtype=np.float64) - out["s2"].to_numpy(dtype=np.float64)

    # Causal rolling mean & std per engine
    grp = out.groupby("unit")[sensor_list]
    rmean = grp.rolling(roll_window, min_periods=1).mean().reset_index(level=0, drop=True).loc[out.index]
    rstd = grp.rolling(roll_window, min_periods=2).std().reset_index(level=0, drop=True).loc[out.index].fillna(0.0)
    rmean.columns = [f"{c}_rmean{roll_window}" for c in sensor_list]
    rstd.columns = [f"{c}_rstd{roll_window}" for c in sensor_list]
    out = pd.concat([out, rmean, rstd], axis=1)

    # Causal rolling OLS slope over trend_window (min_periods=trend_min_periods)
    t = out["time_cycles"].astype(np.float64)
    tmp = pd.DataFrame({"unit": out["unit"], "t": t, "t2": t * t}, index=out.index)
    for c in sensor_list:
        val = out[c].astype(np.float64)
        tmp[c] = val
        tmp[f"{c}__xt"] = val * t
    vcols = [c for c in tmp.columns if c != "unit"]
    m = (
        tmp.groupby("unit")[vcols]
        .rolling(trend_window, min_periods=trend_min_periods)
        .mean()
        .reset_index(level=0, drop=True)
        .loc[out.index]
    )
    var_t = m["t2"] - m["t"] ** 2
    slopes = {}
    for c in sensor_list:
        raw_slope = (m[f"{c}__xt"] - m["t"] * m[c]) / var_t
        slopes[f"{c}_slope{trend_window}"] = raw_slope.replace([np.inf, -np.inf], np.nan).fillna(0.0)
    out = pd.concat([out, pd.DataFrame(slopes, index=out.index)], axis=1)

    # Causal baseline delta: require initial baseline cycles (time_cycles <= baseline_cycles)
    in_base = out["time_cycles"] <= baseline_cycles
    n_seen = in_base.astype(int).groupby(out["unit"]).cumsum()
    if (n_seen <= 0).any():
        bad_units = sorted(out.loc[n_seen <= 0, "unit"].unique().tolist())
        raise ValueError(
            f"Baseline delta (*_dbase) requires engine history starting within cycles 1..{baseline_cycles}. "
            f"Missing baseline cycles for unit(s): {bad_units[:10]}."
        )
    deltas = {}
    for c in sensor_list:
        base_mean = out[c].where(in_base, 0.0).groupby(out["unit"]).cumsum() / n_seen
        deltas[f"{c}_dbase"] = out[f"{c}_rmean{roll_window}"] - base_mean
    out = pd.concat([out, pd.DataFrame(deltas, index=out.index)], axis=1)

    missing_feats = [c for c in feat_list if c not in out.columns]
    if missing_feats:
        raise ValueError(f"Engineered feature matrix missing expected columns: {missing_feats}")

    X = out[feat_list].copy()
    arr = X.to_numpy(dtype=np.float64)
    if not np.isfinite(arr).all():
        raise ValueError("NaN or Inf detected in engineered feature matrix.")
    return X


def build_causal_anomaly_features(
    df_norm: pd.DataFrame,
    sensors: Sequence[str],
    feature_names: Sequence[str],
    roll_window: int = ROLL_WINDOW,
) -> pd.DataFrame:
    """Build exact 28-feature causal matrix for Unified Anomaly Detection (Branch B).

    Features: 14 regime-normalised common sensors + 14 causal *_rmean10 (min_periods=1).
    """
    sensor_list = list(sensors)
    feat_list = list(feature_names)
    forbidden_hits = set(feat_list) & FORBIDDEN_FEATURE_COLUMNS
    if forbidden_hits:
        raise ValueError(f"Forbidden non-feature columns found in anomaly schema: {sorted(forbidden_hits)}")

    out = df_norm.sort_values(["unit", "time_cycles"], kind="mergesort").reset_index(drop=True).copy()
    rmean = (
        out.groupby("unit")[sensor_list]
        .rolling(roll_window, min_periods=1)
        .mean()
        .reset_index(level=0, drop=True)
        .loc[out.index]
    )
    rmean.columns = [f"{s}_rmean{roll_window}" for s in sensor_list]
    combined = pd.concat([out[sensor_list], rmean], axis=1)

    missing_feats = [c for c in feat_list if c not in combined.columns]
    if missing_feats:
        raise ValueError(f"Anomaly feature matrix missing expected columns: {missing_feats}")

    X = combined[feat_list].copy()
    arr = X.to_numpy(dtype=np.float64)
    if not np.isfinite(arr).all():
        raise ValueError("NaN or Inf detected in anomaly feature matrix.")
    return X

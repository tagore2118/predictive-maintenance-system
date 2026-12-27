"""Sidebar navigation, dataset selector, data source input, and engine picker."""

from __future__ import annotations

from io import BytesIO
from typing import Any, Dict, List

import pandas as pd
import streamlit as st

from app.pipelines.common_features import validate_engine_df
from app.pipelines.config import (
    ANOMALY_SUPPORTED_THRESHOLDS,
    RAW_DATA_DIR,
    REQUIRED_RAW_COLUMNS,
    SUPPORTED_DATASETS,
)

NAV_PAGES: List[str] = [
    "Dashboard Overview",
    "Classification",
    "Anomaly Detection",
    "RUL Prediction",
    "About Project",
]

DATASET_DESCRIPTIONS: Dict[str, str] = {
    "FD001": "1 operating condition · 1 fault mode (HPC degradation)",
    "FD002": "6 operating conditions · 1 fault mode (HPC degradation)",
    "FD003": "1 operating condition · 2 fault modes (HPC & fan)",
    "FD004": "6 operating conditions · 2 fault modes (HPC & fan)",
}


@st.cache_data(max_entries=8, show_spinner=False)
def load_sample_test_dataset(dataset_id: str) -> pd.DataFrame:
    """Load and validate an official NASA C-MAPSS test dataset from disk."""
    path = RAW_DATA_DIR / f"test_{dataset_id}.txt"
    if not path.exists():
        raise FileNotFoundError(
            f"Sample NASA test file not found at {path}. Upload a CSV file instead."
        )
    df = pd.read_csv(path, sep=r"\s+", header=None, names=list(REQUIRED_RAW_COLUMNS))
    return validate_engine_df(df, allow_multiple_engines=True)


@st.cache_data(max_entries=16, show_spinner=False)
def parse_uploaded_csv(file_bytes: bytes) -> pd.DataFrame:
    """Parse and strictly validate uploaded CSV engine sensor history bytes."""
    if not file_bytes or len(file_bytes.strip()) == 0:
        raise ValueError("Uploaded CSV file is empty.")
    try:
        df = pd.read_csv(BytesIO(file_bytes))
    except Exception as exc:
        raise ValueError(f"Could not parse CSV file: {exc}") from exc
    if df.empty:
        raise ValueError("Uploaded CSV contains headers only and zero data rows.")
    return validate_engine_df(df, allow_multiple_engines=True)


def render_sidebar() -> Dict[str, Any]:
    """Render sidebar controls and return current navigation & validated engine selection."""
    with st.sidebar:
        st.markdown("### :material/precision_manufacturing: Predictive Maintenance")
        st.caption("NASA C-MAPSS · 3 Independent ML Pipelines")

        page = st.radio(
            "Navigation",
            options=NAV_PAGES,
            index=0,
            key="nav_page",
        )

        # Dataset selector (explicit — never silently assumed)
        dataset_id = st.selectbox(
            "Dataset profile (required for anomaly & RUL)",
            options=list(SUPPORTED_DATASETS),
            index=0,
            key="selected_dataset",
            help=(
                "Select the C-MAPSS dataset profile matching your engine's operating conditions "
                "and fault-mode family. This selects the matching Method C Isolation Forest "
                "anomaly model and dataset-specific XGBoost RUL model. Classification always "
                "uses the single unified 72-feature model."
            ),
        )
        st.caption(DATASET_DESCRIPTIONS[dataset_id])

        # Method C calibration threshold selector
        threshold_key = st.segmented_control(
            "Anomaly threshold (Method C)",
            options=list(ANOMALY_SUPPORTED_THRESHOLDS),
            default="cal_p99",
            key="anomaly_threshold_key",
            help=(
                "Empirical independent-calibration threshold from the selected dataset's "
                "Method C Isolation Forest bundle. cal_p995 is stricter (fewer alerts)."
            ),
        )
        if threshold_key not in ANOMALY_SUPPORTED_THRESHOLDS:
            threshold_key = "cal_p99"

        # Data source selection
        data_source = st.radio(
            "Input data source",
            options=["Sample NASA test file", "Upload CSV file"],
            index=0,
            key="data_source",
        )

        full_df: pd.DataFrame | None = None
        selected_unit: int | None = None
        engine_df: pd.DataFrame | None = None
        data_error: str | None = None
        source_label: str = ""

        if data_source == "Upload CSV file":
            uploaded = st.file_uploader(
                "Upload engine sensor CSV",
                type=["csv"],
                key="uploaded_csv",
                help=(
                    "Required columns (26): unit, time_cycles, setting_1..3, s1..s21. "
                    "Must be numeric with no NaN/Inf values and start within cycles 1..10."
                ),
            )
            if uploaded is not None:
                try:
                    full_df = parse_uploaded_csv(uploaded.getvalue())
                    source_label = f"Uploaded: {uploaded.name}"
                except Exception as exc:
                    data_error = str(exc)
        else:
            try:
                full_df = load_sample_test_dataset(dataset_id)
                source_label = f"NASA test_{dataset_id}.txt"
            except Exception as exc:
                data_error = str(exc)

        if full_df is not None and not full_df.empty:
            units = sorted(int(u) for u in full_df["unit"].unique().tolist())
            selected_unit = st.selectbox(
                f"Engine ID ({len(units)} available)",
                options=units,
                index=0,
                key="selected_unit",
                help="Predictions always run on one engine's isolated chronological history.",
            )
            engine_df = (
                full_df.loc[full_df["unit"] == selected_unit]
                .sort_values("time_cycles", kind="mergesort")
                .reset_index(drop=True)
            )
            st.caption(
                f"Loaded engine **{selected_unit}** · **{len(engine_df)}** cycles "
                f"(cycles {int(engine_df['time_cycles'].min())}–{int(engine_df['time_cycles'].max())})"
            )

        with st.expander("Required CSV format", icon=":material/help:"):
            st.caption(
                "26 numeric columns, zero NaN/Inf, unique `(unit, time_cycles)`, "
                "and baseline cycles `<= 10` included per engine:"
            )
            st.code(", ".join(REQUIRED_RAW_COLUMNS), language=None)

    return {
        "page": page,
        "dataset_id": dataset_id,
        "threshold_key": threshold_key,
        "data_source": data_source,
        "source_label": source_label,
        "full_df": full_df,
        "selected_unit": selected_unit,
        "engine_df": engine_df,
        "data_error": data_error,
    }

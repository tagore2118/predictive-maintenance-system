"""PREDICTIVE MAINTENANCE SYSTEM — NASA C-MAPSS Streamlit Dashboard.

Integrates three strictly independent, verified inference pipelines:
1. Classification: Unified Branch B XGBoost (72 features, frozen threshold 0.735)
2. Anomaly Detection: Method C IndepCal LODO Isolation Forest (28 features)
3. RUL Prediction: Dataset-specific FD001-FD004 XGBoost regressors (72/82 features, cap=125)

Launch locally:
    python -m streamlit run app/streamlit_app.py
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict

import pandas as pd
import streamlit as st

# Ensure project root is importable when launched via `streamlit run app/streamlit_app.py`
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.components import (
    plot_anomaly_scores,
    plot_failure_probability,
    plot_health_summary_gauges,
    plot_rul_trend,
    plot_sensor_trends,
    render_anomaly_metrics,
    render_classification_metrics,
    render_overview_header_metrics,
    render_rul_metrics,
    render_sidebar,
)
from app.pipelines.anomaly import load_anomaly_model, score_anomalies
from app.pipelines.classification import load_classification_model, predict_failure_probability
from app.pipelines.config import (
    ANOMALY_BUNDLE_PATHS,
    CLASSIFICATION_BUNDLE_PATH,
    CLASSIFICATION_EXPECTED_THRESHOLD,
    RUL_CAP,
    RUL_CONFIGS,
    SENSORS_14,
    SENSORS_16,
)
from app.pipelines.rul import load_rul_model, predict_rul

# Page configuration MUST be the first Streamlit call
st.set_page_config(
    page_title="Predictive Maintenance System · NASA C-MAPSS",
    page_icon=":material/precision_manufacturing:",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==============================================================================
# CACHED MODEL LOADERS (@st.cache_resource — frozen bundles, loaded once)
# ==============================================================================
@st.cache_resource(show_spinner="Loading unified classification model...")
def get_classification_bundle() -> dict:
    return load_classification_model(verify_hash=True)


@st.cache_resource(show_spinner="Loading Method C anomaly detection model...")
def get_anomaly_bundle(dataset_id: str) -> dict:
    return load_anomaly_model(dataset_id, verify_hash=True)


@st.cache_resource(show_spinner="Loading dataset-specific RUL model...")
def get_rul_bundle(dataset_id: str) -> dict:
    return load_rul_model(dataset_id, verify_hash=True)


# ==============================================================================
# HELPER FUNCTIONS (per-engine inference, never cached across engines/datasets)
# ==============================================================================
def _run_cls(engine_df: pd.DataFrame) -> Dict[str, object]:
    bundle = get_classification_bundle()
    return predict_failure_probability(engine_df, bundle=bundle)


def _run_anom(engine_df: pd.DataFrame, dataset_id: str, threshold_key: str) -> Dict[str, object]:
    bundle = get_anomaly_bundle(dataset_id)
    return score_anomalies(engine_df, dataset_id=dataset_id, threshold_key=threshold_key, bundle=bundle)


def _run_rul(engine_df: pd.DataFrame, dataset_id: str) -> Dict[str, object]:
    bundle = get_rul_bundle(dataset_id)
    return predict_rul(engine_df, dataset_id=dataset_id, bundle=bundle)


def _render_no_data_state(data_error: str | None) -> None:
    if data_error:
        st.error(f"Input data validation failed: {data_error}", icon=":material/error:")
    else:
        st.info(
            "Upload a valid CSV file in the sidebar or switch to **Sample NASA test file** to begin.",
            icon=":material/upload:",
        )


def _handle_baseline_error(exc: Exception) -> None:
    msg = str(exc)
    if "cycles 1..10" in msg or "baseline" in msg.lower():
        st.error(
            f"Missing initial baseline cycles: {msg}\n\n"
            "Upload the engine's complete cycle history starting within cycles 1–10 so "
            "`*_dbase` degradation features can be computed faithfully.",
            icon=":material/warning:",
        )
    else:
        st.error(f"Inference error: {msg}", icon=":material/error:")


# ==============================================================================
# PAGE RENDERERS
# ==============================================================================
def render_overview_page(ctx: Dict[str, object]) -> None:
    engine_df: pd.DataFrame | None = ctx["engine_df"]
    dataset_id: str = ctx["dataset_id"]
    threshold_key: str = ctx["threshold_key"]
    source_label: str = ctx["source_label"]

    if engine_df is None:
        _render_no_data_state(ctx["data_error"])
        return

    st.caption(f"Source: `{source_label}` · Three strictly independent ML pipelines evaluated separately.")

    render_overview_header_metrics(
        dataset_id=dataset_id,
        unit=int(ctx["selected_unit"]),
        n_cycles=int(len(engine_df)),
        latest_cycle=int(engine_df["time_cycles"].max()),
    )

    cls_res = None
    anom_res = None
    rul_res = None
    cls_err = anom_err = rul_err = None

    with st.spinner("Running all three independent pipelines on the selected engine..."):
        try:
            cls_res = _run_cls(engine_df)
        except Exception as exc:
            cls_err = exc
        try:
            anom_res = _run_anom(engine_df, dataset_id, threshold_key)
        except Exception as exc:
            anom_err = exc
        try:
            rul_res = _run_rul(engine_df, dataset_id)
        except Exception as exc:
            rul_err = exc

    # Side-by-side summary gauges when all 3 succeed
    if cls_res and anom_res and rul_res:
        with st.container(border=True):
            st.subheader("Machine health summary (latest cycle)", anchor=False)
            st.caption(
                "Each indicator runs on its own independent model, feature schema, and scale. "
                "Anomaly score is a statistical deviation measure — **not** a failure probability."
            )
            st.plotly_chart(
                plot_health_summary_gauges(
                    cls_res["latest"],
                    anom_res["latest"],
                    threshold_key,
                    rul_res["latest"],
                    rul_cap=int(rul_res["rul_cap"]),
                ),
                width="stretch",
            )

    # Separate cards for each independent pipeline
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.markdown("#### :material/warning: Classification")
            st.caption("Unified Branch B XGBoost · `72` features")
            if cls_res:
                render_classification_metrics(cls_res)
                st.caption("Estimates probability of failure within 30 operating cycles.")
            else:
                _handle_baseline_error(cls_err)

    with col2:
        with st.container(border=True):
            st.markdown("#### :material/analytics: Anomaly detection")
            st.caption(f"Method C LODO IF (`{dataset_id}`) · `28` features")
            if anom_res:
                render_anomaly_metrics(anom_res)
                st.caption("Statistical deviation from cycles 1–30 reference (NOT a failure probability).")
            else:
                _handle_baseline_error(anom_err)

    with col3:
        with st.container(border=True):
            st.markdown("#### :material/schedule: RUL prediction")
            st.caption(f"XGBoost (`{dataset_id}`) · `{rul_res['n_features'] if rul_res else '-'}` features")
            if rul_res:
                render_rul_metrics(rul_res)
                st.caption("Remaining useful operating cycles (not calendar days).")
            else:
                _handle_baseline_error(rul_err)

    # Sensor history chart
    with st.container(border=True):
        st.subheader("Sensor history", anchor=False)
        available_sensors = list(SENSORS_16) if dataset_id in ("FD003", "FD004") else list(SENSORS_14)
        default_sensors = ["s2", "s3", "s4", "s11"]
        selected_sensors = st.multiselect(
            "Select sensors to plot",
            options=available_sensors,
            default=default_sensors,
            key="overview_sensors",
        )
        if selected_sensors:
            st.plotly_chart(
                plot_sensor_trends(engine_df, selected_sensors),
                width="stretch",
            )
        else:
            st.caption("Select at least one sensor above to display its history.")


def render_classification_page(ctx: Dict[str, object]) -> None:
    st.subheader(":material/warning: Machine failure prediction (classification)", anchor=False)
    st.write(
        "The **Unified Branch B XGBoost** classifier estimates whether the selected engine is "
        "within the **30-cycle failure-proximity region** (`failure_within_30 = 1` when `RUL <= 30`). "
        "A single frozen model (`72` common features) serves all four C-MAPSS profiles."
    )

    engine_df: pd.DataFrame | None = ctx["engine_df"]
    if engine_df is None:
        _render_no_data_state(ctx["data_error"])
        return

    try:
        with st.spinner("Computing failure-proximity probabilities..."):
            res = _run_cls(engine_df)
    except Exception as exc:
        _handle_baseline_error(exc)
        return

    render_classification_metrics(res)

    with st.container(border=True):
        st.plotly_chart(
            plot_failure_probability(res["cycle_predictions"], float(res["threshold"])),
            width="stretch",
        )
        st.caption(
            f"Model: `{res['model_name']}` (v{res['model_version']}) · "
            f"Frozen OOF threshold: **`{res['threshold']:.3f}`** · "
            f"Features: `{res['n_features']}` Branch B causal features "
            "(`hpc_temp_rise = raw s3 - s2` computed before regime z-score normalisation)."
        )

    with st.expander("View cycle-level classification table", icon=":material/table_chart:"):
        st.dataframe(
            res["cycle_predictions"],
            width="stretch",
            hide_index=True,
            column_config={
                "failure_probability": st.column_config.NumberColumn("Failure probability", format="%.4f"),
                "threshold": st.column_config.NumberColumn("Threshold", format="%.3f"),
                "failure_alert": st.column_config.NumberColumn("Alert (0/1)", format="%d"),
            },
        )


def render_anomaly_page(ctx: Dict[str, object]) -> None:
    dataset_id: str = ctx["dataset_id"]
    threshold_key: str = ctx["threshold_key"]

    st.subheader(":material/analytics: Unsupervised anomaly detection (Isolation Forest)", anchor=False)
    st.write(
        f"Uses the dataset-matched **Method C Independent Calibration LODO Isolation Forest** "
        f"bundle for **`{dataset_id}`** (`28` Branch B features: 14 regime-normalised sensors + "
        "14 causal `*_rmean10`). Switching the sidebar threshold toggles between frozen `cal_p99` "
        "and stricter `cal_p995` from this exact bundle."
    )

    st.warning(
        "**Scientific interpretation notice:** "
        "Higher anomaly score indicates greater statistical deviation from the experimental "
        "first-30-cycle healthy-reference assumption — it is **NOT** a failure probability. "
        "`RUL <= 30` was used only as a **proxy evaluation label**, not certified anomaly ground truth. "
        "`cal_p99` and `cal_p995` are empirical thresholds, not formal false-alarm guarantees.",
        icon=":material/info:",
    )

    engine_df: pd.DataFrame | None = ctx["engine_df"]
    if engine_df is None:
        _render_no_data_state(ctx["data_error"])
        return

    try:
        with st.spinner(f"Scoring anomalies with Method C {dataset_id} bundle..."):
            res = _run_anom(engine_df, dataset_id, threshold_key)
    except Exception as exc:
        _handle_baseline_error(exc)
        return

    render_anomaly_metrics(res)

    with st.container(border=True):
        st.plotly_chart(
            plot_anomaly_scores(res["cycle_scores"], float(res["threshold"]), threshold_key),
            width="stretch",
        )
        avail = res["available_thresholds"]
        st.caption(
            f"Bundle: `{res['bundle_name']}` · Score direction: `-score_samples(X)` (higher = more anomalous) · "
            f"Frozen thresholds: `cal_p99 = {avail['cal_p99']:.5f}`, `cal_p995 = {avail['cal_p995']:.5f}`."
        )

    with st.expander("View cycle-level anomaly scores table", icon=":material/table_chart:"):
        st.dataframe(
            res["cycle_scores"],
            width="stretch",
            hide_index=True,
            column_config={
                "anomaly_score": st.column_config.NumberColumn("Anomaly score", format="%.5f"),
                "threshold": st.column_config.NumberColumn("Threshold", format="%.5f"),
                "anomaly_flag": st.column_config.NumberColumn("Anomaly flag (0/1)", format="%d"),
            },
        )


def render_rul_page(ctx: Dict[str, object]) -> None:
    dataset_id: str = ctx["dataset_id"]

    st.subheader(":material/schedule: Remaining Useful Life (RUL) prediction", anchor=False)
    st.write(
        f"Uses the verified dataset-specific **XGBoost regressor** for **`{dataset_id}`**. "
        "RUL estimates remaining useful **operating cycles** (not calendar days). "
        f"The displayed clipped prediction applies the model's original cap of **`{RUL_CAP}` cycles**."
    )

    engine_df: pd.DataFrame | None = ctx["engine_df"]
    if engine_df is None:
        _render_no_data_state(ctx["data_error"])
        return

    try:
        with st.spinner(f"Predicting RUL with {dataset_id} XGBoost model..."):
            res = _run_rul(engine_df, dataset_id)
    except Exception as exc:
        _handle_baseline_error(exc)
        return

    render_rul_metrics(res)

    with st.container(border=True):
        st.plotly_chart(
            plot_rul_trend(res["cycle_predictions"], int(res["rul_cap"])),
            width="stretch",
        )
        st.caption(
            f"Model: `{res['model_name']}` · Branch: `{res['branch']}` · "
            f"Features: `{res['n_features']}` · Output unit: `{res['unit_label']}` · "
            "Strictly independent: anomaly scores are **never** used as RUL inputs."
        )

    with st.expander("View cycle-level RUL predictions table", icon=":material/table_chart:"):
        st.dataframe(
            res["cycle_predictions"],
            width="stretch",
            hide_index=True,
            column_config={
                "rul_raw": st.column_config.NumberColumn("Raw RUL (cycles)", format="%.2f"),
                "rul_clipped": st.column_config.NumberColumn("Clipped RUL [0–125]", format="%.2f"),
            },
        )


def render_about_page() -> None:
    st.subheader(":material/info: About this project", anchor=False)
    st.write(
        "An end-to-end **Predictive Maintenance System for Industrial Machinery** built on the "
        "NASA C-MAPSS turbofan engine degradation benchmark (`FD001`, `FD002`, `FD003`, `FD004`). "
        "All three ML pipelines are frozen, audited, SHA-256 verified, and strictly independent."
    )

    with st.container(border=True):
        st.markdown("#### Deployed model inventory (read-only inference)")
        summary_rows = [
            {
                "Pipeline": "Classification",
                "Dataset scope": "Unified (FD001–FD004)",
                "Algorithm": "XGBoost Classifier (Branch B)",
                "Features": "72 (14 common sensors)",
                "Threshold / Cap": f"Frozen thr = {CLASSIFICATION_EXPECTED_THRESHOLD:.3f}",
                "Model file": str(CLASSIFICATION_BUNDLE_PATH.relative_to(PROJECT_ROOT)),
            },
            *[
                {
                    "Pipeline": "Anomaly Detection",
                    "Dataset scope": f"{ds} (Method C LODO)",
                    "Algorithm": "Isolation Forest (Branch B)",
                    "Features": "28 (14 sensors + rmean10)",
                    "Threshold / Cap": "cal_p99 / cal_p995",
                    "Model file": str(ANOMALY_BUNDLE_PATHS[ds].relative_to(PROJECT_ROOT)),
                }
                for ds in ("FD001", "FD002", "FD003", "FD004")
            ],
            *[
                {
                    "Pipeline": "RUL Prediction",
                    "Dataset scope": ds,
                    "Algorithm": f"XGBoost Regressor ({RUL_CONFIGS[ds]['branch']})",
                    "Features": str(RUL_CONFIGS[ds]["n_features"]),
                    "Threshold / Cap": f"RUL cap = {RUL_CAP} cycles",
                    "Model file": str(RUL_CONFIGS[ds]["model_path"].relative_to(PROJECT_ROOT)),
                }
                for ds in ("FD001", "FD002", "FD003", "FD004")
            ],
        ]
        st.dataframe(pd.DataFrame(summary_rows), width="stretch", hide_index=True)

    with st.container(border=True):
        st.markdown("#### Key methodological principles")
        st.markdown(
            "- **Strict pipeline independence:** Classification, anomaly detection, and RUL regression "
            "run separately on raw engine sensor history; anomaly scores never enter RUL or classification.\n"
            "- **Causal feature engineering:** Rolling means (`10`), rolling stds (`10`), OLS slopes (`20`, "
            "`min_periods=5`), and baseline deltas (`cycles <= 10`) use only current and past cycles per engine.\n"
            "- **No refitting at inference time:** All scalers, `KMeans(6)` regime models, regime statistics, "
            "imputers, and frozen thresholds are loaded read-only with SHA-256 verification.\n"
            "- **Scientific caveats:** Anomaly scores reflect statistical deviation from the experimental "
            "cycles `1–30` healthy-reference assumption (not failure probabilities). `RUL <= 30` is a proxy "
            "label, and RUL estimates remaining operating cycles rather than calendar days."
        )


# ==============================================================================
# MAIN ENTRYPOINT
# ==============================================================================
def main() -> None:
    ctx = render_sidebar()

    st.title("PREDICTIVE MAINTENANCE SYSTEM", anchor=False)
    st.caption("NASA C-MAPSS Engine Health Monitoring and Remaining Useful Life Prediction")

    page = ctx["page"]
    if page == "Dashboard Overview":
        render_overview_page(ctx)
    elif page == "Classification":
        render_classification_page(ctx)
    elif page == "Anomaly Detection":
        render_anomaly_page(ctx)
    elif page == "RUL Prediction":
        render_rul_page(ctx)
    elif page == "About Project":
        render_about_page()


if __name__ == "__main__":
    main()

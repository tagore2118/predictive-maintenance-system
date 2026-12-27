"""Reusable metric card and status badge renderers for the 3 independent pipelines."""

from __future__ import annotations

from typing import Dict, List

import streamlit as st


def _sparkline(series: List[float], max_points: int = 80) -> List[float]:
    """Downsample evenly for clean KPI sparkline rendering."""
    if len(series) <= max_points:
        return series
    step = max(1, len(series) // max_points)
    sampled = series[::step]
    if sampled[-1] != series[-1]:
        sampled.append(series[-1])
    return sampled


def render_overview_header_metrics(
    dataset_id: str,
    unit: int,
    n_cycles: int,
    latest_cycle: int,
) -> None:
    """Render top context cards for the selected dataset and engine."""
    with st.container(horizontal=True):
        st.metric("Selected dataset", dataset_id, border=True)
        st.metric("Engine ID", f"Unit {unit}", border=True)
        st.metric("Total operating cycles", f"{n_cycles}", border=True)
        st.metric("Latest observed cycle", f"{latest_cycle}", border=True)


def render_classification_metrics(cls_result: Dict[str, object]) -> None:
    """Render Classification KPI cards strictly separated from anomaly & RUL."""
    latest = cls_result["latest"]
    preds = cls_result["cycle_predictions"]
    prob = float(latest["failure_probability"])
    thr = float(cls_result["threshold"])
    alert = int(latest["failure_alert"])
    prob_series = _sparkline(preds["failure_probability"].astype(float).tolist())

    if alert == 1:
        st.badge("Failure-proximity alert (within 30 cycles)", icon=":material/error:", color="red")
    else:
        st.badge("Below alert threshold", icon=":material/check_circle:", color="green")

    with st.container(horizontal=True):
        st.metric(
            "Failure probability (<= 30 cycles)",
            f"{prob * 100:.1f}%",
            delta=f"{(prob - thr) * 100:+.1f}% vs thr",
            delta_color="inverse",
            border=True,
            chart_data=prob_series,
            chart_type="line",
        )
        st.metric(
            "Frozen alert threshold",
            f"{thr:.3f}",
            border=True,
        )
        st.metric(
            "Alert cycles flagged",
            f"{int(preds['failure_alert'].sum())} / {len(preds)}",
            border=True,
        )


def render_anomaly_metrics(anom_result: Dict[str, object]) -> None:
    """Render Anomaly Detection KPI cards (statistical deviation, NOT probability)."""
    latest = anom_result["latest"]
    scores_df = anom_result["cycle_scores"]
    score = float(latest["anomaly_score"])
    thr = float(anom_result["threshold"])
    thr_key = str(anom_result["threshold_key"])
    flag = int(latest["anomaly_flag"])
    score_series = _sparkline(scores_df["anomaly_score"].astype(float).tolist())

    if flag == 1:
        st.badge("Anomalous deviation detected", icon=":material/warning:", color="orange")
    else:
        st.badge("Within healthy-reference band", icon=":material/check_circle:", color="green")

    with st.container(horizontal=True):
        st.metric(
            "Anomaly score (deviation)",
            f"{score:.4f}",
            delta=f"{score - thr:+.4f} vs {thr_key}",
            delta_color="inverse",
            border=True,
            chart_data=score_series,
            chart_type="line",
        )
        st.metric(
            f"Frozen threshold ({thr_key})",
            f"{thr:.5f}",
            border=True,
        )
        st.metric(
            "Flagged cycles",
            f"{int(scores_df['anomaly_flag'].sum())} / {len(scores_df)}",
            border=True,
        )


def render_rul_metrics(rul_result: Dict[str, object]) -> None:
    """Render RUL Prediction KPI cards (remaining operating cycles, cap=125)."""
    latest = rul_result["latest"]
    preds = rul_result["cycle_predictions"]
    rul_raw = float(latest["rul_raw"])
    rul_clip = float(latest["rul_clipped"])
    rul_cap = int(rul_result["rul_cap"])
    rul_series = _sparkline(preds["rul_clipped"].astype(float).tolist())

    if rul_clip <= 30.0:
        st.badge("Urgent maintenance window (<= 30 cycles)", icon=":material/error:", color="red")
    elif rul_clip <= 60.0:
        st.badge("Monitor closely (31–60 cycles)", icon=":material/schedule:", color="orange")
    else:
        st.badge("Healthy remaining life (> 60 cycles)", icon=":material/check_circle:", color="green")

    with st.container(horizontal=True):
        st.metric(
            "Clipped RUL [0–125]",
            f"{rul_clip:.1f} cycles",
            border=True,
            chart_data=rul_series,
            chart_type="line",
        )
        st.metric(
            "Raw predicted RUL",
            f"{rul_raw:.2f} cycles",
            border=True,
        )
        st.metric(
            "Model cap",
            f"{rul_cap} cycles",
            border=True,
        )

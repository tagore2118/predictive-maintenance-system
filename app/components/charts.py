"""Interactive dark/light-compatible Plotly charts using actual inference outputs."""

from __future__ import annotations

from typing import Dict, Sequence

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# High-contrast, colorblind-friendly palette compatible with both light & dark themes
PALETTE = [
    "#2E86AB",
    "#E07A5F",
    "#3D9970",
    "#F2CC8F",
    "#815AC0",
    "#D64550",
    "#4EA8DE",
    "#F4A261",
]


def _apply_clean_layout(fig: go.Figure, title: str, x_title: str, y_title: str, height: int = 360) -> go.Figure:
    """Apply transparent, theme-neutral styling readable in both light and dark modes."""
    fig.update_layout(
        title=dict(text=title, x=0.0, xanchor="left", font=dict(size=15)),
        xaxis_title=x_title,
        yaxis_title=y_title,
        height=height,
        margin=dict(l=48, r=24, t=48, b=42),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1.0),
    )
    fig.update_xaxes(showgrid=True, gridcolor="rgba(128,128,128,0.18)", zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="rgba(128,128,128,0.18)", zeroline=False)
    return fig


def plot_sensor_trends(engine_df: pd.DataFrame, sensors: Sequence[str]) -> go.Figure:
    """Plot selected raw sensor measurements over operating cycles (normalized toggle optional)."""
    fig = go.Figure()
    for idx, sensor in enumerate(sensors):
        if sensor not in engine_df.columns:
            continue
        fig.add_trace(
            go.Scatter(
                x=engine_df["time_cycles"],
                y=engine_df[sensor],
                mode="lines",
                name=sensor,
                line=dict(color=PALETTE[idx % len(PALETTE)], width=2),
                hovertemplate=f"{sensor}: %{{y:.4f}}<extra></extra>",
            )
        )
    y_label = sensors[0] if len(sensors) == 1 else "Raw sensor value"
    return _apply_clean_layout(
        fig,
        title="Sensor history over operating cycles",
        x_title="Operating cycle",
        y_title=y_label,
        height=370,
    )


def plot_failure_probability(cls_df: pd.DataFrame, threshold: float) -> go.Figure:
    """Plot failure-within-30 probability trend with frozen alert threshold line."""
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=cls_df["time_cycles"],
            y=cls_df["failure_probability"],
            mode="lines",
            name="Failure probability",
            line=dict(color="#2E86AB", width=2.4),
            fill="tozeroy",
            fillcolor="rgba(46,134,171,0.14)",
            hovertemplate="Cycle %{x}<br>Probability: %{y:.4f}<extra></extra>",
        )
    )
    flagged = cls_df.loc[cls_df["failure_alert"] == 1]
    if not flagged.empty:
        fig.add_trace(
            go.Scatter(
                x=flagged["time_cycles"],
                y=flagged["failure_probability"],
                mode="markers",
                name="Alert flagged (>= threshold)",
                marker=dict(color="#D64550", size=5.5, opacity=0.85),
                hovertemplate="Alert cycle %{x}<br>Probability: %{y:.4f}<extra></extra>",
            )
        )
    fig.add_hline(
        y=threshold,
        line_dash="dash",
        line_color="#D64550",
        line_width=1.8,
        annotation_text=f"Frozen threshold = {threshold:.3f}",
        annotation_position="top left",
    )
    fig.update_yaxes(range=[-0.02, 1.05])
    return _apply_clean_layout(
        fig,
        title="Failure-proximity probability (RUL <= 30 cycles)",
        x_title="Operating cycle",
        y_title="Predicted probability",
        height=390,
    )


def plot_anomaly_scores(anom_df: pd.DataFrame, threshold: float, threshold_key: str) -> go.Figure:
    """Plot Isolation Forest anomaly deviation scores with frozen Method C threshold."""
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=anom_df["time_cycles"],
            y=anom_df["anomaly_score"],
            mode="lines",
            name="Anomaly score",
            line=dict(color="#815AC0", width=2.3),
            fill="tozeroy",
            fillcolor="rgba(129,90,192,0.12)",
            hovertemplate="Cycle %{x}<br>Anomaly score: %{y:.5f}<extra></extra>",
        )
    )
    flagged = anom_df.loc[anom_df["anomaly_flag"] == 1]
    if not flagged.empty:
        fig.add_trace(
            go.Scatter(
                x=flagged["time_cycles"],
                y=flagged["anomaly_score"],
                mode="markers",
                name=f"Above {threshold_key}",
                marker=dict(color="#E07A5F", size=5.5, opacity=0.9),
                hovertemplate="Flagged cycle %{x}<br>Score: %{y:.5f}<extra></extra>",
            )
        )
    fig.add_hline(
        y=threshold,
        line_dash="dash",
        line_color="#E07A5F",
        line_width=1.8,
        annotation_text=f"{threshold_key} = {threshold:.5f}",
        annotation_position="top left",
    )
    y_min = min(float(anom_df["anomaly_score"].min()), threshold) - 0.03
    y_max = max(float(anom_df["anomaly_score"].max()), threshold) + 0.03
    fig.update_yaxes(range=[y_min, y_max])
    return _apply_clean_layout(
        fig,
        title="Anomaly deviation score over cycles (higher = more anomalous)",
        x_title="Operating cycle",
        y_title="Deviation score (-score_samples)",
        height=390,
    )


def plot_rul_trend(rul_df: pd.DataFrame, rul_cap: int = 125) -> go.Figure:
    """Plot raw and clipped [0, 125] RUL degradation trend over operating cycles."""
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=rul_df["time_cycles"],
            y=rul_df["rul_clipped"],
            mode="lines",
            name=f"Clipped RUL [0, {rul_cap}]",
            line=dict(color="#3D9970", width=2.5),
            fill="tozeroy",
            fillcolor="rgba(61,153,112,0.12)",
            hovertemplate="Cycle %{x}<br>Clipped RUL: %{y:.1f} cycles<extra></extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=rul_df["time_cycles"],
            y=rul_df["rul_raw"],
            mode="lines",
            name="Raw predicted RUL",
            line=dict(color="#2E86AB", width=1.6, dash="dot"),
            hovertemplate="Cycle %{x}<br>Raw RUL: %{y:.2f} cycles<extra></extra>",
        )
    )
    fig.add_hline(
        y=30,
        line_dash="dash",
        line_color="#D64550",
        line_width=1.5,
        annotation_text="30-cycle warning zone",
        annotation_position="bottom left",
    )
    fig.add_hline(
        y=rul_cap,
        line_dash="dot",
        line_color="rgba(128,128,128,0.65)",
        line_width=1.3,
        annotation_text=f"RUL cap ({rul_cap} cycles)",
        annotation_position="top left",
    )
    return _apply_clean_layout(
        fig,
        title="Remaining Useful Life degradation trajectory",
        x_title="Operating cycle",
        y_title="Predicted remaining cycles",
        height=390,
    )


def plot_health_summary_gauges(
    cls_latest: Dict[str, object],
    anom_latest: Dict[str, object],
    anom_thr_key: str,
    rul_latest: Dict[str, object],
    rul_cap: int = 125,
) -> go.Figure:
    """Display 3 strictly independent health indicator gauges on their own scales."""
    prob = float(cls_latest["failure_probability"])
    cls_thr = float(cls_latest["threshold"])

    anom_score = float(anom_latest["anomaly_score"])
    anom_thr = float(anom_latest["threshold"])
    anom_lo = min(0.30, anom_score - 0.05, anom_thr - 0.05)
    anom_hi = max(0.80, anom_score + 0.05, anom_thr + 0.05)

    rul_clip = float(rul_latest["rul_clipped"])

    fig = make_subplots(
        rows=1,
        cols=3,
        specs=[[{"type": "indicator"}, {"type": "indicator"}, {"type": "indicator"}]],
        horizontal_spacing=0.08,
    )

    fig.add_trace(
        go.Indicator(
            mode="gauge+number",
            value=prob * 100.0,
            number=dict(suffix="%", valueformat=".1f"),
            title=dict(text="Failure probability<br><sub>(threshold 73.5%)</sub>", font=dict(size=14)),
            gauge=dict(
                axis=dict(range=[0, 100]),
                bar=dict(color="#D64550" if prob >= cls_thr else "#2E86AB"),
                steps=[
                    dict(range=[0, cls_thr * 100.0], color="rgba(46,134,171,0.14)"),
                    dict(range=[cls_thr * 100.0, 100], color="rgba(214,69,80,0.18)"),
                ],
                threshold=dict(line=dict(color="#D64550", width=3), thickness=0.8, value=cls_thr * 100.0),
            ),
        ),
        row=1,
        col=1,
    )

    fig.add_trace(
        go.Indicator(
            mode="gauge+number",
            value=anom_score,
            number=dict(valueformat=".4f"),
            title=dict(
                text=f"Anomaly deviation score<br><sub>(NOT a probability · {anom_thr_key}={anom_thr:.4f})</sub>",
                font=dict(size=14),
            ),
            gauge=dict(
                axis=dict(range=[anom_lo, anom_hi]),
                bar=dict(color="#E07A5F" if anom_score >= anom_thr else "#815AC0"),
                steps=[
                    dict(range=[anom_lo, anom_thr], color="rgba(129,90,192,0.14)"),
                    dict(range=[anom_thr, anom_hi], color="rgba(224,122,95,0.20)"),
                ],
                threshold=dict(line=dict(color="#E07A5F", width=3), thickness=0.8, value=anom_thr),
            ),
        ),
        row=1,
        col=2,
    )

    fig.add_trace(
        go.Indicator(
            mode="gauge+number",
            value=rul_clip,
            number=dict(suffix=" cyc", valueformat=".1f"),
            title=dict(text=f"Predicted RUL (clipped)<br><sub>(cap {rul_cap} operating cycles)</sub>", font=dict(size=14)),
            gauge=dict(
                axis=dict(range=[0, rul_cap]),
                bar=dict(color="#D64550" if rul_clip <= 30 else ("#F4A261" if rul_clip <= 60 else "#3D9970")),
                steps=[
                    dict(range=[0, 30], color="rgba(214,69,80,0.18)"),
                    dict(range=[30, 60], color="rgba(244,162,97,0.18)"),
                    dict(range=[60, rul_cap], color="rgba(61,153,112,0.14)"),
                ],
                threshold=dict(line=dict(color="#D64550", width=3), thickness=0.8, value=30),
            ),
        ),
        row=1,
        col=3,
    )

    fig.update_layout(
        height=275,
        margin=dict(l=24, r=24, t=48, b=16),
        paper_bgcolor="rgba(0,0,0,0)",
    )
    return fig

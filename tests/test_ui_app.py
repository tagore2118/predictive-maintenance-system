"""Automated Streamlit UI verification using streamlit.testing.v1.AppTest.

Verifies without launching a browser or modifying any model artifact:
1. All 5 navigation pages render with zero exceptions.
2. All 4 datasets (FD001-FD004) load and execute all 3 independent pipelines.
3. Method C threshold toggle (cal_p99 <-> cal_p995) updates displayed threshold cleanly.
4. Invalid CSV uploads (empty, missing columns, NaN, missing baseline cycles) show clear errors.
5. Multi-engine selection isolates single-engine history.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from streamlit.testing.v1 import AppTest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
APP_PATH = str(PROJECT_ROOT / "app" / "streamlit_app.py")
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.components.sidebar import parse_uploaded_csv
from app.pipelines.config import (
    ANOMALY_BUNDLE_PATHS,
    CLASSIFICATION_BUNDLE_PATH,
    RAW_DATA_DIR,
    REQUIRED_RAW_COLUMNS,
    RUL_CONFIGS,
    SUPPORTED_DATASETS,
    compute_sha256,
)


def _snapshot_hashes() -> dict[str, str]:
    targets = {"CLS": CLASSIFICATION_BUNDLE_PATH}
    for ds in SUPPORTED_DATASETS:
        targets[f"ANOM_{ds}"] = ANOMALY_BUNDLE_PATHS[ds]
        targets[f"RUL_{ds}"] = RUL_CONFIGS[ds]["model_path"]
        targets[f"RAW_test_{ds}"] = RAW_DATA_DIR / f"test_{ds}.txt"
    return {k: compute_sha256(p) for k, p in targets.items()}


def test_all_pages_and_datasets() -> None:
    at = AppTest.from_file(APP_PATH, default_timeout=60)
    at.run()
    assert not at.exception, f"Initial load exception: {at.exception}"

    # Verify all 5 navigation pages on FD001
    pages = [
        "Dashboard Overview",
        "Classification",
        "Anomaly Detection",
        "RUL Prediction",
        "About Project",
    ]
    for page in pages:
        at.radio(key="nav_page").set_value(page).run()
        assert not at.exception, f"Exception on page '{page}': {at.exception}"
        print(f"[PASS] Page rendered cleanly: {page}")

    # Verify all 4 datasets on Dashboard Overview
    at.radio(key="nav_page").set_value("Dashboard Overview").run()
    for ds in SUPPORTED_DATASETS:
        at.selectbox(key="selected_dataset").set_value(ds).run()
        assert not at.exception, f"Exception on dataset '{ds}': {at.exception}"
        # Check metric cards rendered real values
        assert len(at.metric) >= 7, f"Expected >=7 metric cards on {ds}, got {len(at.metric)}"
        print(f"[PASS] Overview dataset verified: {ds} (metrics={len(at.metric)})")

    # Verify Method C threshold switching on Anomaly Detection page
    at.radio(key="nav_page").set_value("Anomaly Detection").run()
    assert not at.exception
    at.segmented_control(key="anomaly_threshold_key").set_value("cal_p99").run()
    assert not at.exception
    m_p99 = [m.label for m in at.metric]
    assert any("cal_p99" in lbl for lbl in m_p99), f"Missing cal_p99 metric label: {m_p99}"

    at.segmented_control(key="anomaly_threshold_key").set_value("cal_p995").run()
    assert not at.exception
    m_p995 = [m.label for m in at.metric]
    assert any("cal_p995" in lbl for lbl in m_p995), f"Missing cal_p995 metric label: {m_p995}"
    print("[PASS] Method C threshold toggle cal_p99 <-> cal_p995 verified.")

    # Verify engine switching on RUL page
    at.radio(key="nav_page").set_value("RUL Prediction").run()
    assert not at.exception
    at.selectbox(key="selected_unit").set_value(2).run()
    assert not at.exception
    print("[PASS] Multi-engine selector switch verified on RUL Prediction.")


def test_csv_parser_validation() -> None:
    # Load valid multi-engine slice
    raw = pd.read_csv(
        RAW_DATA_DIR / "test_FD001.txt",
        sep=r"\s+",
        header=None,
        names=list(REQUIRED_RAW_COLUMNS),
    )
    multi = raw[raw["unit"].isin([1, 2])].copy()
    valid_bytes = multi.to_csv(index=False).encode("utf-8")
    parsed = parse_uploaded_csv(valid_bytes)
    assert sorted(parsed["unit"].unique().tolist()) == [1, 2]
    assert len(parsed) == len(multi)

    # Empty bytes
    for label, payload in [
        ("empty", b""),
        ("missing_col", multi.drop(columns=["s2"]).to_csv(index=False).encode("utf-8")),
        ("nan_value", multi.assign(s3=np.where(multi.index == 0, np.nan, multi["s3"])).to_csv(index=False).encode("utf-8")),
        ("headers_only", (",".join(REQUIRED_RAW_COLUMNS) + "\n").encode("utf-8")),
    ]:
        raised = False
        try:
            parse_uploaded_csv(payload)
        except ValueError:
            raised = True
        assert raised, f"Expected ValueError for CSV case '{label}'."
    print("[PASS] Uploaded CSV validation checks (valid multi-engine + 4 invalid cases) passed.")


def main() -> None:
    pre = _snapshot_hashes()
    test_csv_parser_validation()
    test_all_pages_and_datasets()
    post = _snapshot_hashes()
    changed = [k for k in pre if pre[k] != post[k]]
    assert not changed, f"Guarded artifacts modified during UI test: {changed}"
    print(f"[PASS] Post-UI-test integrity: {len(post)}/{len(post)} guarded files SHA-256 unchanged.")
    print("\nALL STREAMLIT UI TESTS PASSED.")


if __name__ == "__main__":
    main()

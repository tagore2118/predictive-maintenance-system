"""Comprehensive verification suite for NASA C-MAPSS inference modules.

Verifies:
1. All frozen model bundles & external preprocessing artifacts load with SHA-256 checks.
2. Exact feature counts, ordering, and forbidden-column exclusion across all 3 pipelines.
3. Strict input validation (empty, missing cols, NaN/Inf, mixed engines, duplicates, unsorted).
4. AST static check confirming ZERO .fit() / .fit_transform() / .fit_predict() calls in app/.
5. Exact prediction parity across ALL 4 official NASA test datasets (104,897 rows)
   against saved notebook prediction CSVs for Classification, Method C Anomaly, and RUL.
6. Single-engine vs batch prediction isolation consistency.
7. Post-test SHA-256 check confirming zero modification of any model or raw NASA artifact.
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.pipelines.anomaly import (
    load_anomaly_model,
    score_anomalies,
    score_anomalies_batch,
)
from app.pipelines.classification import (
    load_classification_model,
    predict_failure_probability,
    predict_failure_probability_batch,
)
from app.pipelines.config import (
    ANOMALY_BUNDLE_PATHS,
    ANOMALY_EXPECTED_N_FEATURES,
    ANOMALY_EXPECTED_SHA256,
    CLASSIFICATION_BUNDLE_PATH,
    CLASSIFICATION_EXPECTED_N_FEATURES,
    CLASSIFICATION_EXPECTED_SHA256,
    CLASSIFICATION_EXPECTED_THRESHOLD,
    FORBIDDEN_FEATURE_COLUMNS,
    RAW_DATA_DIR,
    REQUIRED_RAW_COLUMNS,
    RUL_CONFIGS,
    SUPPORTED_DATASETS,
    compute_sha256,
)
from app.pipelines.rul import (
    load_rul_model,
    predict_rul,
    predict_rul_batch,
)

# Saved official test prediction CSV reference paths
REF_CLS = {
    ds: PROJECT_ROOT / "Results" / "Unified_Classification" / "Predictions" / f"official_test_{ds}_cycle_predictions.csv"
    for ds in SUPPORTED_DATASETS
}
REF_ANOM = {
    ds: PROJECT_ROOT / "Results" / "Official_NASA_Anomaly_Test_Evaluation" / "Predictions" / f"official_test_{ds}__Method_C_IndepCal__cycle_preds.csv"
    for ds in SUPPORTED_DATASETS
}
REF_RUL = {
    "FD001": (PROJECT_ROOT / "Results" / "RUL_Prediction" / "FD001" / "official_test_cycle_predictions.csv", "RUL_pred"),
    "FD002": (PROJECT_ROOT / "Results" / "RUL_Prediction" / "FD002" / "official_test_cycle_predictions.csv", "predicted_RUL"),
    "FD003": (PROJECT_ROOT / "Results" / "FD003" / "RUL" / "Predictions" / "official_test_cycle_predictions.csv", "pred_rul_raw"),
    "FD004": (PROJECT_ROOT / "Results" / "FD004" / "RUL" / "Predictions" / "official_test_cycle_predictions.csv", "Branch_B_pred_raw"),
}


def load_raw_test(ds: str) -> pd.DataFrame:
    path = RAW_DATA_DIR / f"test_{ds}.txt"
    df = pd.read_csv(path, sep=r"\s+", header=None, names=list(REQUIRED_RAW_COLUMNS))
    return df


def snapshot_guarded_hashes() -> dict[str, str]:
    targets: dict[str, Path] = {
        "CLS_BUNDLE": CLASSIFICATION_BUNDLE_PATH,
    }
    for ds in SUPPORTED_DATASETS:
        targets[f"ANOM_{ds}"] = ANOMALY_BUNDLE_PATHS[ds]
        targets[f"RUL_{ds}"] = RUL_CONFIGS[ds]["model_path"]
        targets[f"RAW_test_{ds}"] = RAW_DATA_DIR / f"test_{ds}.txt"
        for ek, ev in RUL_CONFIGS[ds]["external"].items():
            if isinstance(ev, Path):
                targets[f"RUL_EXT_{ds}_{ek}"] = ev
    return {k: compute_sha256(p) for k, p in targets.items()}


def assert_raises(exc_type, fn, label: str) -> None:
    try:
        fn()
    except exc_type:
        return
    raise AssertionError(f"Expected {exc_type.__name__} for '{label}', but no exception was raised.")


def test_ast_no_fit_calls() -> list[str]:
    banned = {"fit", "fit_transform", "fit_predict"}
    scanned = []
    hits = []
    for py_file in sorted((PROJECT_ROOT / "app").rglob("*.py")):
        scanned.append(str(py_file.relative_to(PROJECT_ROOT)))
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                if node.func.attr in banned:
                    hits.append(f"{py_file.name}:{node.lineno} -> .{node.func.attr}()")
    assert not hits, f"Forbidden fit calls found in app/: {hits}"
    print(f"[PASS] AST fit-ban check: {len(scanned)} files scanned, 0 fit/fit_transform/fit_predict calls.")
    return scanned


def test_model_loading_and_schemas() -> tuple[dict, dict, dict]:
    cls_bundle = load_classification_model(verify_hash=True)
    assert len(cls_bundle["feature_names"]) == CLASSIFICATION_EXPECTED_N_FEATURES
    assert len(set(cls_bundle["feature_names"]) & FORBIDDEN_FEATURE_COLUMNS) == 0
    assert np.isclose(float(cls_bundle["frozen_threshold"]), CLASSIFICATION_EXPECTED_THRESHOLD)
    print(f"[PASS] Classification bundle loaded (72f, thr={cls_bundle['frozen_threshold']}, SHA-256 OK).")

    anom_bundles = {}
    for ds in SUPPORTED_DATASETS:
        b = load_anomaly_model(ds, verify_hash=True)
        assert b["held_out_dataset"] == ds
        assert len(b["feature_names"]) == ANOMALY_EXPECTED_N_FEATURES
        assert len(set(b["feature_names"]) & FORBIDDEN_FEATURE_COLUMNS) == 0
        assert "cal_p99" in b["thresholds"] and "cal_p995" in b["thresholds"]
        anom_bundles[ds] = b
        print(
            f"[PASS] Anomaly bundle {ds} loaded (28f, cal_p99={b['thresholds']['cal_p99']:.5f}, "
            f"cal_p995={b['thresholds']['cal_p995']:.5f}, SHA-256 OK)."
        )

    rul_bundles = {}
    for ds in SUPPORTED_DATASETS:
        b = load_rul_model(ds, verify_hash=True)
        expected_n = RUL_CONFIGS[ds]["n_features"]
        assert len(b["feature_names"]) == expected_n
        assert len(set(b["feature_names"]) & FORBIDDEN_FEATURE_COLUMNS) == 0
        assert b["rul_cap"] == 125
        rul_bundles[ds] = b
        print(f"[PASS] RUL bundle {ds} loaded ({expected_n}f, branch={b['branch']}, SHA-256 OK).")

    # Verify FD001==FD002 (72f) and FD003==FD004 (82f) and CLS==FD001 (72f)
    assert cls_bundle["feature_names"] == rul_bundles["FD001"]["feature_names"]
    assert rul_bundles["FD001"]["feature_names"] == rul_bundles["FD002"]["feature_names"]
    assert rul_bundles["FD003"]["feature_names"] == rul_bundles["FD004"]["feature_names"]
    assert anom_bundles["FD001"]["feature_names"] == anom_bundles["FD002"]["feature_names"]
    assert anom_bundles["FD002"]["feature_names"] == anom_bundles["FD003"]["feature_names"]
    assert anom_bundles["FD003"]["feature_names"] == anom_bundles["FD004"]["feature_names"]
    print("[PASS] Cross-pipeline exact feature ordering assertions verified.")
    return cls_bundle, anom_bundles, rul_bundles


def test_input_validation(cls_bundle, anom_bundles, rul_bundles) -> None:
    df1 = load_raw_test("FD001")
    eng1 = df1[df1["unit"] == 1].copy()
    eng2 = df1[df1["unit"] == 2].copy()

    # Empty
    assert_raises(ValueError, lambda: predict_failure_probability(eng1.iloc[0:0], cls_bundle), "cls empty")
    assert_raises(ValueError, lambda: score_anomalies(eng1.iloc[0:0], "FD001", bundle=anom_bundles["FD001"]), "anom empty")
    assert_raises(ValueError, lambda: predict_rul(eng1.iloc[0:0], "FD001", rul_bundles["FD001"]), "rul empty")

    # Missing column
    assert_raises(ValueError, lambda: predict_failure_probability(eng1.drop(columns=["s2"]), cls_bundle), "missing col")

    # NaN / Inf
    bad_nan = eng1.copy()
    bad_nan.iloc[0, bad_nan.columns.get_loc("s3")] = np.nan
    assert_raises(ValueError, lambda: predict_rul(bad_nan, "FD004", rul_bundles["FD004"]), "NaN rejected")

    bad_inf = eng1.copy()
    bad_inf.iloc[0, bad_inf.columns.get_loc("s4")] = np.inf
    assert_raises(ValueError, lambda: predict_failure_probability(bad_inf, cls_bundle), "Inf rejected")

    # Mixed engines in single-engine call
    mixed = pd.concat([eng1, eng2], ignore_index=True)
    assert_raises(ValueError, lambda: predict_failure_probability(mixed, cls_bundle), "cls mixed engines")
    assert_raises(ValueError, lambda: score_anomalies(mixed, "FD001", bundle=anom_bundles["FD001"]), "anom mixed engines")
    assert_raises(ValueError, lambda: predict_rul(mixed, "FD001", rul_bundles["FD001"]), "rul mixed engines")

    # Duplicate (unit, time_cycles)
    dup = pd.concat([eng1, eng1.iloc[[0]]], ignore_index=True)
    assert_raises(ValueError, lambda: predict_failure_probability(dup, cls_bundle), "dup cycle")

    # Missing baseline cycles (time_cycles > 10)
    late_eng = eng1[eng1["time_cycles"] > 10].copy()
    assert_raises(ValueError, lambda: predict_failure_probability(late_eng, cls_bundle), "missing baseline cls")
    assert_raises(ValueError, lambda: predict_rul(late_eng, "FD001", rul_bundles["FD001"]), "missing baseline rul")

    # Invalid dataset_id & threshold_key & mismatched bundle
    assert_raises(ValueError, lambda: load_anomaly_model("FD999"), "invalid dataset anomaly")
    assert_raises(ValueError, lambda: load_rul_model("FD999"), "invalid dataset rul")
    assert_raises(ValueError, lambda: score_anomalies(eng1, "FD001", threshold_key="bad_thr", bundle=anom_bundles["FD001"]), "invalid threshold_key")
    assert_raises(ValueError, lambda: score_anomalies(eng1, "FD001", bundle=anom_bundles["FD002"]), "mismatched anom bundle")
    assert_raises(ValueError, lambda: predict_rul(eng1, "FD001", bundle=rul_bundles["FD002"]), "mismatched rul bundle")

    # Unsorted input produces identical result to pre-sorted
    shuffled = eng1.sample(frac=1.0, random_state=42)
    r_sorted = predict_failure_probability(eng1, cls_bundle)
    r_shuff = predict_failure_probability(shuffled, cls_bundle)
    assert np.allclose(
        r_sorted["cycle_predictions"]["failure_probability"].to_numpy(),
        r_shuff["cycle_predictions"]["failure_probability"].to_numpy(),
        atol=0.0,
        rtol=0.0,
    )
    a_sorted = score_anomalies(eng1, "FD001", "cal_p99", anom_bundles["FD001"])
    a_shuff = score_anomalies(shuffled, "FD001", "cal_p99", anom_bundles["FD001"])
    assert np.allclose(
        a_sorted["cycle_scores"]["anomaly_score"].to_numpy(),
        a_shuff["cycle_scores"]["anomaly_score"].to_numpy(),
        atol=0.0,
        rtol=0.0,
    )
    u_sorted = predict_rul(eng1, "FD001", rul_bundles["FD001"])
    u_shuff = predict_rul(shuffled, "FD001", rul_bundles["FD001"])
    assert np.allclose(
        u_sorted["cycle_predictions"]["rul_raw"].to_numpy(),
        u_shuff["cycle_predictions"]["rul_raw"].to_numpy(),
        atol=0.0,
        rtol=0.0,
    )
    print("[PASS] All 15 input validation & chronological sorting checks passed.")


def test_prediction_parity_and_isolation(cls_bundle, anom_bundles, rul_bundles) -> None:
    print("\n=== FULL OFFICIAL TEST PREDICTION PARITY (104,897 ROWS) ===")
    for ds in SUPPORTED_DATASETS:
        raw_df = load_raw_test(ds)

        # 1. Classification parity
        cls_pred = predict_failure_probability_batch(raw_df, cls_bundle)
        cls_ref = pd.read_csv(REF_CLS[ds]).sort_values(["unit", "time_cycles"]).reset_index(drop=True)
        assert (cls_pred["unit"].to_numpy() == cls_ref["unit"].to_numpy()).all()
        assert (cls_pred["time_cycles"].to_numpy() == cls_ref["time_cycles"].to_numpy()).all()
        cls_max_diff = float(np.max(np.abs(cls_pred["failure_probability"].to_numpy() - cls_ref["prob"].to_numpy())))
        cls_flag_mismatch = int((cls_pred["failure_alert"].to_numpy() != cls_ref["pred"].to_numpy()).sum())
        assert np.isfinite(cls_pred["failure_probability"].to_numpy()).all()
        assert cls_max_diff < 1e-6, f"CLS parity failed on {ds}: max_diff={cls_max_diff}"
        assert cls_flag_mismatch == 0, f"CLS flag mismatch on {ds}: {cls_flag_mismatch}"

        # 2. Method C Anomaly parity (cal_p99 & cal_p995)
        an_p99 = score_anomalies_batch(raw_df, ds, "cal_p99", anom_bundles[ds])
        an_p995 = score_anomalies_batch(raw_df, ds, "cal_p995", anom_bundles[ds])
        an_ref = pd.read_csv(REF_ANOM[ds]).sort_values(["unit", "time_cycles"]).reset_index(drop=True)
        assert (an_p99["unit"].to_numpy() == an_ref["unit"].to_numpy()).all()
        assert (an_p99["time_cycles"].to_numpy() == an_ref["time_cycles"].to_numpy()).all()
        an_max_diff = float(np.max(np.abs(an_p99["anomaly_score"].to_numpy() - an_ref["score"].to_numpy())))
        an_f99_mm = int((an_p99["anomaly_flag"].to_numpy() != an_ref["pred_MethodC_cal_p99"].to_numpy()).sum())
        an_f995_mm = int((an_p995["anomaly_flag"].to_numpy() != an_ref["pred_MethodC_cal_p995"].to_numpy()).sum())
        assert np.isfinite(an_p99["anomaly_score"].to_numpy()).all()
        assert an_max_diff < 1e-9, f"ANOM parity failed on {ds}: max_diff={an_max_diff}"
        assert an_f99_mm == 0 and an_f995_mm == 0, f"ANOM flag mismatch on {ds}: p99={an_f99_mm}, p995={an_f995_mm}"

        # 3. RUL parity
        rul_pred = predict_rul_batch(raw_df, ds, rul_bundles[ds])
        ref_path, ref_col = REF_RUL[ds]
        rul_ref = pd.read_csv(ref_path).sort_values(["unit", "time_cycles"]).reset_index(drop=True)
        assert (rul_pred["unit"].to_numpy() == rul_ref["unit"].to_numpy()).all()
        assert (rul_pred["time_cycles"].to_numpy() == rul_ref["time_cycles"].to_numpy()).all()
        rul_max_diff = float(np.max(np.abs(rul_pred["rul_raw"].to_numpy() - rul_ref[ref_col].to_numpy())))
        assert np.isfinite(rul_pred["rul_raw"].to_numpy()).all()
        assert (rul_pred["rul_clipped"].to_numpy() >= 0.0).all() and (rul_pred["rul_clipped"].to_numpy() <= 125.0).all()
        assert rul_max_diff < 1e-5, f"RUL parity failed on {ds}: max_diff={rul_max_diff}"

        # 4. Single-engine vs batch isolation consistency (unit 1 & last unit)
        for uid in [1, int(raw_df["unit"].max())]:
            eng = raw_df[raw_df["unit"] == uid].copy()
            c_one = predict_failure_probability(eng, cls_bundle)["cycle_predictions"]["failure_probability"].to_numpy()
            c_bat = cls_pred.loc[cls_pred["unit"] == uid, "failure_probability"].to_numpy()
            assert np.max(np.abs(c_one - c_bat)) < 1e-12

            a_one = score_anomalies(eng, ds, "cal_p99", anom_bundles[ds])["cycle_scores"]["anomaly_score"].to_numpy()
            a_bat = an_p99.loc[an_p99["unit"] == uid, "anomaly_score"].to_numpy()
            assert np.max(np.abs(a_one - a_bat)) < 1e-12

            r_one = predict_rul(eng, ds, rul_bundles[ds])["cycle_predictions"]["rul_raw"].to_numpy()
            r_bat = rul_pred.loc[rul_pred["unit"] == uid, "rul_raw"].to_numpy()
            assert np.max(np.abs(r_one - r_bat)) < 1e-12

        print(
            f"[PASS] {ds} ({len(raw_df):,} rows) | "
            f"CLS max|diff|={cls_max_diff:.3e} (flag_mm={cls_flag_mismatch}) | "
            f"ANOM max|diff|={an_max_diff:.3e} (p99_mm={an_f99_mm}, p995_mm={an_f995_mm}) | "
            f"RUL max|diff|={rul_max_diff:.3e} | Isolation OK"
        )


def main() -> None:
    pre_hashes = snapshot_guarded_hashes()
    print(f"Snapshotted {len(pre_hashes)} guarded model/preprocessing/raw-test files before tests.")

    test_ast_no_fit_calls()
    cls_bundle, anom_bundles, rul_bundles = test_model_loading_and_schemas()
    test_input_validation(cls_bundle, anom_bundles, rul_bundles)
    test_prediction_parity_and_isolation(cls_bundle, anom_bundles, rul_bundles)

    post_hashes = snapshot_guarded_hashes()
    changed = [k for k in pre_hashes if pre_hashes[k] != post_hashes[k]]
    assert not changed, f"Guarded artifacts modified during test run: {changed}"
    print(f"\n[PASS] Post-test integrity: {len(post_hashes)}/{len(post_hashes)} guarded files SHA-256 unchanged.")
    print("\nALL INFERENCE TESTS PASSED.")


if __name__ == "__main__":
    main()

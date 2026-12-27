# NASA C-MAPSS — Protocol B Threshold Calibration & Verification Audit Report

- **Overall Audit Status:** **`PASS WITH WARNING`** (`14` PASS, `2` WARNING, `0` FAIL / `16` total — *after audit-only correction; see Section 15*)
- **Primary Algorithm:** `Isolation Forest (n_estimators=200, contamination='auto', random_state=42)` | **`Strategy_B_FullTrain`** | **`28` common features**
- **Exact OOF Reproduction Check vs Protocol B Manifest:** `max |diff| = 0.000e+00`
- **Actual Total Forbidden Engine Overlaps (Computed):** **`0`** *(zero hardcoded PASS values)*

## 1. Executive Summary
This audit directly resolves both issues identified after Protocol B: **(A)** it quantifies fold-to-fold anomaly-score variability inside `GroupKFold(3)` OOF calibration and benchmarks genuinely independent healthy-engine calibration (`Method C`) plus split-conformal calibration (`Method D`), and **(B)** it replaces hardcoded `overlap_any` flags with actual computed pairwise engine-ID set intersections across both the new Method C splits and Protocol B's existing saved held-out prediction files.

## 2. Original OOF Calibration Issue & 3. Fold-Wise Score Distribution Analysis
| Held-Out | Pooled OOF `p99` | Fold `p99` Min | Fold `p99` Max | Fold `p99` Range | Fold `p99` Std | Final In-Sample `p99` | Δ (`OOF - InSample`) | Max Fold KS | KS (`OOF vs Final`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | 0.60013 | 0.59069 | 0.60693 | 0.01623 | 0.00666 | 0.58830 | +0.01183 | 0.0826 | 0.0325 |
| **FD002** | 0.59066 | 0.57878 | 0.60959 | 0.03082 | 0.01353 | 0.58746 | +0.00320 | 0.0931 | 0.0337 |
| **FD003** | 0.60376 | 0.57130 | 0.62844 | 0.05713 | 0.02499 | 0.59200 | +0.01176 | 0.0838 | 0.0149 |
| **FD004** | 0.61360 | 0.55387 | 0.63142 | 0.07754 | 0.03409 | 0.60703 | +0.00657 | 0.1670 | 0.0182 |

## 4. Calibration Alternatives & 5. Method C Independent Calibration Design
- **Method A (Existing Pooled OOF):** `train_p99` / `train_p995` from pooled `GroupKFold(3)` healthy-ref scores across 3 separate fold models.
- **Method B (Fold-Specific OOF):** Evaluated above to measure cross-fold stability; **not** applied to the final refitted model without a distribution mapping.
- **Method C (Independent Healthy Calibration):** Engine-wise `80%` `fit_eng` / `20%` `cal_eng` split strictly inside each LODO `inner_tr` pool (`GroupShuffleSplit(0.20, 42)`). ALL preprocessing (`op_scaler`, `KMeans(6)`, regime stats, `SimpleImputer`, `StandardScaler`) and `IsolationForest` fitted strictly on `fit_eng`; `cal_eng` transformed frozen to yield `cal_p99` and `cal_p995`.
- **Method D (Split-Conformal Empirical):** Finite-sample empirical quantile `k = ceil((n+1)*(1-alpha))` on `cal_eng` scores (`row-level alpha=0.01`, plus diagnostic `engine-level p95 alpha=0.05`). *Caveat: row-level exchangeability is violated by within-engine temporal autocorrelation; engine-level scores are much closer to exchangeable across independent engines.*

### Method C In-Sample (`fit_eng`) vs Independent Calibration (`cal_eng`) Shift
| Held-Out | Fit In-Sample Mean | Indep Cal Mean | Fit In-Sample `p99` | Indep Cal `p99` | Δ `p99` | Conformal Row `α=0.01` | KS (`Fit vs Cal`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | 0.43249 | 0.43375 | 0.58798 | 0.59045 | +0.00247 | 0.59124 | 0.0369 |
| **FD002** | 0.43687 | 0.44375 | 0.58393 | 0.61372 | +0.02979 | 0.61550 | 0.0611 |
| **FD003** | 0.43390 | 0.43843 | 0.58811 | 0.60904 | +0.02093 | 0.60915 | 0.0408 |
| **FD004** | 0.42953 | 0.42979 | 0.60894 | 0.58884 | -0.02011 | 0.59088 | 0.0287 |

## 6. Four LODO Calibration Experiments — Actual Engine-ID Counts & Overlaps
| Held-Out | `fit_eng` (`HR`) | `cal_eng` (`HR`) | `inner_va` | `held_out` | `fit∩cal` | `fit∩iva` | `cal∩iva` | `fit∩ho` | `cal∩ho` | `iva∩ho` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | 389 (11,670) | 98 (2,940) | 122 | 100 | `0` | `0` | `0` | `0` | `0` | `0` |
| **FD002** | 287 (8,610) | 72 (2,160) | 90 | 260 | `0` | `0` | `0` | `0` | `0` | `0` |
| **FD003** | 389 (11,670) | 98 (2,940) | 122 | 100 | `0` | `0` | `0` | `0` | `0` | `0` |
| **FD004** | 294 (8,820) | 74 (2,220) | 92 | 249 | `0` | `0` | `0` | `0` | `0` | `0` |

## 7. Mean Inner-Validation & 8. Held-Out Comparison Across 4 LODO Runs
| Method | Val PR-AUC | Val Prec | Val Rec | Val F1 | Val BalAcc | Val FAR | Val HR FAR | HO PR-AUC | HO Prec | HO Rec | HO F1 | HO BalAcc | HO FAR | HO HR FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **PB_OOF_train_p99** | 0.8275 | 0.6993 | 0.8455 | 0.7590 | 0.8928 | 5.98% | 0.19% | 0.8415 | 0.6152 | 0.9087 | 0.7294 | 0.9077 | 9.34% | 2.37% |
| **PB_OOF_train_p995** | 0.8275 | 0.7393 | 0.7700 | 0.7453 | 0.8623 | 4.55% | 0.05% | 0.8415 | 0.6795 | 0.8565 | 0.7538 | 0.8952 | 6.61% | 1.19% |
| **PB_val_opt_f1_diag** | 0.8275 | 0.6600 | 0.9015 | 0.7610 | 0.9140 | 7.35% | 0.51% | 0.8415 | 0.5703 | 0.9202 | 0.6859 | 0.8971 | 12.59% | 4.13% |
| **MethodC_IndepCal_p99** | 0.8375 | 0.6935 | 0.8716 | 0.7719 | 0.9055 | 6.07% | 0.22% | 0.8498 | 0.6172 | 0.8933 | 0.7080 | 0.8950 | 10.34% | 3.43% |
| **MethodC_IndepCal_p995** | 0.8375 | 0.7299 | 0.8231 | 0.7734 | 0.8877 | 4.78% | 0.11% | 0.8498 | 0.6643 | 0.8553 | 0.7269 | 0.8877 | 7.99% | 2.32% |
| **MethodD_Conformal_row_a001** | 0.8375 | 0.6978 | 0.8682 | 0.7733 | 0.9045 | 5.92% | 0.21% | 0.8498 | 0.6210 | 0.8886 | 0.7081 | 0.8935 | 10.16% | 3.36% |
| **MethodD_Conformal_eng_a005** | 0.8375 | 0.6411 | 0.9010 | 0.7456 | 0.9090 | 8.29% | 0.67% | 0.8498 | 0.5747 | 0.8971 | 0.6550 | 0.8737 | 14.98% | 6.50% |

### Per-Dataset Held-Out Threshold Details (`PB_OOF_train_p99` vs `MethodC_IndepCal_p99`)
| Held-Out | Method | Thr | HO Prec | HO Rec | HO F1 | HO FAR (`RUL>30`) | HO HR FAR |
|---|---|---:|---:|---:|---:|---:|---:|
| **FD001** | `MethodC_IndepCal_p99` | 0.59045 | 0.6497 | 0.9577 | 0.7742 | 9.13% | 0.00% |
| **FD001** | `MethodC_IndepCal_p995` | 0.60810 | 0.7277 | 0.9145 | 0.8105 | 6.05% | 0.00% |
| **FD001** | `PB_OOF_train_p99` | 0.60013 | 0.6847 | 0.9452 | 0.7941 | 7.69% | 0.00% |
| **FD001** | `PB_OOF_train_p995` | 0.61271 | 0.7382 | 0.9187 | 0.8186 | 5.76% | 0.00% |
| **FD002** | `MethodC_IndepCal_p99` | 0.61372 | 0.8748 | 0.7428 | 0.8034 | 1.88% | 0.00% |
| **FD002** | `MethodC_IndepCal_p995` | 0.62076 | 0.8953 | 0.6900 | 0.7793 | 1.42% | 0.00% |
| **FD002** | `PB_OOF_train_p99` | 0.59066 | 0.7267 | 0.9050 | 0.8061 | 6.00% | 0.00% |
| **FD002** | `PB_OOF_train_p995` | 0.60713 | 0.7887 | 0.8404 | 0.8137 | 3.97% | 0.00% |
| **FD003** | `MethodC_IndepCal_p99` | 0.60904 | 0.5010 | 0.9332 | 0.6519 | 13.33% | 4.70% |
| **FD003** | `MethodC_IndepCal_p995` | 0.61909 | 0.5378 | 0.9135 | 0.6770 | 11.26% | 3.13% |
| **FD003** | `PB_OOF_train_p99` | 0.60376 | 0.4860 | 0.9306 | 0.6386 | 14.11% | 5.47% |
| **FD003** | `PB_OOF_train_p995` | 0.62335 | 0.5504 | 0.8842 | 0.6785 | 10.36% | 2.83% |
| **FD004** | `MethodC_IndepCal_p99` | 0.58884 | 0.4433 | 0.9395 | 0.6024 | 17.01% | 9.04% |
| **FD004** | `MethodC_IndepCal_p995` | 0.60517 | 0.4965 | 0.9032 | 0.6408 | 13.21% | 6.13% |
| **FD004** | `PB_OOF_train_p99` | 0.61360 | 0.5632 | 0.8541 | 0.6788 | 9.55% | 4.02% |
| **FD004** | `PB_OOF_train_p995` | 0.62927 | 0.6405 | 0.7826 | 0.7045 | 6.33% | 1.93% |

## 9. Early-Warning Comparison on Held-Out Engines (`PB_OOF_train_p99` vs `MethodC_IndepCal_p99`)
> Category B (`>30` cycles) is **NOT** counted as a useful early warning.

| Held-Out | Method | A: Useful (10–30) | B: Premature (>30) | C: Late (0–9) | D | E: Never | Cat A Mean Lead | Cat A Med Lead | Cycle Proxy FAR |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | `MethodC_IndepCal_p99` | 22 (22.0%) | 78 (78.0%) | 0 | 0 | 0 | 24.82 | 25.0 | 9.13% |
| **FD001** | `PB_OOF_train_p99` | 25 (25.0%) | 75 (75.0%) | 0 | 0 | 0 | 24.28 | 23.0 | 7.69% |
| **FD002** | `MethodC_IndepCal_p99` | 142 (54.6%) | 112 (43.1%) | 6 | 0 | 0 | 20.89 | 21.0 | 1.88% |
| **FD002** | `PB_OOF_train_p99` | 72 (27.7%) | 188 (72.3%) | 0 | 0 | 0 | 24.1 | 25.0 | 6.00% |
| **FD003** | `MethodC_IndepCal_p99` | 23 (23.0%) | 77 (77.0%) | 0 | 0 | 0 | 23.22 | 23.0 | 13.33% |
| **FD003** | `PB_OOF_train_p99` | 25 (25.0%) | 75 (75.0%) | 0 | 0 | 0 | 23.16 | 22.0 | 14.11% |
| **FD004** | `MethodC_IndepCal_p99` | 47 (18.9%) | 202 (81.1%) | 0 | 0 | 0 | 24.36 | 26.0 | 17.01% |
| **FD004** | `PB_OOF_train_p99` | 78 (31.3%) | 169 (67.9%) | 2 | 0 | 0 | 21.03 | 20.0 | 9.55% |

## 10. Actual Overlap Verification & 11. Leakage Audit & 12. Model Reload Verification
- Retroactive actual intersection check on Protocol B saved CSVs: **0 overlaps across all 4 LODO experiments** (`02c_retro_protocol_b_actual_overlaps.csv`).
- New Method C reload verification (`4/4` bundles): `max_reload_diff = 0.000e+00`, `max_repeat_diff = 0.000e+00`, `max_causal_diff = 0.000e+00`.

## 13. Final Threshold Recommendation
- **`Method C — Independent Healthy Calibration (p99)`** is recommended as the **mathematically cleaner, deployment-calibrated method** because it calibrates the exact final frozen detector on genuinely independent healthy engines (`cal_eng`, zero fit overlap) rather than pooling scores from 3 different fold models!
- **Operational guidance:** Use **`cal_p99`** (or **`cal_p995`** for tighter false-alarm budgets) calibrated directly on the frozen final detector's independent healthy calibration engines — avoiding any OOF-model-to-final-model distribution mismatch.

## 14. Limitations
- First `30` cycles per training engine are an experimental healthy-reference assumption, not NASA-certified healthy ground truth.
- `Method D` row-level split-conformal calibration does not carry a formal finite-sample guarantee across temporally correlated cycles within the same engine.
- Holding out `20%` of `inner_tr` as `cal_eng` slightly reduces the detector-fit engine count (from `359–487` down to `287–389` engines).
- Official NASA test datasets remain completely untouched.

## 15. Final Deployment Readiness & Verification Checklist

> **Audit-Only Correction Applied (2026-12-26T09:35:58.418133+00:00):** Previously hardcoded `PASS` entries for Checks **7, 8, and 9** were replaced with genuine read-only programmatic verification (runtime artifact checks, `np.isclose` threshold reconstruction, timestamp ordering, and static AST code inspection). **Zero models were retrained and no thresholds, predictions, metrics, or datasets were modified.** Demonstrable SHA-256 evidence recorded inside `29_Protocol_B_Threshold_Calibration_Audit.ipynb`: original guarded-file verification **`27/27`** unchanged (`12` raw NASA files + `12` Protocol B `Strategy_B_FullTrain` bundles + `3` Protocol A/B reports & metadata); appended audit-only cell verifies **`12/12`** Protocol B `Strategy_B_FullTrain` bundles and **`4/4`** Method C bundles against their saved SHA-256 manifests. *(An external wrapper script's separate pre/post file snapshot is excluded from the notebook-evidenced count.)*

> **Empirical Calibration Caveat:** `p99` and `p995` are **empirical** thresholds derived from the experimental `cycles 1..30` healthy-reference assumption and **not** formal `1%` or `0.5%` false-alarm guarantees. Operating cycles within the same engine are temporally autocorrelated.

- **`[PASS]`** 1. Detector-fit and calibration engine IDs do not overlap (runtime) — *sum(fit∩cal)=0 across 4 LODO JSON split files*
- **`[PASS]`** 2. Detector-fit and validation engine IDs do not overlap (runtime) — *sum(fit∩iva)=0 across 4 LODO JSON split files*
- **`[PASS]`** 3. Calibration and validation engine IDs do not overlap (runtime) — *sum(cal∩iva)=0 across 4 LODO JSON split files*
- **`[PASS]`** 4. Held-out engine IDs do not overlap source engine IDs (runtime) — *Method C sum(ho∩all)=0; PB retro sum(ho∩src)=0*
- **`[PASS]`** 5. No held-out data entered preprocessing fitting (runtime+log) — *16 logged fits sum(ho_ov)=0; op_mean_d=0.00e+00, reg_mean_d=0.00e+00*
- **`[PASS]`** 6. No calibration data entered preprocessing fitting (runtime) — *op_scaler/kmeans/reg_params/fp_scaler match df_fit ONLY (max fp_mean_d=0.00e+00)*
- **`[WARNING]`** 7. Fit-only data isolation incl. Isolation Forest (runtime+AST) — *Runtime: op/km/reg/fp match df_fit ONLY (0.00e+00/0.00e+00/0.00e+00); AST code inspection: det_c.fit args=[['X_fit_hs'], ['X_ft_hs']] (IF does not store row IDs)*
- **`[PASS]`** 8. Independent calibration source & threshold reconstruction (runtime+AST) — *16/16 saved thresholds (p99/p995/conf_row/conf_eng) reconstructed from cal_eng ONLY via np.isclose (max_diff=0.00e+00); zero labels in cal block=True*
- **`[PASS]`** 9. Held-out data sequence & frozen bundle scoring (timestamps+runtime+AST) — *frozen_utc<=bundle_mtime<=val_mtime<=ho_mtime on 4/4 LODO; saved ho preds vs reloaded bundle max_diff=5.55e-17; AST order cal<dump<load<score<save=True*
- **`[PASS]`** 10. All 28 features match Protocol A schema exactly (runtime) — *4/4 bundles match Protocol A exact 28-feature list & order*
- **`[PASS]`** 11. No future-cycle leakage via half-life truncation (runtime) — *max causal diff=0.000e+00*
- **`[PASS]`** 12. No target/RUL leakage & zero test/RUL CSV loads (AST+schema) — *forbidden_in_features=0; AST test/RUL read_csv count=0*
- **`[PASS]`** 13. Saved Method C model reload reproduces predictions (runtime) — *4/4 saved heldout_preds vs frozen bundle max_diff=5.55e-17*
- **`[PASS]`** 14. Previous Protocol B bundles unchanged vs manifest SHA-256 — *12/12 Strategy_B Protocol B bundles SHA-256 verified unchanged*
- **`[PASS]`** 15. Exact reproduction of Protocol B OOF thresholds (saved CSV) — *max |repro_p99 - saved_p99|=0.000e+00*
- **`[WARNING]`** 16. Empirical threshold & temporal-autocorrelation caveat — *p99 & p995 are empirical thresholds (NOT formal 1% / 0.5% FAR guarantees); cycles within an engine are autocorrelated; max KS(OOF vs final)=0.0337; max fold p99 range=0.0775*

### Audit-Only Correction Summary
| Item | Original | Corrected |
|---|---|---|
| Overall Status | `PASS WITH WARNING` (`15/1/0`, Checks 7–9 hardcoded) | **`PASS WITH WARNING` (`14/2/0`, zero hardcoded PASS)** |
| Check 7 (Fit-Only Isolation) | Hardcoded `PASS` | Programmatic `WARNING` (runtime `op_scaler`/`kmeans`/`reg_params`/`fp_scaler` exact match vs `df_fit` ONLY to `0.00e+00`; AST shows `make_if().fit()` called only on `X_fit_hs` and OOF `X_ft_hs`; scikit-learn `IsolationForest` does not store row IDs inside the estimator) |
| Check 8 (Independent Calibration) | Hardcoded `PASS` | Programmatic `PASS` (`16/16` thresholds reconstructed via `np.isclose`, `max_diff=0.00e+00`, `0` overlap, `0` labels in cal block) |
| Check 9 (Held-Out Sequence) | Hardcoded `PASS` | Programmatic `PASS` (`frozen_utc <= bundle_mtime <= val_mtime <= ho_mtime` on `4/4` LODO; reloaded predictions `max_diff=5.55e-17`; AST order verified) |
| Remaining Warnings | `1` (#16) | **`2` (#7: IF estimator does not store row IDs; #16: empirical `p99`/`p995` thresholds, temporal autocorrelation, fold-wise OOF shift)** |
| Models / Hashes / Metrics / Raw Data | Baseline | **Unchanged — notebook-evidenced SHA-256: `27/27` guarded files (original run), plus `12/12` Protocol B `Strategy_B_FullTrain` & `4/4` Method C bundles vs manifests (audit-only cell)** |

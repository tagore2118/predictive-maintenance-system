# NASA C-MAPSS FD003 — Classification Cross-Dataset Verification Report

- **Overall Status:** **PASS** (`17/17` passed, `0` failed)
- **Frozen Source Model:** **`Branch A — Gradient Boosting`** (`default untuned`, `82` features, **no scaler / no regime normalisation**)
- **Frozen Threshold:** **`0.430`** (`max F1 s.t. Recall >= 0.95` on FD003 validation)
- **Source Model SHA-256:** `3b74248619415b173425962eb6849a242bbebf6cf3925133f162f2fb67046d78`

## Consolidated Comparison (FD003 Source vs Frozen Target Evaluation)

| Dataset | Protocol | Rows | Positives | PR-AUC | ROC-AUC | F1 | Precision | Recall | BalAcc | Accuracy | CM (TN/FP/FN/TP) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FD003 (Source Val) | Cycle-level | 4708 | 620 | 0.9919 | 0.9987 | 0.9537 | 0.9446 | 0.9629 | 0.9772 | 0.9877 | 4053/35/23/597 |
| FD003 (Source Test) | Cycle-level | 16596 | 291 | 0.9597 | 0.9992 | 0.8719 | 0.8452 | 0.9003 | 0.9487 | 0.9954 | 16257/48/29/262 |
| FD003 (Source Test) | Final-cycle | 100 | 20 | 0.9883 | 0.9969 | 0.9268 | 0.9048 | 0.9500 | 0.9625 | 0.9700 | 78/2/1/19 |
| FD001 | Cycle-level | 13096 | 332 | 0.9468 | 0.9984 | 0.8355 | 0.8993 | 0.7801 | 0.8889 | 0.9922 | 12735/29/73/259 |
| FD001 | Final-cycle | 100 | 25 | 0.9889 | 0.9963 | 0.9388 | 0.9583 | 0.9200 | 0.9533 | 0.9700 | 74/1/2/23 |
| FD002 | Cycle-level | 33991 | 1087 | 0.0687 | 0.5511 | 0.0644 | 0.0339 | 0.6339 | 0.5189 | 0.4114 | 13294/19610/398/689 |
| FD002 | Final-cycle | 259 | 61 | 0.3161 | 0.5004 | 0.3226 | 0.2244 | 0.5738 | 0.4813 | 0.4324 | 77/121/26/35 |
| FD004 | Cycle-level | 41214 | 864 | 0.0539 | 0.5568 | 0.0441 | 0.0228 | 0.6389 | 0.5267 | 0.4192 | 16725/23625/312/552 |
| FD004 | Final-cycle | 248 | 53 | 0.2572 | 0.5182 | 0.3069 | 0.2132 | 0.5472 | 0.4992 | 0.4718 | 88/107/24/29 |

## Target Dataset Compatibility (16 FD003 Sensors)

| Dataset | Test Eng | Test Rows | Cycle Pos (%) | Final Pos (%) | Constant in Raw Test (of 16) | Causal Trunc Diff |
|---|---:|---:|---:|---:|---|---:|
| FD001 | 100 | 13096 | 332 (2.54%) | 25 (25.00%) | `s10` | 0.0e+00 |
| FD002 | 259 | 33991 | 1087 (3.20%) | 61 (23.55%) | `None` | 0.0e+00 |
| FD004 | 248 | 41214 | 864 (2.10%) | 53 (21.37%) | `None` | 0.0e+00 |

## Verification Checklist (17/17)

- **`[PASS]`** 1. Correct source model selected — *Branch B not selected; frozen Branch A Gradient Boosting used*
- **`[PASS]`** 2. Source model SHA-256 unchanged — *3b74248619415b173425962e...*
- **`[PASS]`** 3. Frozen classification threshold unchanged — *thr = 0.4300 (no target-specific tuning)*
- **`[PASS]`** 4. Exact feature names and order preserved — *FD003 repro max |diff| = 1.819e-12*
- **`[PASS]`** 5. Feature count matches source model — *82 features*
- **`[PASS]`** 6. No target dataset used for retraining — *Zero .fit() calls performed in notebook*
- **`[PASS]`** 7. No target dataset used for recalibration — *Single frozen threshold 0.430 applied to all targets*
- **`[PASS]`** 8. No new preprocessing fitting — *No scaler/KMeans/imputer refitted on target datasets*
- **`[PASS]`** 9. No future-cycle leakage — *half-life max |diff| -> FD001:0.0e+00, FD002:0.0e+00, FD004:0.0e+00*
- **`[PASS]`** 10. No target leakage — *Only 82 sensor/cycle features passed to predict_proba()*
- **`[PASS]`** 11. Correct classification label construction — *failure_within_30 = 1 iff RUL <= 30 verified on FD001/FD002/FD004*
- **`[PASS]`** 12. Correct official RUL alignment — *FD001=100, FD002=259, FD004=248 engines matched to RUL_FD00X.txt*
- **`[PASS]`** 13. Correct cycle-level evaluation — *Independent PR-AUC recomputation matched (< 1e-12)*
- **`[PASS]`** 14. Correct final-cycle evaluation — *Independent F1 recomputation matched on 100/259/248 final cycles*
- **`[PASS]`** 15. Deterministic predictions — *repeat predict_proba max |diff| = 0.000e+00*
- **`[PASS]`** 16. Original FD003 artifacts unchanged — *SHA-256 verified: raw_13=True, src_cls=True*
- **`[PASS]`** 17. All target datasets evaluated successfully — *FD001, FD002, FD004 evaluated under both cycle-level & final-cycle protocols*

## Generalisation Notes & Limitations
- **Single-condition vs multi-condition domain shift:** FD003 is single sea-level operating condition; applying its raw unnormalised features directly to FD002/FD004 (6 operating conditions) exposes the model to massive operating-setting-induced sensor shifts.
- **No fault-mode attribution claim:** We report empirical generalisation across datasets without attributing performance differences to an unlabelled specific fault mode.
- **Strictly frozen evaluation:** Zero retraining, zero recalibration, and zero threshold optimisation were performed on FD001, FD002, or FD004.

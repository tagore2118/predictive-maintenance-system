# NASA C-MAPSS — Complete `4 × 4` Classification Cross-Dataset Verification Report

- **Overall Status:** **PASS WITH WARNING** (`11` PASS, `1` WARNING, `0` FAIL / `12` total)
- **Evaluations:** `16` source–target pairs × `2` protocols (`cycle_level` & `final_cycle`) = **`32` live frozen evaluations**
- **Best Off-Diagonal Generaliser (by Mean Final-Cycle F1):** **`FD004`** (mean off-diagonal FC F1=`0.9372`, min=`0.9000`, mean off-diagonal FC PR-AUC=`0.9874`)
- **Most Difficult Target (by Mean Off-Diagonal Final-Cycle F1):** **`FD004`** (mean FC F1=`0.4287`, mean FC PR-AUC=`0.4047`)

## 1. Source-Model Configuration Table (Verified Against Saved Artifacts)
| Source | Branch | Algorithm | Sensors | Features | Frozen Thr | Artifact Path | SHA-256 |
|---|---|---|---:|---:|---:|---|---|
| **FD001** | Single (raw) | Logistic Regression | 14 | 72 | `0.500` | `Models\Classification\best_fd001_classifier_pipeline.joblib` | `6cbd7a55fdc7471e30b8d578b5110aa0227b343539ace785d8f1611621b7f817` |
| **FD002** | Branch B (regime-norm) | Logistic Regression | 14 | 72 | `0.675` | `Models\Classification\fd002_final_selected_pipeline.joblib` | `e2c82939f89fe0b913dbf4db90ea03ca3d3f199fcdd85de79700130cb32770ae` |
| **FD003** | Branch A (raw) | Gradient Boosting | 16 | 82 | `0.430` | `Results\FD003\Classification\fd003_best_classifier_bundle.joblib` | `3b74248619415b173425962eb6849a242bbebf6cf3925133f162f2fb67046d78` |
| **FD004** | Branch B (regime-norm) | XGBoost | 16 | 82 | `0.620` | `Results\FD004\Classification\Models\FD004_final_selected_model_bundle.joblib` | `51b9b561b5ab978267d1dc75aa0549f7de2613292867dfb7169f35548e61d29a` |

## 2. Cycle-Level `4 × 4` F1-Score Matrix
| Source Model | FD001 | FD002 | FD003 | FD004 |
|---|---:|---:|---:|---:|
| **FD001** (Single (raw), Logistic Regression, `thr=0.500`) | 0.8636 | 0.0884 | 0.3763 | 0.0460 |
| **FD002** (Branch B (regime-norm), Logistic Regression, `thr=0.675`) | 0.8043 | 0.8702 | 0.3445 | 0.6812 |
| **FD003** (Branch A (raw), Gradient Boosting, `thr=0.430`) | 0.8355 | 0.0644 | 0.8719 | 0.0441 |
| **FD004** (Branch B (regime-norm), XGBoost, `thr=0.620`) | 0.8370 | 0.8676 | 0.8604 | 0.8385 |

## 3. Final-Cycle `4 × 4` F1-Score Matrix
| Source Model | FD001 | FD002 | FD003 | FD004 |
|---|---:|---:|---:|---:|
| **FD001** (Single (raw), Logistic Regression, `thr=0.500`) | 0.9412 | 0.3167 | 0.5000 | 0.2376 |
| **FD002** (Branch B (regime-norm), Logistic Regression, `thr=0.675`) | 0.9796 | 0.9760 | 0.5000 | 0.7416 |
| **FD003** (Branch A (raw), Gradient Boosting, `thr=0.430`) | 0.9388 | 0.3226 | 0.9268 | 0.3069 |
| **FD004** (Branch B (regime-norm), XGBoost, `thr=0.620`) | 0.9434 | 0.9683 | 0.9000 | 0.9009 |

## 4. Cycle-Level `4 × 4` PR-AUC Matrix
| Source Model | FD001 | FD002 | FD003 | FD004 |
|---|---:|---:|---:|---:|
| **FD001** (Single (raw), Logistic Regression, `thr=0.500`) | 0.9488 | 0.0385 | 0.2818 | 0.0221 |
| **FD002** (Branch B (regime-norm), Logistic Regression, `thr=0.675`) | 0.9241 | 0.9583 | 0.2306 | 0.5899 |
| **FD003** (Branch A (raw), Gradient Boosting, `thr=0.430`) | 0.9468 | 0.0687 | 0.9597 | 0.0539 |
| **FD004** (Branch B (regime-norm), XGBoost, `thr=0.620`) | 0.9450 | 0.9520 | 0.9507 | 0.8845 |

## 5. Final-Cycle `4 × 4` PR-AUC Matrix
| Source Model | FD001 | FD002 | FD003 | FD004 |
|---|---:|---:|---:|---:|
| **FD001** (Single (raw), Logistic Regression, `thr=0.500`) | 0.9938 | 0.2607 | 0.4659 | 0.2228 |
| **FD002** (Branch B (regime-norm), Logistic Regression, `thr=0.675`) | 0.9985 | 0.9979 | 0.4634 | 0.7339 |
| **FD003** (Branch A (raw), Gradient Boosting, `thr=0.430`) | 0.9889 | 0.3161 | 0.9883 | 0.2572 |
| **FD004** (Branch B (regime-norm), XGBoost, `thr=0.620`) | 0.9859 | 0.9970 | 0.9792 | 0.9812 |

## 6. Off-Diagonal Generalisation Ranking (Excluding Self-Evaluation Diagonal)
| Rank | Source | Mean Off-Diag FC F1 | Min Off-Diag FC F1 | Mean Off-Diag FC PR-AUC | Mean Off-Diag Cyc F1 | Mean Off-Diag Cyc PR-AUC |
|---:|---|---:|---:|---:|---:|---:|
| 1 | **FD004** | 0.9372 | 0.9000 | 0.9874 | 0.8550 | 0.9492 |
| 2 | **FD002** | 0.7404 | 0.5000 | 0.7319 | 0.6100 | 0.5815 |
| 3 | **FD003** | 0.5227 | 0.3069 | 0.5207 | 0.3147 | 0.3565 |
| 4 | **FD001** | 0.3514 | 0.2376 | 0.3165 | 0.1702 | 0.1141 |

## 7. Complete Final-Cycle Results (`16` Pairs)
| Source | Target | Thr | Acc | Prec | Rec | F1 | ROC-AUC | PR-AUC | BalAcc | CM (`TN/FP/FN/TP`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FD001 | FD001 | 0.500 | 0.9700 | 0.9231 | 0.9600 | 0.9412 | 0.9979 | 0.9938 | 0.9667 | `73/2/1/24` |
| FD001 | FD002 | 0.500 | 0.6834 | 0.3220 | 0.3115 | 0.3167 | 0.5400 | 0.2607 | 0.5547 | `158/40/42/19` |
| FD001 | FD003 | 0.500 | 0.8600 | 0.8750 | 0.3500 | 0.5000 | 0.4963 | 0.4659 | 0.6687 | `79/1/13/7` |
| FD001 | FD004 | 0.500 | 0.6895 | 0.2500 | 0.2264 | 0.2376 | 0.5208 | 0.2228 | 0.5209 | `159/36/41/12` |
| FD002 | FD001 | 0.675 | 0.9900 | 1.0000 | 0.9600 | 0.9796 | 0.9995 | 0.9985 | 0.9800 | `75/0/1/24` |
| FD002 | FD002 | 0.675 | 0.9884 | 0.9531 | 1.0000 | 0.9760 | 0.9993 | 0.9979 | 0.9924 | `195/3/0/61` |
| FD002 | FD003 | 0.675 | 0.8600 | 0.8750 | 0.3500 | 0.5000 | 0.4725 | 0.4634 | 0.6687 | `79/1/13/7` |
| FD002 | FD004 | 0.675 | 0.9073 | 0.9167 | 0.6226 | 0.7416 | 0.7562 | 0.7339 | 0.8036 | `192/3/20/33` |
| FD003 | FD001 | 0.430 | 0.9700 | 0.9583 | 0.9200 | 0.9388 | 0.9963 | 0.9889 | 0.9533 | `74/1/2/23` |
| FD003 | FD002 | 0.430 | 0.4324 | 0.2244 | 0.5738 | 0.3226 | 0.5004 | 0.3161 | 0.4813 | `77/121/26/35` |
| FD003 | FD003 | 0.430 | 0.9700 | 0.9048 | 0.9500 | 0.9268 | 0.9969 | 0.9883 | 0.9625 | `78/2/1/19` |
| FD003 | FD004 | 0.430 | 0.4718 | 0.2132 | 0.5472 | 0.3069 | 0.5182 | 0.2572 | 0.4992 | `88/107/24/29` |
| FD004 | FD001 | 0.620 | 0.9700 | 0.8929 | 1.0000 | 0.9434 | 0.9952 | 0.9859 | 0.9800 | `72/3/0/25` |
| FD004 | FD002 | 0.620 | 0.9846 | 0.9385 | 1.0000 | 0.9683 | 0.9991 | 0.9970 | 0.9899 | `194/4/0/61` |
| FD004 | FD003 | 0.620 | 0.9600 | 0.9000 | 0.9000 | 0.9000 | 0.9950 | 0.9792 | 0.9375 | `78/2/2/18` |
| FD004 | FD004 | 0.620 | 0.9556 | 0.8621 | 0.9434 | 0.9009 | 0.9943 | 0.9812 | 0.9512 | `187/8/3/50` |

## 8. Feature Compatibility Observations
- All `16` source–target combinations reproduced exact feature names, counts (`72` for FD001/FD002, `82` for FD003/FD004), and orderings with `0` missing columns, `0` extra columns, and `causal_trunc_diff = 0.0`.
- `s10` is constant in raw `FD001` test data when evaluated by `FD003` or `FD004` (`82`-feature models); preserved unmodified without refitting or altering schemas.
- Class prevalence differs substantially between `cycle_level` (`2.10%–3.20%`) and `final_cycle` (`20.00%–25.00%`), which naturally lowers cycle-level precision/F1 relative to final-cycle metrics.

## 9. Verification Checklist (12 Checks)

- **`[PASS]`** 1. All 16 source-target combinations evaluated — *16 cycle-level + 16 final-cycle = 32 evaluations*
- **`[PASS]`** 2. Exact model hashes match original artifacts — *FD001-FD004 SHA-256 verified against saved artifacts*
- **`[PASS]`** 3. Frozen thresholds unchanged — *FD001=0.500, FD002=0.675, FD003=0.430, FD004=0.620*
- **`[PASS]`** 4. No training or fitting during evaluation — *Zero .fit() calls executed*
- **`[PASS]`** 5. No feature-order mismatch — *Exact feature schema & order for all 16 pairs*
- **`[PASS]`** 6. No target leakage — *Only model features passed to predict_proba()*
- **`[PASS]`** 7. No future-cycle leakage — *Half-life truncation max |diff|=0.000e+00*
- **`[PASS]`** 8. Official RUL alignment correct — *FD001=100, FD002=259, FD003=100, FD004=248 matched RUL_FD00X.txt*
- **`[PASS]`** 9. Source self-evaluation reproduces published metrics — *max diff vs prior reports: {'FD001': 0.0, 'FD002': 0.0, 'FD003': 3e-05, 'FD004': 4e-05}*
- **`[PASS]`** 10. Deterministic predictions reproducible — *max repeat predict_proba diff=0.000e+00*
- **`[PASS]`** 11. Original notebooks, models, preprocessing & raw files unchanged — *26/26 SHA-256 unchanged*
- **`[WARNING]`** 12. Single-condition raw models show multi-condition shift — *FD001 & FD003 unnormalised raw models fail on FD002/FD004 (expected domain shift, documented transparently)*

## 10. Overall Findings & Limitations
- **Operating-condition normalisation (Branch B) is decisive:** Unnormalised single-condition models (`FD001`, `FD003`) experience severe domain-shift degradation when applied to 6-condition datasets (`FD002`, `FD004`).
- **Zero retraining / zero recalibration:** Performance differences reflect genuine frozen-model transferability under operating-condition, fault-mode, and class-prevalence differences. No causal attribution beyond observed distribution differences is claimed.
- **Prior note on FD004 CV audit:** As documented in `FD004_RUL_Cross_Dataset_Verification_Report.md`, FD004 Branch B preprocessing (`op_scaler`, `KMeans(6)`, regime stats) was fitted on the full `199`-engine training split before `GroupKFold(3)` (0 validation/test leakage).
- `causal_max_diff = 0.000e+00` | `repro_max_diff = 0.000e+00` | `unchanged_guarded = 26/26`

# NASA C-MAPSS — Unified Anomaly Detection Protocol B (LODO) Report

- **Overall Verification Status:** **`PASS`** (`18` PASS, `0` WARNING, `0` FAIL / `18` total)
- **Total Frozen Bundles Saved:** `24` (`4` LODO × `2` strategies × `3` algorithms) under `Models/Anomaly_Detection/Protocol_B/`
- **Feature Schema:** Exact **`28` common anomaly features** (`14` common sensors + `14` causal `_rmean10`)
- **Training-Side Inner Validation Leader (`Strategy_B_FullTrain`, mean inner-val PR-AUC):** **`One-Class SVM`** (`0.8556`)

## 1. Executive Summary
All four Leave-One-Dataset-Out (LODO) experiments completed cleanly with **zero leakage** across `18/18` verification checks (`max_causal_diff=0.000e+00`, `max_reload_diff=0.000e+00`, `max_repro_diff=0.000e+00`). Neither official NASA test files nor official RUL files were loaded. On the **709 held-out engines (`160,359` rows)** pooled across the four LODO runs under primary `Strategy_B_FullTrain`, every algorithm maintained strong zero-shot ranking (`PR-AUC`, `ROC-AUC`), while dataset-level domain shift produced measurable threshold-calibration and proxy-FAR differences versus Protocol A (in-domain).

## 2. Experiment Design & 3. Four LODO Configurations
| Held-Out Dataset | Source Datasets (Train + Inner-Val) | `inner_tr` Eng (`HR` Rows) | `inner_va` Eng | Held-Out Eng (`Rows`) | Proxy Pos (`%`) |
|---|---|---:|---:|---:|---:|
| **FD001** | `FD002+FD003+FD004` | 487 (14,610) | 122 | 100 (20,631) | 3,100 (15.03%) |
| **FD002** | `FD001+FD003+FD004` | 359 (10,770) | 90 | 260 (53,759) | 8,060 (14.99%) |
| **FD003** | `FD001+FD002+FD004` | 487 (14,610) | 122 | 100 (24,720) | 3,100 (12.54%) |
| **FD004** | `FD001+FD002+FD003` | 368 (11,040) | 92 | 249 (61,249) | 7,719 (12.60%) |

## 4. Dataset Split Details & 5. Preprocessing Methodology
- **Inner split:** Each of the 3 source datasets is split independently (`80%` `inner_tr` / `20%` `inner_va`, `GroupShuffleSplit(random_state=42)`), then combined. Held-out dataset is excluded completely.
- **Primary (`Strategy_B_FullTrain`):** Fresh `StandardScaler(setting_1..3) + KMeans(6, n_init=20, rs=42)` + regime sensor mean/std fitted on full trajectories of `inner_tr` engines only; applied before causal `rmean10`.
- **Secondary (`Strategy_A_HealthyOnly`):** Same pipeline fitted on `cycles 1..30` of `inner_tr` engines only.
- **Feature scaling:** `SimpleImputer(median) + StandardScaler()` fitted strictly on `inner_tr` healthy-reference rows (`cycles 1..30`).

## 6. Feature Schema & 7. Algorithm Configurations
- **Exact `28` features:** `s2, s3, s4, s7, s8, s9, s11, s12, s13, s14, s15, s17, s20, s21` + their `14` causal `_rmean10` (`window=10, min_periods=1`). Matches Protocol A exactly.
- `Isolation Forest`: `n_estimators=200, contamination='auto', random_state=42` (`-score_samples`).
- `LOF (novelty=True)`: `novelty=True, n_neighbors=35, contamination='auto'` (`-score_samples`).
- `One-Class SVM`: `kernel='rbf', nu=0.01, gamma=0.01` (`-decision_function`).

## 8. Threshold Selection
- **Primary (label-free):** `train_p99` (99th percentile of **GroupKFold(3) OOF** healthy-reference anomaly scores on `inner_tr` engines; `train_p995` diagnostic also reported).
- **Secondary (proxy-guided):** `val_opt_f1` (`max F1 s.t. Recall >= 0.90`) selected strictly on `inner_va` engines before touching held-out data.

## 9. Training-Side Inner Validation Metrics (`Strategy_B_FullTrain` Mean Across 4 LODO Runs)
| Algorithm | Thr Strategy | Mean Inner PR-AUC | Mean Inner ROC-AUC | Mean Inner F1 | Mean Inner Rec | Mean Inner FAR |
|---|---|---:|---:|---:|---:|---:|
| **Isolation Forest** | `train_p99` | 0.8275 | 0.9719 | 0.7590 | 0.8455 | 5.98% |
| **Isolation Forest** | `val_opt_f1` | 0.8275 | 0.9719 | 0.7610 | 0.9015 | 7.35% |
| **LOF (novelty=True)** | `train_p99` | 0.8551 | 0.9744 | 0.7137 | 0.9684 | 11.70% |
| **LOF (novelty=True)** | `val_opt_f1` | 0.8551 | 0.9744 | 0.7737 | 0.9010 | 6.73% |
| **One-Class SVM** | `train_p99` | 0.8556 | 0.9767 | 0.6572 | 0.9919 | 16.12% |
| **One-Class SVM** | `val_opt_f1` | 0.8556 | 0.9767 | 0.7820 | 0.9014 | 6.34% |

## 10. Held-Out Dataset Results (`Strategy_B_FullTrain` Primary)
### A. Combined Pooled Held-Out Results (`709` Engines, `160,359` Rows)
| Algorithm | Thr Strategy | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | Acc | Proxy FAR (`RUL>30`) | HR FAR | CM (`TN/FP/FN/TP`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **Isolation Forest** | `train_p99` | 0.7919 | 0.9637 | 0.6165 | 0.8964 | 0.7306 | 0.9039 | 0.9094 | 8.86% | 2.18% | `126124/12256/2277/19702` |
| **Isolation Forest** | `train_p995` | 0.7919 | 0.9637 | 0.6852 | 0.8373 | 0.7537 | 0.8881 | 0.9250 | 6.11% | 1.08% | `129926/8454/3575/18404` |
| **Isolation Forest** | `val_opt_f1` | 0.7919 | 0.9637 | 0.5426 | 0.8974 | 0.6763 | 0.8887 | 0.8823 | 12.01% | 4.22% | `121754/16626/2254/19725` |
| **LOF (novelty=True)** | `train_p99` | 0.7173 | 0.9471 | 0.4039 | 0.9767 | 0.5714 | 0.8738 | 0.7992 | 22.90% | 7.59% | `106693/31687/513/21466` |
| **LOF (novelty=True)** | `train_p995` | 0.7173 | 0.9471 | 0.4454 | 0.9655 | 0.6096 | 0.8873 | 0.8305 | 19.10% | 5.20% | `111954/26426/759/21220` |
| **LOF (novelty=True)** | `val_opt_f1` | 0.7173 | 0.9471 | 0.5352 | 0.9016 | 0.6716 | 0.8886 | 0.8792 | 12.44% | 2.20% | `121168/17212/2163/19816` |
| **One-Class SVM** | `train_p99` | 0.7261 | 0.9504 | 0.3584 | 0.9949 | 0.5269 | 0.8560 | 0.7551 | 28.29% | 8.89% | `99228/39152/113/21866` |
| **One-Class SVM** | `train_p995` | 0.7261 | 0.9504 | 0.3812 | 0.9923 | 0.5508 | 0.8682 | 0.7781 | 25.59% | 7.76% | `102971/35409/169/21810` |
| **One-Class SVM** | `val_opt_f1` | 0.7261 | 0.9504 | 0.5167 | 0.9072 | 0.6584 | 0.8862 | 0.8710 | 13.48% | 4.27% | `119730/18650/2039/19940` |

### B. Per-Dataset Held-Out Results (`Strategy_B_FullTrain` — `train_p99`, `train_p995` & `val_opt_f1`)
| Held-Out | Algorithm | Thr Strategy | Thr | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | FAR (`RUL>30`) | HR FAR | Fit (s) | Pred (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | Isolation Forest | `train_p99` | 0.6001 | 0.9121 | 0.9829 | 0.6847 | 0.9452 | 0.7941 | 0.9341 | 7.69% | 0.00% | 1.76 | 0.62 |
| **FD001** | LOF (novelty=True) | `train_p99` | 1.5103 | 0.8689 | 0.9728 | 0.5496 | 0.9684 | 0.7012 | 0.9140 | 14.03% | 0.17% | 2.51 | 2.96 |
| **FD001** | One-Class SVM | `train_p99` | 0.6639 | 0.8919 | 0.9789 | 0.4446 | 0.9971 | 0.6149 | 0.8884 | 22.03% | 0.10% | 0.36 | 1.26 |
| **FD001** | Isolation Forest | `train_p995` | 0.6127 | 0.9121 | 0.9829 | 0.7382 | 0.9187 | 0.8186 | 0.9305 | 5.76% | 0.00% | 1.76 | 0.62 |
| **FD001** | LOF (novelty=True) | `train_p995` | 1.6075 | 0.8689 | 0.9728 | 0.5791 | 0.9577 | 0.7218 | 0.9173 | 12.31% | 0.07% | 2.51 | 2.96 |
| **FD001** | One-Class SVM | `train_p995` | 1.7198 | 0.8919 | 0.9789 | 0.4701 | 0.9958 | 0.6387 | 0.8987 | 19.85% | 0.03% | 0.36 | 1.26 |
| **FD001** | Isolation Forest | `val_opt_f1` | 0.5767 | 0.9121 | 0.9829 | 0.6060 | 0.9726 | 0.7467 | 0.9304 | 11.18% | 0.00% | 1.76 | 0.62 |
| **FD001** | LOF (novelty=True) | `val_opt_f1` | 1.7881 | 0.8689 | 0.9728 | 0.6267 | 0.9313 | 0.7492 | 0.9166 | 9.81% | 0.00% | 2.51 | 2.96 |
| **FD001** | One-Class SVM | `val_opt_f1` | 8.8155 | 0.8919 | 0.9789 | 0.6332 | 0.9535 | 0.7611 | 0.9279 | 9.77% | 0.00% | 0.36 | 1.26 |
| **FD002** | Isolation Forest | `train_p99` | 0.5907 | 0.8878 | 0.9788 | 0.7267 | 0.9050 | 0.8061 | 0.9225 | 6.00% | 0.00% | 1.60 | 1.61 |
| **FD002** | LOF (novelty=True) | `train_p99` | 1.4682 | 0.8159 | 0.9623 | 0.5245 | 0.9653 | 0.6797 | 0.9055 | 15.43% | 1.81% | 0.46 | 3.49 |
| **FD002** | One-Class SVM | `train_p99` | 0.3180 | 0.8261 | 0.9691 | 0.4448 | 0.9929 | 0.6143 | 0.8872 | 21.86% | 0.91% | 0.21 | 1.64 |
| **FD002** | Isolation Forest | `train_p995` | 0.6071 | 0.8878 | 0.9788 | 0.7887 | 0.8404 | 0.8137 | 0.9004 | 3.97% | 0.00% | 1.60 | 1.61 |
| **FD002** | LOF (novelty=True) | `train_p995` | 1.5650 | 0.8159 | 0.9623 | 0.5632 | 0.9512 | 0.7075 | 0.9106 | 13.01% | 0.96% | 0.46 | 3.49 |
| **FD002** | One-Class SVM | `train_p995` | 1.0852 | 0.8261 | 0.9691 | 0.4716 | 0.9896 | 0.6388 | 0.8970 | 19.56% | 0.51% | 0.21 | 1.64 |
| **FD002** | Isolation Forest | `val_opt_f1` | 0.6126 | 0.8878 | 0.9788 | 0.8071 | 0.8021 | 0.8046 | 0.8842 | 3.38% | 0.00% | 1.60 | 1.61 |
| **FD002** | LOF (novelty=True) | `val_opt_f1` | 2.0909 | 0.8159 | 0.9623 | 0.7028 | 0.8241 | 0.7586 | 0.8813 | 6.15% | 0.01% | 0.46 | 3.49 |
| **FD002** | One-Class SVM | `val_opt_f1` | 10.0131 | 0.8261 | 0.9691 | 0.7264 | 0.8367 | 0.7777 | 0.8906 | 5.56% | 0.01% | 0.21 | 1.64 |
| **FD003** | Isolation Forest | `train_p99` | 0.6038 | 0.7939 | 0.9593 | 0.4860 | 0.9306 | 0.6386 | 0.8948 | 14.11% | 5.47% | 2.20 | 1.07 |
| **FD003** | LOF (novelty=True) | `train_p99` | 1.5067 | 0.8539 | 0.9751 | 0.4520 | 0.9877 | 0.6202 | 0.9080 | 17.17% | 5.70% | 1.82 | 3.43 |
| **FD003** | One-Class SVM | `train_p99` | 0.8817 | 0.8133 | 0.9660 | 0.3475 | 0.9971 | 0.5154 | 0.8643 | 26.85% | 10.77% | 1.47 | 2.56 |
| **FD003** | Isolation Forest | `train_p995` | 0.6234 | 0.7939 | 0.9593 | 0.5504 | 0.8842 | 0.6785 | 0.8903 | 10.36% | 2.83% | 2.20 | 1.07 |
| **FD003** | LOF (novelty=True) | `train_p995` | 1.6209 | 0.8539 | 0.9751 | 0.4864 | 0.9800 | 0.6501 | 0.9158 | 14.84% | 4.17% | 1.82 | 3.43 |
| **FD003** | One-Class SVM | `train_p995` | 2.5013 | 0.8133 | 0.9660 | 0.3773 | 0.9955 | 0.5472 | 0.8799 | 23.56% | 9.10% | 1.47 | 2.56 |
| **FD003** | Isolation Forest | `val_opt_f1` | 0.5764 | 0.7939 | 0.9593 | 0.4226 | 0.9671 | 0.5881 | 0.8888 | 18.95% | 7.53% | 2.20 | 1.07 |
| **FD003** | LOF (novelty=True) | `val_opt_f1` | 1.8239 | 0.8539 | 0.9751 | 0.5424 | 0.9677 | 0.6952 | 0.9253 | 11.71% | 2.13% | 1.82 | 3.43 |
| **FD003** | One-Class SVM | `val_opt_f1` | 9.5212 | 0.8133 | 0.9660 | 0.4814 | 0.9665 | 0.6426 | 0.9086 | 14.93% | 6.37% | 1.47 | 2.56 |
| **FD004** | Isolation Forest | `train_p99` | 0.6136 | 0.7722 | 0.9568 | 0.5632 | 0.8541 | 0.6788 | 0.8793 | 9.55% | 4.02% | 2.07 | 2.57 |
| **FD004** | LOF (novelty=True) | `train_p99` | 1.6268 | 0.7072 | 0.9418 | 0.2922 | 0.9874 | 0.4510 | 0.8213 | 34.49% | 17.38% | 1.07 | 6.30 |
| **FD004** | One-Class SVM | `train_p99` | 0.6738 | 0.6769 | 0.9344 | 0.2826 | 0.9951 | 0.4402 | 0.8154 | 36.42% | 19.99% | 0.65 | 3.38 |
| **FD004** | Isolation Forest | `train_p995` | 0.6293 | 0.7722 | 0.9568 | 0.6405 | 0.7826 | 0.7045 | 0.8596 | 6.33% | 1.93% | 2.07 | 2.57 |
| **FD004** | LOF (novelty=True) | `train_p995` | 1.7585 | 0.7072 | 0.9418 | 0.3330 | 0.9776 | 0.4968 | 0.8476 | 28.23% | 12.10% | 1.07 | 6.30 |
| **FD004** | One-Class SVM | `train_p995` | 1.7746 | 0.6769 | 0.9344 | 0.2997 | 0.9925 | 0.4604 | 0.8291 | 33.44% | 17.88% | 0.65 | 3.38 |
| **FD004** | Isolation Forest | `val_opt_f1` | 0.5831 | 0.7722 | 0.9568 | 0.4454 | 0.9389 | 0.6042 | 0.8851 | 16.86% | 8.98% | 2.07 | 2.57 |
| **FD004** | LOF (novelty=True) | `val_opt_f1` | 2.0970 | 0.7072 | 0.9418 | 0.4179 | 0.9440 | 0.5793 | 0.8772 | 18.97% | 5.41% | 1.07 | 6.30 |
| **FD004** | One-Class SVM | `val_opt_f1` | 7.8913 | 0.6769 | 0.9344 | 0.3934 | 0.9385 | 0.5544 | 0.8649 | 20.87% | 9.60% | 0.65 | 3.38 |

### C. Secondary Preprocessing (`Strategy_A_HealthyOnly` — `train_p99` & `val_opt_f1`)
| Held-Out | Algorithm | Thr Strategy | PR-AUC | ROC-AUC | Prec | Rec | F1 | FAR (`RUL>30`) | HR FAR |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | Isolation Forest | `train_p99` | 0.9245 | 0.9845 | 0.6750 | 0.9494 | 0.7890 | 8.08% | 0.00% |
| **FD001** | LOF (novelty=True) | `train_p99` | 0.8720 | 0.9733 | 0.5320 | 0.9735 | 0.6880 | 15.14% | 0.33% |
| **FD001** | One-Class SVM | `train_p99` | 0.8932 | 0.9788 | 0.4303 | 0.9971 | 0.6012 | 23.34% | 0.23% |
| **FD001** | Isolation Forest | `val_opt_f1` | 0.9245 | 0.9845 | 0.6400 | 0.9610 | 0.7683 | 9.56% | 0.00% |
| **FD001** | LOF (novelty=True) | `val_opt_f1` | 0.8720 | 0.9733 | 0.6261 | 0.9355 | 0.7501 | 9.88% | 0.00% |
| **FD001** | One-Class SVM | `val_opt_f1` | 0.8932 | 0.9788 | 0.6332 | 0.9532 | 0.7609 | 9.77% | 0.00% |
| **FD002** | Isolation Forest | `train_p99` | 0.8828 | 0.9772 | 0.7550 | 0.8639 | 0.8058 | 4.94% | 0.01% |
| **FD002** | LOF (novelty=True) | `train_p99` | 0.8010 | 0.9610 | 0.5225 | 0.9679 | 0.6786 | 15.60% | 1.27% |
| **FD002** | One-Class SVM | `train_p99` | 0.7932 | 0.9626 | 0.4455 | 0.9897 | 0.6144 | 21.72% | 1.00% |
| **FD002** | Isolation Forest | `val_opt_f1` | 0.8828 | 0.9772 | 0.8176 | 0.7754 | 0.7960 | 3.05% | 0.00% |
| **FD002** | LOF (novelty=True) | `val_opt_f1` | 0.8010 | 0.9610 | 0.6917 | 0.8218 | 0.7511 | 6.46% | 0.01% |
| **FD002** | One-Class SVM | `val_opt_f1` | 0.7932 | 0.9626 | 0.7044 | 0.8135 | 0.7550 | 6.02% | 0.01% |
| **FD003** | Isolation Forest | `train_p99` | 0.8016 | 0.9681 | 0.4492 | 0.9819 | 0.6164 | 17.27% | 5.77% |
| **FD003** | LOF (novelty=True) | `train_p99` | 0.8461 | 0.9737 | 0.4267 | 0.9919 | 0.5967 | 19.11% | 4.30% |
| **FD003** | One-Class SVM | `train_p99` | 0.8217 | 0.9694 | 0.3240 | 0.9994 | 0.4894 | 29.89% | 10.90% |
| **FD003** | Isolation Forest | `val_opt_f1` | 0.8016 | 0.9681 | 0.4261 | 0.9884 | 0.5955 | 19.09% | 6.33% |
| **FD003** | LOF (novelty=True) | `val_opt_f1` | 0.8461 | 0.9737 | 0.5296 | 0.9719 | 0.6856 | 12.38% | 0.67% |
| **FD003** | One-Class SVM | `val_opt_f1` | 0.8217 | 0.9694 | 0.4612 | 0.9794 | 0.6271 | 16.41% | 3.33% |
| **FD004** | Isolation Forest | `train_p99` | 0.7490 | 0.9542 | 0.5230 | 0.8771 | 0.6553 | 11.53% | 5.02% |
| **FD004** | LOF (novelty=True) | `train_p99` | 0.7701 | 0.9604 | 0.3844 | 0.9876 | 0.5534 | 22.81% | 6.20% |
| **FD004** | One-Class SVM | `train_p99` | 0.7607 | 0.9597 | 0.3297 | 0.9969 | 0.4955 | 29.23% | 11.71% |
| **FD004** | Isolation Forest | `val_opt_f1` | 0.7490 | 0.9542 | 0.4537 | 0.9378 | 0.6116 | 16.28% | 7.90% |
| **FD004** | LOF (novelty=True) | `val_opt_f1` | 0.7701 | 0.9604 | 0.5249 | 0.9389 | 0.6733 | 12.25% | 0.95% |
| **FD004** | One-Class SVM | `val_opt_f1` | 0.7607 | 0.9597 | 0.5143 | 0.9361 | 0.6638 | 12.75% | 1.65% |

## 11. Early-Warning Analysis (Held-Out Engines, Mutually Exclusive First Alert — `Strategy_B_FullTrain`)
> Category B (`>30` cycles) is **NOT** counted as a useful early warning.

| Held-Out | Algorithm | Thr Strategy | A: Useful (10–30) | B: Premature (>30) | C: Late (0–9) | D: Post-fail | E: Never | Cat A Mean Lead | Cat A Med Lead | Cycle Proxy FAR |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | Isolation Forest | `train_p99` | 25 (25.0%) | 75 (75.0%) | 0 | 0 | 0 (0.0%) | 24.28 | 23.0 | 7.69% |
| **FD001** | LOF (novelty=True) | `train_p99` | 14 (14.0%) | 86 (86.0%) | 0 | 0 | 0 (0.0%) | 24.07 | 23.5 | 14.03% |
| **FD001** | One-Class SVM | `train_p99` | 3 (3.0%) | 97 (97.0%) | 0 | 0 | 0 (0.0%) | 27.33 | 27.0 | 22.03% |
| **FD001** | Isolation Forest | `val_opt_f1` | 20 (20.0%) | 80 (80.0%) | 0 | 0 | 0 (0.0%) | 26.95 | 27.0 | 11.18% |
| **FD001** | LOF (novelty=True) | `val_opt_f1` | 25 (25.0%) | 75 (75.0%) | 0 | 0 | 0 (0.0%) | 22.84 | 22.0 | 9.81% |
| **FD001** | One-Class SVM | `val_opt_f1` | 23 (23.0%) | 77 (77.0%) | 0 | 0 | 0 (0.0%) | 24.74 | 24.0 | 9.77% |
| **FD002** | Isolation Forest | `train_p99` | 72 (27.7%) | 188 (72.3%) | 0 | 0 | 0 (0.0%) | 24.1 | 25.0 | 6.00% |
| **FD002** | LOF (novelty=True) | `train_p99` | 14 (5.4%) | 246 (94.6%) | 0 | 0 | 0 (0.0%) | 25.07 | 23.5 | 15.43% |
| **FD002** | One-Class SVM | `train_p99` | 8 (3.1%) | 252 (96.9%) | 0 | 0 | 0 (0.0%) | 26.88 | 26.5 | 21.86% |
| **FD002** | Isolation Forest | `val_opt_f1` | 105 (40.4%) | 152 (58.5%) | 3 | 0 | 0 (0.0%) | 21.73 | 22.0 | 3.38% |
| **FD002** | LOF (novelty=True) | `val_opt_f1` | 110 (42.3%) | 148 (56.9%) | 2 | 0 | 0 (0.0%) | 20.71 | 21.0 | 6.15% |
| **FD002** | One-Class SVM | `val_opt_f1` | 113 (43.5%) | 145 (55.8%) | 2 | 0 | 0 (0.0%) | 20.89 | 20.0 | 5.56% |
| **FD003** | Isolation Forest | `train_p99` | 25 (25.0%) | 75 (75.0%) | 0 | 0 | 0 (0.0%) | 23.16 | 22.0 | 14.11% |
| **FD003** | LOF (novelty=True) | `train_p99` | 5 (5.0%) | 95 (95.0%) | 0 | 0 | 0 (0.0%) | 25.6 | 26.0 | 17.17% |
| **FD003** | One-Class SVM | `train_p99` | 2 (2.0%) | 98 (98.0%) | 0 | 0 | 0 (0.0%) | 27.0 | 27.0 | 26.85% |
| **FD003** | Isolation Forest | `val_opt_f1` | 17 (17.0%) | 83 (83.0%) | 0 | 0 | 0 (0.0%) | 25.12 | 26.0 | 18.95% |
| **FD003** | LOF (novelty=True) | `val_opt_f1` | 15 (15.0%) | 85 (85.0%) | 0 | 0 | 0 (0.0%) | 24.53 | 26.0 | 11.71% |
| **FD003** | One-Class SVM | `val_opt_f1` | 15 (15.0%) | 85 (85.0%) | 0 | 0 | 0 (0.0%) | 24.4 | 25.0 | 14.93% |
| **FD004** | Isolation Forest | `train_p99` | 78 (31.3%) | 169 (67.9%) | 2 | 0 | 0 (0.0%) | 21.03 | 20.0 | 9.55% |
| **FD004** | LOF (novelty=True) | `train_p99` | 7 (2.8%) | 242 (97.2%) | 0 | 0 | 0 (0.0%) | 28.71 | 29.0 | 34.49% |
| **FD004** | One-Class SVM | `train_p99` | 4 (1.6%) | 245 (98.4%) | 0 | 0 | 0 (0.0%) | 26.25 | 26.0 | 36.42% |
| **FD004** | Isolation Forest | `val_opt_f1` | 55 (22.1%) | 194 (77.9%) | 0 | 0 | 0 (0.0%) | 24.64 | 25.0 | 16.86% |
| **FD004** | LOF (novelty=True) | `val_opt_f1` | 44 (17.7%) | 205 (82.3%) | 0 | 0 | 0 (0.0%) | 23.25 | 24.0 | 18.97% |
| **FD004** | One-Class SVM | `val_opt_f1` | 53 (21.3%) | 196 (78.7%) | 0 | 0 | 0 (0.0%) | 22.94 | 24.0 | 20.87% |

## 12. Protocol A (In-Domain) vs Protocol B (Zero-Shot LODO) Comparison (`Strategy_B_FullTrain`)
| Algorithm | Thr Strategy | Mean A PR-AUC | Mean B PR-AUC | Δ PR-AUC | Mean A F1 | Mean B F1 | Δ F1 | Mean A FAR | Mean B FAR | Δ FAR (pp) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Isolation Forest** | `train_p99` | 0.8737 | 0.8415 | -0.0322 | 0.7700 | 0.7294 | -0.0406 | 5.93% | 9.34% | +3.41 |
| **Isolation Forest** | `val_opt_f1` | 0.8737 | 0.8415 | -0.0322 | 0.7577 | 0.6859 | -0.0718 | 7.98% | 12.59% | +4.61 |
| **LOF (novelty=True)** | `train_p99` | 0.8860 | 0.8115 | -0.0746 | 0.7212 | 0.6130 | -0.1082 | 11.67% | 20.28% | +8.62 |
| **LOF (novelty=True)** | `val_opt_f1` | 0.8860 | 0.8115 | -0.0746 | 0.7883 | 0.6956 | -0.0927 | 6.39% | 11.66% | +5.27 |
| **One-Class SVM** | `train_p99` | 0.8836 | 0.8021 | -0.0815 | 0.6519 | 0.5462 | -0.1057 | 16.81% | 26.79% | +9.98 |
| **One-Class SVM** | `val_opt_f1` | 0.8836 | 0.8021 | -0.0815 | 0.7901 | 0.6839 | -0.1061 | 6.34% | 12.78% | +6.44 |

## 13. Domain-Shift Discussion
Differences between Protocol A (in-domain) and Protocol B (unseen held-out dataset) reflect **dataset-level domain shift**, which may arise jointly from differences in **operating-condition mixtures, baseline sensor distributions, engine fleet variance, and fault-mode compositions** (never attribute the gap solely to fault modes!). Notice especially that the **ranking metrics (`PR-AUC`, `ROC-AUC`)** shift modestly compared to **threshold-dependent metrics (`F1`, `Proxy FAR`, `Healthy-Ref FAR`)** — showing that learned anomaly geometry transfers much better than a single frozen absolute score cutoff when baseline sensor offsets shift between unseen fleets.

## 14. Leakage Verification Checklist (18 Checks)

- **`[PASS]`** 1. Held-out dataset engine IDs absent from all train/val splits — *4/4 LODO splits have 0 engine overlap*
- **`[PASS]`** 2. Held-out excluded from operating-setting scaler fitting — *32 BranchB prep fits; all held_out_overlap == 0*
- **`[PASS]`** 3. Held-out excluded from KMeans(6) fitting — *32 fresh KMeans(6, n_init=20) fits; zero held-out rows*
- **`[PASS]`** 4. Held-out excluded from regime normalisation statistics — *Zero held-out observations in regime mean/std*
- **`[PASS]`** 5. Held-out excluded from SimpleImputer fitting — *8/8 full-itr FeaturePipe fits exclude held-out*
- **`[PASS]`** 6. Held-out excluded from feature StandardScaler fitting — *n_samples_seen_ strictly equals inner_tr healthy-ref count*
- **`[PASS]`** 7. Held-out excluded from anomaly detector fitting — *24/24 frozen detectors fitted on inner_tr healthy-ref only*
- **`[PASS]`** 8. Held-out excluded from threshold selection — *24/24 bundles frozen strictly before held-out transform/eval*
- **`[PASS]`** 9. GroupKFold(3) uses globally unique engine groups — *groups=df_itr['global_unit'] across all 4 LODO experiments*
- **`[PASS]`** 10. All fold-specific preprocessing fitted inside every CV fold — *24/24 OOF fold-specific BranchB prep fits logged*
- **`[PASS]`** 11. OOF healthy-ref scores used for train_p99 & train_p995 — *Zero in-sample scores used for threshold calibration*
- **`[PASS]`** 12. Exact 28-feature schema preserved across all 4 LODO exps — *Exact match vs Protocol A 28-feature schema*
- **`[PASS]`** 13. No future-cycle leakage (half-life truncation) — *max causal diff = 0.000e+00*
- **`[PASS]`** 14. No target/RUL leakage into model inputs — *0 forbidden cols; score direction verified on all 4 held-out sets*
- **`[PASS]`** 15. Results are deterministic (repeat diff == 0.0) — *max repeat diff = 0.000e+00*
- **`[PASS]`** 16. Saved model reload reproduces predictions (24/24) — *max reload diff = 0.000e+00*
- **`[PASS]`** 17. Previous Protocol A artifacts unchanged (SHA-256) — *8/8 SHA-256 unchanged*
- **`[PASS]`** 18. Raw NASA files unchanged (SHA-256) & zero test/RUL loads — *12/12 raw files bit-identical; zero test_*.txt/RUL_*.txt loaded*

## 15. Limitations
- First `30` cycles per training engine are an experimental healthy-reference assumption, not NASA-certified healthy ground truth.
- `RUL <= 30` is an engineered near-failure proxy label, not certified anomaly ground truth; flagged cycles at `RUL > 30` may indicate genuine early degradation rather than real-world false alarms.
- Official NASA `test_FD001..4.txt` and `RUL_FD001..4.txt` remain completely untouched in this protocol.
- Held-out results are reported transparently for generalisation analysis and were **never** used to select models or tune thresholds.

## 16. Final Recommendations
- **Primary Training-Side Candidate (`Strategy_B_FullTrain`, inner-val):** **`One-Class SVM`** (mean inner-val PR-AUC `0.8556`).
- **Thresholding under domain shift:** Report **`train_p99`** (label-free OOF) alongside **`val_opt_f1`** (`Recall >= 0.90` on source inner-val); expect modest baseline-shift calibration drift on unseen fleets without local healthy-reference recalibration.
- **Algorithm trade-off:** Compare `LOF`, `One-Class SVM`, and `Isolation Forest` jointly across ranking (`PR-AUC`/`ROC-AUC`), proxy FAR, and Category A useful early warning — `Isolation Forest` typically provides tighter label-free `train_p99` calibration, while `LOF`/`OCSVM` achieve stronger ranking under `Strategy_B_FullTrain`.

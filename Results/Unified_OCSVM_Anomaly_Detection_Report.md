# NASA C-MAPSS — Unified Anomaly Detection Using One-Class SVM (`RBF, nu=0.01, gamma=0.01`) Report

- **Overall Status:** **`PASS WITH WARNING`** (`8` PASS, `1` WARNING, `0` FAIL / `9` total)
- **Algorithm:** `OneClassSVM(kernel='rbf', nu=0.01, gamma=0.01)` (`score = -decision_function(X)`, higher = more anomalous)
- **Preprocessing & Schema:** `Strategy_B_FullTrain` (`Branch B`, exact **`28`** common features matching IF & LOF)
- **Evaluated Protocols:** `Protocol_B_OOF` (`p99`/`p995`, read-only reused) & `Method_C_IndepCal` (`cal_p99`/`cal_p995`, saved under `Models/Unified_OCSVM/`)

## 1. Frozen OCSVM Bundles & Thresholds
| Dataset | Bundle Family | Bundle File | Thr Strategy | Frozen Thr | SHA-256 (prefix) |
|---|---|---|---|---:|---|
| **FD001** | `Protocol_B_OOF` | `LODO_FD001__Strategy_B_FullTrain__One-Class_SVM.joblib` | `PB_OOF_p99` | 0.66386 | `8762aa6547ec…` |
| **FD001** | `Protocol_B_OOF` | `LODO_FD001__Strategy_B_FullTrain__One-Class_SVM.joblib` | `PB_OOF_p995` | 1.71981 | `8762aa6547ec…` |
| **FD001** | `Method_C_IndepCal` | `LODO_FD001__MethodC_IndepCal__OCSVM_nu001_g001.joblib` | `MethodC_cal_p99` | 1.19096 | `441a7f551ad2…` |
| **FD001** | `Method_C_IndepCal` | `LODO_FD001__MethodC_IndepCal__OCSVM_nu001_g001.joblib` | `MethodC_cal_p995` | 2.16149 | `441a7f551ad2…` |
| **FD002** | `Protocol_B_OOF` | `LODO_FD002__Strategy_B_FullTrain__One-Class_SVM.joblib` | `PB_OOF_p99` | 0.31801 | `bed3d006ea54…` |
| **FD002** | `Protocol_B_OOF` | `LODO_FD002__Strategy_B_FullTrain__One-Class_SVM.joblib` | `PB_OOF_p995` | 1.08515 | `bed3d006ea54…` |
| **FD002** | `Method_C_IndepCal` | `LODO_FD002__MethodC_IndepCal__OCSVM_nu001_g001.joblib` | `MethodC_cal_p99` | 0.36148 | `14c93ad6679a…` |
| **FD002** | `Method_C_IndepCal` | `LODO_FD002__MethodC_IndepCal__OCSVM_nu001_g001.joblib` | `MethodC_cal_p995` | 1.36734 | `14c93ad6679a…` |
| **FD003** | `Protocol_B_OOF` | `LODO_FD003__Strategy_B_FullTrain__One-Class_SVM.joblib` | `PB_OOF_p99` | 0.88172 | `75e2546110bb…` |
| **FD003** | `Protocol_B_OOF` | `LODO_FD003__Strategy_B_FullTrain__One-Class_SVM.joblib` | `PB_OOF_p995` | 2.50131 | `75e2546110bb…` |
| **FD003** | `Method_C_IndepCal` | `LODO_FD003__MethodC_IndepCal__OCSVM_nu001_g001.joblib` | `MethodC_cal_p99` | 1.39819 | `c8a594560ad2…` |
| **FD003** | `Method_C_IndepCal` | `LODO_FD003__MethodC_IndepCal__OCSVM_nu001_g001.joblib` | `MethodC_cal_p995` | 2.46083 | `c8a594560ad2…` |
| **FD004** | `Protocol_B_OOF` | `LODO_FD004__Strategy_B_FullTrain__One-Class_SVM.joblib` | `PB_OOF_p99` | 0.67384 | `12e8563ff884…` |
| **FD004** | `Protocol_B_OOF` | `LODO_FD004__Strategy_B_FullTrain__One-Class_SVM.joblib` | `PB_OOF_p995` | 1.77460 | `12e8563ff884…` |
| **FD004** | `Method_C_IndepCal` | `LODO_FD004__MethodC_IndepCal__OCSVM_nu001_g001.joblib` | `MethodC_cal_p99` | 0.30089 | `7ed01dd28a72…` |
| **FD004** | `Method_C_IndepCal` | `LODO_FD004__MethodC_IndepCal__OCSVM_nu001_g001.joblib` | `MethodC_cal_p995` | 1.23046 | `7ed01dd28a72…` |

## 2. OCSVM Official Test Cycle-Level Metrics
| Dataset | Bundle | Thr Strategy | Thr | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | Proxy FAR (`RUL>30`) | Early-30 FAR | Fit (s) | Pred (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | Protocol_B_OOF | `PB_OOF_p99` | 0.6639 | 0.6582 | 0.9854 | 0.2258 | 0.9819 | 0.3671 | 0.9472 | 8.76% | 0.53% | reused | 0.21 |
| **FD001** | Protocol_B_OOF | `PB_OOF_p995` | 1.7198 | 0.6582 | 0.9854 | 0.2523 | 0.9729 | 0.4007 | 0.9490 | 7.50% | 0.23% | reused | 0.21 |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p99` | 1.1910 | 0.6535 | 0.9851 | 0.2447 | 0.9759 | 0.3913 | 0.9488 | 7.83% | 0.33% | 0.113 | 0.16 |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p995` | 2.1615 | 0.6535 | 0.9851 | 0.2681 | 0.9488 | 0.4180 | 0.9407 | 6.74% | 0.17% | 0.113 | 0.16 |
| **FD002** | Protocol_B_OOF | `PB_OOF_p99` | 0.3180 | 0.6226 | 0.9769 | 0.1928 | 0.9761 | 0.3220 | 0.9205 | 13.50% | 0.92% | reused | 0.81 |
| **FD002** | Protocol_B_OOF | `PB_OOF_p995` | 1.0852 | 0.6226 | 0.9769 | 0.2142 | 0.9687 | 0.3508 | 0.9256 | 11.74% | 0.61% | reused | 0.81 |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p99` | 0.3615 | 0.6100 | 0.9756 | 0.1922 | 0.9742 | 0.3211 | 0.9195 | 13.52% | 0.93% | 0.062 | 0.22 |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p995` | 1.3673 | 0.6100 | 0.9756 | 0.2297 | 0.9650 | 0.3711 | 0.9291 | 10.69% | 0.36% | 0.062 | 0.22 |
| **FD003** | Protocol_B_OOF | `PB_OOF_p99` | 0.8817 | 0.6158 | 0.9728 | 0.0890 | 0.9931 | 0.1634 | 0.9059 | 18.14% | 11.90% | reused | 2.24 |
| **FD003** | Protocol_B_OOF | `PB_OOF_p995` | 2.5013 | 0.6158 | 0.9728 | 0.1032 | 0.9794 | 0.1867 | 0.9137 | 15.19% | 10.20% | reused | 2.24 |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p99` | 1.3982 | 0.6113 | 0.9708 | 0.0932 | 0.9794 | 0.1702 | 0.9047 | 17.01% | 11.27% | 0.129 | 1.33 |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p995` | 2.4608 | 0.6113 | 0.9708 | 0.1026 | 0.9588 | 0.1854 | 0.9046 | 14.96% | 10.20% | 0.129 | 1.33 |
| **FD004** | Protocol_B_OOF | `PB_OOF_p99` | 0.6738 | 0.2317 | 0.8956 | 0.0570 | 0.9479 | 0.1075 | 0.8060 | 33.59% | 22.20% | reused | 2.26 |
| **FD004** | Protocol_B_OOF | `PB_OOF_p995` | 1.7746 | 0.2317 | 0.8956 | 0.0617 | 0.9306 | 0.1158 | 0.8138 | 30.29% | 19.91% | reused | 2.26 |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p99` | 0.3009 | 0.2329 | 0.8968 | 0.0559 | 0.9502 | 0.1056 | 0.8033 | 34.37% | 22.81% | 0.056 | 2.11 |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p995` | 1.2305 | 0.2329 | 0.8968 | 0.0609 | 0.9329 | 0.1143 | 0.8124 | 30.82% | 20.11% | 0.056 | 2.11 |

## 3. OCSVM Official Test Final-Cycle Metrics
| Dataset | Bundle | Thr Strategy | Thr | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | Proxy FAR | CM (`TN/FP/FN/TP`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **FD001** | Protocol_B_OOF | `PB_OOF_p99` | 0.6639 | 0.9402 | 0.9744 | 0.6098 | 1.0000 | 0.7576 | 0.8933 | 21.33% | `59/16/0/25` |
| **FD001** | Protocol_B_OOF | `PB_OOF_p995` | 1.7198 | 0.9402 | 0.9744 | 0.6250 | 1.0000 | 0.7692 | 0.9000 | 20.00% | `60/15/0/25` |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p99` | 1.1910 | 0.9402 | 0.9744 | 0.6250 | 1.0000 | 0.7692 | 0.9000 | 20.00% | `60/15/0/25` |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p995` | 2.1615 | 0.9402 | 0.9744 | 0.6250 | 1.0000 | 0.7692 | 0.9000 | 20.00% | `60/15/0/25` |
| **FD002** | Protocol_B_OOF | `PB_OOF_p99` | 0.3180 | 0.9143 | 0.9694 | 0.4724 | 0.9836 | 0.6383 | 0.8226 | 33.84% | `131/67/1/60` |
| **FD002** | Protocol_B_OOF | `PB_OOF_p995` | 1.0852 | 0.9143 | 0.9694 | 0.5000 | 0.9836 | 0.6630 | 0.8403 | 30.30% | `138/60/1/60` |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p99` | 0.3615 | 0.9068 | 0.9666 | 0.4724 | 0.9836 | 0.6383 | 0.8226 | 33.84% | `131/67/1/60` |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p995` | 1.3673 | 0.9068 | 0.9666 | 0.5217 | 0.9836 | 0.6818 | 0.8529 | 27.78% | `143/55/1/60` |
| **FD003** | Protocol_B_OOF | `PB_OOF_p99` | 0.8817 | 0.8972 | 0.9694 | 0.4255 | 1.0000 | 0.5970 | 0.8313 | 33.75% | `53/27/0/20` |
| **FD003** | Protocol_B_OOF | `PB_OOF_p995` | 2.5013 | 0.8972 | 0.9694 | 0.4545 | 1.0000 | 0.6250 | 0.8500 | 30.00% | `56/24/0/20` |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p99` | 1.3982 | 0.8891 | 0.9656 | 0.4444 | 1.0000 | 0.6154 | 0.8438 | 31.25% | `55/25/0/20` |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p995` | 2.4608 | 0.8891 | 0.9656 | 0.4762 | 1.0000 | 0.6452 | 0.8625 | 27.50% | `58/22/0/20` |
| **FD004** | Protocol_B_OOF | `PB_OOF_p99` | 0.6738 | 0.6141 | 0.8704 | 0.3852 | 0.9811 | 0.5532 | 0.7777 | 42.56% | `112/83/1/52` |
| **FD004** | Protocol_B_OOF | `PB_OOF_p995` | 1.7746 | 0.6141 | 0.8704 | 0.4000 | 0.9811 | 0.5683 | 0.7906 | 40.00% | `117/78/1/52` |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p99` | 0.3009 | 0.6156 | 0.8715 | 0.3796 | 0.9811 | 0.5474 | 0.7726 | 43.59% | `110/85/1/52` |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p995` | 1.2305 | 0.6156 | 0.8715 | 0.3939 | 0.9811 | 0.5622 | 0.7854 | 41.03% | `115/80/1/52` |

## 4. Complete 3-Way Official Test Comparison (`Isolation Forest` vs `LOF_k35` vs `One-Class SVM`)
### A. Mean Cycle-Level Across 4 Official Test Sets
| Bundle | Thr Strategy | Algorithm | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | Proxy FAR |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Method_C_IndepCal` | `MethodC_cal_p99` | **Isolation Forest** | 0.6097 | 0.9657 | 0.3545 | 0.7961 | 0.4318 | 0.8661 | 6.39% |
| `Method_C_IndepCal` | `MethodC_cal_p99` | **LOF (k=35)** | 0.5209 | 0.9535 | 0.1847 | 0.9133 | 0.2933 | 0.8839 | 14.55% |
| `Method_C_IndepCal` | `MethodC_cal_p99` | **One-Class SVM** | 0.5269 | 0.9571 | 0.1465 | 0.9699 | 0.2470 | 0.8941 | 18.18% |
| `Method_C_IndepCal` | `MethodC_cal_p995` | **Isolation Forest** | 0.6097 | 0.9657 | 0.4047 | 0.7323 | 0.4585 | 0.8427 | 4.70% |
| `Method_C_IndepCal` | `MethodC_cal_p995` | **LOF (k=35)** | 0.5209 | 0.9535 | 0.2087 | 0.8904 | 0.3211 | 0.8853 | 11.99% |
| `Method_C_IndepCal` | `MethodC_cal_p995` | **One-Class SVM** | 0.5269 | 0.9571 | 0.1653 | 0.9514 | 0.2722 | 0.8967 | 15.80% |
| `Protocol_B_OOF` | `PB_OOF_p99` | **Isolation Forest** | 0.5958 | 0.9642 | 0.3216 | 0.7943 | 0.4358 | 0.8707 | 5.29% |
| `Protocol_B_OOF` | `PB_OOF_p99` | **LOF (k=35)** | 0.5237 | 0.9535 | 0.1919 | 0.9127 | 0.3042 | 0.8874 | 13.79% |
| `Protocol_B_OOF` | `PB_OOF_p99` | **One-Class SVM** | 0.5321 | 0.9577 | 0.1411 | 0.9748 | 0.2400 | 0.8949 | 18.50% |
| `Protocol_B_OOF` | `PB_OOF_p995` | **Isolation Forest** | 0.5958 | 0.9642 | 0.3914 | 0.7204 | 0.4837 | 0.8433 | 3.38% |
| `Protocol_B_OOF` | `PB_OOF_p995` | **LOF (k=35)** | 0.5237 | 0.9535 | 0.2157 | 0.8850 | 0.3330 | 0.8877 | 10.96% |
| `Protocol_B_OOF` | `PB_OOF_p995` | **One-Class SVM** | 0.5321 | 0.9577 | 0.1578 | 0.9629 | 0.2635 | 0.9005 | 16.18% |

### B. Mean Final-Cycle Across 4 Official Test Sets
| Bundle | Thr Strategy | Algorithm | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | Proxy FAR |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Method_C_IndepCal` | `MethodC_cal_p99` | **Isolation Forest** | 0.8821 | 0.9643 | 0.7125 | 0.8999 | 0.7866 | 0.8930 | 11.39% |
| `Method_C_IndepCal` | `MethodC_cal_p99` | **LOF (k=35)** | 0.8332 | 0.9427 | 0.5318 | 0.9524 | 0.6743 | 0.8465 | 25.93% |
| `Method_C_IndepCal` | `MethodC_cal_p99` | **One-Class SVM** | 0.8379 | 0.9445 | 0.4804 | 0.9912 | 0.6426 | 0.8347 | 32.17% |
| `Method_C_IndepCal` | `MethodC_cal_p995` | **Isolation Forest** | 0.8821 | 0.9643 | 0.7501 | 0.8763 | 0.7984 | 0.8916 | 9.32% |
| `Method_C_IndepCal` | `MethodC_cal_p995` | **LOF (k=35)** | 0.8332 | 0.9427 | 0.5701 | 0.9524 | 0.7035 | 0.8632 | 22.59% |
| `Method_C_IndepCal` | `MethodC_cal_p995` | **One-Class SVM** | 0.8379 | 0.9445 | 0.5042 | 0.9912 | 0.6646 | 0.8502 | 29.08% |
| `Protocol_B_OOF` | `PB_OOF_p99` | **Isolation Forest** | 0.8813 | 0.9643 | 0.7205 | 0.8950 | 0.7955 | 0.8969 | 10.12% |
| `Protocol_B_OOF` | `PB_OOF_p99` | **LOF (k=35)** | 0.8323 | 0.9417 | 0.5430 | 0.9571 | 0.6846 | 0.8530 | 25.12% |
| `Protocol_B_OOF` | `PB_OOF_p99` | **One-Class SVM** | 0.8414 | 0.9459 | 0.4732 | 0.9912 | 0.6365 | 0.8312 | 32.87% |
| `Protocol_B_OOF` | `PB_OOF_p995` | **Isolation Forest** | 0.8813 | 0.9643 | 0.7557 | 0.8573 | 0.8009 | 0.8888 | 7.97% |
| `Protocol_B_OOF` | `PB_OOF_p995` | **LOF (k=35)** | 0.8323 | 0.9417 | 0.5549 | 0.9399 | 0.6912 | 0.8545 | 23.08% |
| `Protocol_B_OOF` | `PB_OOF_p995` | **One-Class SVM** | 0.8414 | 0.9459 | 0.4949 | 0.9912 | 0.6564 | 0.8452 | 30.08% |

### C. Total Useful Early-Warning Counts (`Cat A: 10–30 cycles`, across all `707` Official Test Engines)
| Bundle | Thr Strategy | Algorithm | Cat A Useful | Cat B Premature | Never Detected |
|---|---|---|---:|---:|---:|
| `Method_C_IndepCal` | `MethodC_cal_p99` | **Isolation Forest** | 51 | 209 | 447 |
| `Method_C_IndepCal` | `MethodC_cal_p99` | **LOF (k=35)** | 13 | 463 | 231 |
| `Method_C_IndepCal` | `MethodC_cal_p99` | **One-Class SVM** | 7 | 443 | 257 |
| `Method_C_IndepCal` | `MethodC_cal_p995` | **Isolation Forest** | 54 | 186 | 466 |
| `Method_C_IndepCal` | `MethodC_cal_p995` | **LOF (k=35)** | 18 | 403 | 286 |
| `Method_C_IndepCal` | `MethodC_cal_p995` | **One-Class SVM** | 13 | 402 | 292 |
| `Protocol_B_OOF` | `PB_OOF_p99` | **Isolation Forest** | 41 | 217 | 449 |
| `Protocol_B_OOF` | `PB_OOF_p99` | **LOF (k=35)** | 15 | 453 | 239 |
| `Protocol_B_OOF` | `PB_OOF_p99` | **One-Class SVM** | 7 | 445 | 255 |
| `Protocol_B_OOF` | `PB_OOF_p995` | **Isolation Forest** | 56 | 175 | 476 |
| `Protocol_B_OOF` | `PB_OOF_p995` | **LOF (k=35)** | 19 | 385 | 303 |
| `Protocol_B_OOF` | `PB_OOF_p995` | **One-Class SVM** | 11 | 405 | 291 |

### D. Computational Efficiency (`Method C` Mean per Dataset)
| Algorithm | Mean Fit Time (s) | Mean Test Inference Time (s) | Notes |
|---|---:|---:|---|
| **Isolation Forest** | 1.800 | 1.470 | From Protocol B/Audit timing logs |
| **LOF (k=35)** | 0.262 | 1.027 | Measured live in NB28 |
| **One-Class SVM** | 0.090 | 0.957 | Measured live in NB29 |

## 5. Early-Warning Details (`OCSVM`, Per Dataset)
| Dataset | Bundle | Thr Strategy | A: Useful (10–30) | B: Premature (>30) | C: Late (0–9) | D | E: Never | Cat A Mean Lead | Cat A Med Lead | Cycle Proxy FAR |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | Protocol_B_OOF | `PB_OOF_p99` | 2 (2.0%) | 43 (43.0%) | 0 | 0 | 55 (55.0%) | 27.5 | 27.5 | 8.76% |
| **FD001** | Protocol_B_OOF | `PB_OOF_p995` | 3 (3.0%) | 40 (40.0%) | 0 | 0 | 57 (57.0%) | 27.67 | 28.0 | 7.50% |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p99` | 2 (2.0%) | 42 (42.0%) | 0 | 0 | 56 (56.0%) | 27.5 | 27.5 | 7.83% |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p995` | 5 (5.0%) | 38 (38.0%) | 0 | 0 | 57 (57.0%) | 26.8 | 28.0 | 6.74% |
| **FD002** | Protocol_B_OOF | `PB_OOF_p99` | 2 (0.8%) | 158 (61.0%) | 0 | 0 | 99 (38.2%) | 23.0 | 23.0 | 13.50% |
| **FD002** | Protocol_B_OOF | `PB_OOF_p995` | 2 (0.8%) | 143 (55.2%) | 0 | 0 | 114 (44.0%) | 21.5 | 21.5 | 11.74% |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p99` | 2 (0.8%) | 158 (61.0%) | 0 | 0 | 99 (38.2%) | 23.0 | 23.0 | 13.52% |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p995` | 3 (1.2%) | 136 (52.5%) | 0 | 0 | 120 (46.3%) | 20.67 | 20.0 | 10.69% |
| **FD003** | Protocol_B_OOF | `PB_OOF_p99` | 1 (1.0%) | 62 (62.0%) | 0 | 0 | 37 (37.0%) | 29.0 | 29.0 | 18.14% |
| **FD003** | Protocol_B_OOF | `PB_OOF_p995` | 2 (2.0%) | 53 (53.0%) | 0 | 0 | 45 (45.0%) | 28.5 | 28.5 | 15.19% |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p99` | 2 (2.0%) | 59 (59.0%) | 0 | 0 | 39 (39.0%) | 28.5 | 28.5 | 17.01% |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p995` | 2 (2.0%) | 51 (51.0%) | 0 | 0 | 47 (47.0%) | 24.5 | 24.5 | 14.96% |
| **FD004** | Protocol_B_OOF | `PB_OOF_p99` | 2 (0.8%) | 182 (73.4%) | 0 | 0 | 64 (25.8%) | 23.0 | 23.0 | 33.59% |
| **FD004** | Protocol_B_OOF | `PB_OOF_p995` | 4 (1.6%) | 169 (68.2%) | 0 | 0 | 75 (30.2%) | 24.0 | 24.0 | 30.29% |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p99` | 1 (0.4%) | 184 (74.2%) | 0 | 0 | 63 (25.4%) | 23.0 | 23.0 | 34.37% |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p995` | 3 (1.2%) | 177 (71.4%) | 0 | 0 | 68 (27.4%) | 24.0 | 23.0 | 30.82% |

## 6. Verification Checklist

- **`[PASS]`** 1. Exact 28-feature schema matched Protocol A, IF & LOF — *14 common sensors + 14 causal rmean10 verified*
- **`[PASS]`** 2. Zero engine overlap across fit/cal/iva/held_out (computed) — *sum(all pairwise intersections)=0*
- **`[PASS]`** 3. No official test data entered Stage A fitting/calibration — *freeze<=eval on 4/4 LODO; Stage B AST fit_calls=0*
- **`[PASS]`** 4. No future-cycle leakage (half-life truncation) — *max causal diff=0.000e+00*
- **`[PASS]`** 5. OCSVM score direction verified (higher = more anomalous, 8/8) — *mean(RUL<=30) > mean(RUL>30) on all 8 bundle×dataset evals*
- **`[PASS]`** 6. Exact test engine ↔ official RUL alignment (707/707) — *FD001=100, FD002=259, FD003=100, FD004=248 aligned*
- **`[PASS]`** 7. Finite features/scores & deterministic predictions — *max repeat diff=0.000e+00*
- **`[PASS]`** 8. All 32 guarded raw NASA & IF/LOF/PB bundles unchanged (SHA-256) — *32/32 SHA-256 bit-identical*
- **`[WARNING]`** 9. Methodological caveats: proxy labels, right-censoring & OCSVM IDs — *RUL<=30 is proxy (not certified anomaly truth); cycles 1..30 is experimental healthy-ref assumption; p99/p995 are empirical (not guaranteed FARs); official test engines are right-censored*

## 7. Scientific Limitations
- `RUL <= 30` is a proxy evaluation label, not certified anomaly ground truth.
- The first `30` cycles per training engine are an experimental healthy-reference assumption, not NASA-certified healthy truth.
- `p99` and `p995` are empirical thresholds, not guaranteed `1%` / `0.5%` false-alarm rates.
- Official NASA test engines are right-censored; high `Never` counts reflect engines stopping before entering the final 30-cycle window.

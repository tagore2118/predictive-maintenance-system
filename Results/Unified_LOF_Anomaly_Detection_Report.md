# NASA C-MAPSS — Unified Anomaly Detection Using Local Outlier Factor (`LOF_k35`) Report

- **Overall Status:** **`PASS WITH WARNING`** (`8` PASS, `1` WARNING, `0` FAIL / `9` total)
- **Algorithm:** `LocalOutlierFactor(n_neighbors=35, novelty=True, contamination='auto', metric='minkowski', p=2)` (`score = -score_samples(X)`, higher = more anomalous)
- **Preprocessing & Schema:** `Strategy_B_FullTrain` (`Branch B`, exact **`28`** common features matching Protocol A & Isolation Forest baseline)
- **Evaluated Protocols (Apples-to-Apples vs Isolation Forest):** `Protocol_B_OOF` (`p99`/`p995`) & `Method_C_IndepCal` (`cal_p99`/`cal_p995`)

## 1. Frozen LOF Bundles & Thresholds (`Models/Unified_LOF/` & Existing `Protocol_B/`)
| Dataset | Bundle Family | Bundle File | Thr Strategy | Frozen Thr | SHA-256 (prefix) |
|---|---|---|---|---:|---|
| **FD001** | `Protocol_B_OOF` | `LODO_FD001__Strategy_B_FullTrain__LOF_noveltyTrue.joblib` | `PB_OOF_p99` | 1.51030 | `94d2c93cf1f4…` |
| **FD001** | `Protocol_B_OOF` | `LODO_FD001__Strategy_B_FullTrain__LOF_noveltyTrue.joblib` | `PB_OOF_p995` | 1.60751 | `94d2c93cf1f4…` |
| **FD001** | `Method_C_IndepCal` | `LODO_FD001__MethodC_IndepCal__LOF_k35.joblib` | `MethodC_cal_p99` | 1.51619 | `ab3069eebd35…` |
| **FD001** | `Method_C_IndepCal` | `LODO_FD001__MethodC_IndepCal__LOF_k35.joblib` | `MethodC_cal_p995` | 1.63947 | `ab3069eebd35…` |
| **FD002** | `Protocol_B_OOF` | `LODO_FD002__Strategy_B_FullTrain__LOF_noveltyTrue.joblib` | `PB_OOF_p99` | 1.46821 | `7c2c1ca51d80…` |
| **FD002** | `Protocol_B_OOF` | `LODO_FD002__Strategy_B_FullTrain__LOF_noveltyTrue.joblib` | `PB_OOF_p995` | 1.56497 | `7c2c1ca51d80…` |
| **FD002** | `Method_C_IndepCal` | `LODO_FD002__MethodC_IndepCal__LOF_k35.joblib` | `MethodC_cal_p99` | 1.43763 | `a721d4a265c1…` |
| **FD002** | `Method_C_IndepCal` | `LODO_FD002__MethodC_IndepCal__LOF_k35.joblib` | `MethodC_cal_p995` | 1.52836 | `a721d4a265c1…` |
| **FD003** | `Protocol_B_OOF` | `LODO_FD003__Strategy_B_FullTrain__LOF_noveltyTrue.joblib` | `PB_OOF_p99` | 1.50670 | `2c6924fa4377…` |
| **FD003** | `Protocol_B_OOF` | `LODO_FD003__Strategy_B_FullTrain__LOF_noveltyTrue.joblib` | `PB_OOF_p995` | 1.62087 | `2c6924fa4377…` |
| **FD003** | `Method_C_IndepCal` | `LODO_FD003__MethodC_IndepCal__LOF_k35.joblib` | `MethodC_cal_p99` | 1.44938 | `a896fec1d718…` |
| **FD003** | `Method_C_IndepCal` | `LODO_FD003__MethodC_IndepCal__LOF_k35.joblib` | `MethodC_cal_p995` | 1.51231 | `a896fec1d718…` |
| **FD004** | `Protocol_B_OOF` | `LODO_FD004__Strategy_B_FullTrain__LOF_noveltyTrue.joblib` | `PB_OOF_p99` | 1.62680 | `fa595987b9d7…` |
| **FD004** | `Protocol_B_OOF` | `LODO_FD004__Strategy_B_FullTrain__LOF_noveltyTrue.joblib` | `PB_OOF_p995` | 1.75845 | `fa595987b9d7…` |
| **FD004** | `Method_C_IndepCal` | `LODO_FD004__MethodC_IndepCal__LOF_k35.joblib` | `MethodC_cal_p99` | 1.62333 | `4f86cca61ccb…` |
| **FD004** | `Method_C_IndepCal` | `LODO_FD004__MethodC_IndepCal__LOF_k35.joblib` | `MethodC_cal_p995` | 1.73232 | `4f86cca61ccb…` |

## 2. Official Test Cycle-Level Metrics (`LOF_k35`)
| Dataset | Bundle | Thr Strategy | Thr | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | Proxy FAR (`RUL>30`) | Early-30 FAR | Fit (s) | Pred (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | Protocol_B_OOF | `PB_OOF_p99` | 1.5103 | 0.5634 | 0.9720 | 0.3069 | 0.8524 | 0.4514 | 0.9012 | 5.01% | 0.13% | reused | 0.31 |
| **FD001** | Protocol_B_OOF | `PB_OOF_p995` | 1.6075 | 0.5634 | 0.9720 | 0.3366 | 0.8373 | 0.4801 | 0.8972 | 4.29% | 0.00% | reused | 0.31 |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p99` | 1.5162 | 0.5490 | 0.9714 | 0.3122 | 0.8434 | 0.4557 | 0.8975 | 4.83% | 0.13% | 0.26 | 0.24 |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p995` | 1.6395 | 0.5490 | 0.9714 | 0.3536 | 0.8223 | 0.4946 | 0.8916 | 3.91% | 0.03% | 0.26 | 0.24 |
| **FD002** | Protocol_B_OOF | `PB_OOF_p99` | 1.4682 | 0.5980 | 0.9630 | 0.2550 | 0.9356 | 0.4007 | 0.9226 | 9.03% | 1.76% | reused | 0.60 |
| **FD002** | Protocol_B_OOF | `PB_OOF_p995` | 1.5650 | 0.5980 | 0.9630 | 0.2901 | 0.9089 | 0.4398 | 0.9177 | 7.35% | 0.87% | reused | 0.60 |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p99` | 1.4376 | 0.5992 | 0.9635 | 0.2438 | 0.9411 | 0.3873 | 0.9223 | 9.64% | 2.02% | 0.28 | 1.48 |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p995` | 1.5284 | 0.5992 | 0.9635 | 0.2784 | 0.9172 | 0.4272 | 0.9193 | 7.85% | 1.07% | 0.28 | 1.48 |
| **FD003** | Protocol_B_OOF | `PB_OOF_p99` | 1.5067 | 0.6761 | 0.9765 | 0.1467 | 0.9485 | 0.2541 | 0.9250 | 9.84% | 7.87% | reused | 1.53 |
| **FD003** | Protocol_B_OOF | `PB_OOF_p995` | 1.6209 | 0.6761 | 0.9765 | 0.1639 | 0.9278 | 0.2786 | 0.9217 | 8.45% | 6.57% | reused | 1.53 |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p99` | 1.4494 | 0.6704 | 0.9754 | 0.1251 | 0.9553 | 0.2212 | 0.9180 | 11.93% | 9.83% | 0.23 | 1.01 |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p995` | 1.5123 | 0.6704 | 0.9754 | 0.1340 | 0.9485 | 0.2348 | 0.9195 | 10.94% | 9.00% | 0.23 | 1.01 |
| **FD004** | Protocol_B_OOF | `PB_OOF_p99` | 1.6268 | 0.2574 | 0.9025 | 0.0589 | 0.9144 | 0.1107 | 0.8008 | 31.28% | 18.44% | reused | 2.76 |
| **FD004** | Protocol_B_OOF | `PB_OOF_p995` | 1.7585 | 0.2574 | 0.9025 | 0.0724 | 0.8657 | 0.1336 | 0.8140 | 23.76% | 12.29% | reused | 2.76 |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p99` | 1.6233 | 0.2649 | 0.9037 | 0.0579 | 0.9132 | 0.1090 | 0.7977 | 31.79% | 18.91% | 0.27 | 1.38 |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p995` | 1.7323 | 0.2649 | 0.9037 | 0.0689 | 0.8738 | 0.1278 | 0.8106 | 25.27% | 13.58% | 0.27 | 1.38 |

## 3. Official Test Final-Cycle-Per-Engine Metrics (`LOF_k35`)
| Dataset | Bundle | Thr Strategy | Thr | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | Proxy FAR | CM (`TN/FP/FN/TP`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **FD001** | Protocol_B_OOF | `PB_OOF_p99` | 1.5103 | 0.9011 | 0.9605 | 0.6667 | 0.8800 | 0.7586 | 0.8667 | 14.67% | `64/11/3/22` |
| **FD001** | Protocol_B_OOF | `PB_OOF_p995` | 1.6075 | 0.9011 | 0.9605 | 0.6667 | 0.8800 | 0.7586 | 0.8667 | 14.67% | `64/11/3/22` |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p99` | 1.5162 | 0.8935 | 0.9589 | 0.6667 | 0.8800 | 0.7586 | 0.8667 | 14.67% | `64/11/3/22` |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p995` | 1.6395 | 0.8935 | 0.9589 | 0.7333 | 0.8800 | 0.8000 | 0.8867 | 10.67% | `67/8/3/22` |
| **FD002** | Protocol_B_OOF | `PB_OOF_p99` | 1.4682 | 0.8901 | 0.9560 | 0.5673 | 0.9672 | 0.7152 | 0.8700 | 22.73% | `153/45/2/59` |
| **FD002** | Protocol_B_OOF | `PB_OOF_p995` | 1.5650 | 0.8901 | 0.9560 | 0.6020 | 0.9672 | 0.7421 | 0.8851 | 19.70% | `159/39/2/59` |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p99` | 1.4376 | 0.8922 | 0.9576 | 0.5673 | 0.9672 | 0.7152 | 0.8700 | 22.73% | `153/45/2/59` |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p995` | 1.5284 | 0.8922 | 0.9576 | 0.5900 | 0.9672 | 0.7329 | 0.8801 | 20.71% | `157/41/2/59` |
| **FD003** | Protocol_B_OOF | `PB_OOF_p99` | 1.5067 | 0.9055 | 0.9719 | 0.5556 | 1.0000 | 0.7143 | 0.9000 | 20.00% | `64/16/0/20` |
| **FD003** | Protocol_B_OOF | `PB_OOF_p995` | 1.6209 | 0.9055 | 0.9719 | 0.5429 | 0.9500 | 0.6909 | 0.8750 | 20.00% | `64/16/1/19` |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p99` | 1.4494 | 0.9019 | 0.9700 | 0.5128 | 1.0000 | 0.6780 | 0.8812 | 23.75% | `61/19/0/20` |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p995` | 1.5123 | 0.9019 | 0.9700 | 0.5556 | 1.0000 | 0.7143 | 0.9000 | 20.00% | `64/16/0/20` |
| **FD004** | Protocol_B_OOF | `PB_OOF_p99` | 1.6268 | 0.6327 | 0.8784 | 0.3824 | 0.9811 | 0.5503 | 0.7752 | 43.08% | `111/84/1/52` |
| **FD004** | Protocol_B_OOF | `PB_OOF_p995` | 1.7585 | 0.6327 | 0.8784 | 0.4080 | 0.9623 | 0.5730 | 0.7914 | 37.95% | `121/74/2/51` |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p99` | 1.6233 | 0.6454 | 0.8842 | 0.3806 | 0.9623 | 0.5455 | 0.7683 | 42.56% | `112/83/2/51` |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p995` | 1.7323 | 0.6454 | 0.8842 | 0.4016 | 0.9623 | 0.5667 | 0.7863 | 38.97% | `119/76/2/51` |

## 4. Apples-to-Apples Mean Comparison: `LOF_k35` vs `Isolation Forest` Across 4 Official Test Sets
### A. Cycle-Level Mean
| Bundle Family | Thr Strategy | IF PR-AUC | LOF PR-AUC | Δ (`LOF-IF`) | IF F1 | LOF F1 | Δ F1 | IF FAR | LOF FAR |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Method_C_IndepCal` | `MethodC_cal_p99` | 0.6097 | 0.5209 | -0.0888 | 0.4318 | 0.2933 | -0.1386 | 6.39% | 14.55% |
| `Method_C_IndepCal` | `MethodC_cal_p995` | 0.6097 | 0.5209 | -0.0888 | 0.4585 | 0.3211 | -0.1375 | 4.70% | 11.99% |
| `Protocol_B_OOF` | `PB_OOF_p99` | 0.5958 | 0.5237 | -0.0721 | 0.4358 | 0.3042 | -0.1316 | 5.29% | 13.79% |
| `Protocol_B_OOF` | `PB_OOF_p995` | 0.5958 | 0.5237 | -0.0721 | 0.4837 | 0.3330 | -0.1507 | 3.38% | 10.96% |

### B. Final-Cycle Mean
| Bundle Family | Thr Strategy | IF PR-AUC | LOF PR-AUC | Δ (`LOF-IF`) | IF F1 | LOF F1 | Δ F1 | IF FAR | LOF FAR |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Method_C_IndepCal` | `MethodC_cal_p99` | 0.8821 | 0.8332 | -0.0488 | 0.7866 | 0.6743 | -0.1123 | 11.39% | 25.93% |
| `Method_C_IndepCal` | `MethodC_cal_p995` | 0.8821 | 0.8332 | -0.0488 | 0.7984 | 0.7035 | -0.0949 | 9.32% | 22.59% |
| `Protocol_B_OOF` | `PB_OOF_p99` | 0.8813 | 0.8323 | -0.0490 | 0.7955 | 0.6846 | -0.1109 | 10.12% | 25.12% |
| `Protocol_B_OOF` | `PB_OOF_p995` | 0.8813 | 0.8323 | -0.0490 | 0.8009 | 0.6912 | -0.1097 | 7.97% | 23.08% |

## 5. Early-Warning Analysis (`LOF_k35`, Official Test Right-Censored Engines)
> Category B (`>30` cycles) is **NOT** counted as a useful early warning.

| Dataset | Bundle | Thr Strategy | A: Useful (10–30) | B: Premature (>30) | C: Late (0–9) | D | E: Never | Cat A Mean Lead | Cat A Med Lead | Cycle Proxy FAR |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | Protocol_B_OOF | `PB_OOF_p99` | 5 (5.0%) | 31 (31.0%) | 0 | 0 | 64 (64.0%) | 23.8 | 23.0 | 5.01% |
| **FD001** | Protocol_B_OOF | `PB_OOF_p995` | 4 (4.0%) | 29 (29.0%) | 0 | 0 | 67 (67.0%) | 23.5 | 23.5 | 4.29% |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p99` | 4 (4.0%) | 31 (31.0%) | 0 | 0 | 65 (65.0%) | 23.75 | 23.5 | 4.83% |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p995` | 4 (4.0%) | 27 (27.0%) | 0 | 0 | 69 (69.0%) | 23.25 | 23.0 | 3.91% |
| **FD002** | Protocol_B_OOF | `PB_OOF_p99` | 6 (2.3%) | 174 (67.2%) | 0 | 0 | 79 (30.5%) | 22.33 | 22.0 | 9.03% |
| **FD002** | Protocol_B_OOF | `PB_OOF_p995` | 9 (3.5%) | 136 (52.5%) | 0 | 0 | 114 (44.0%) | 23.0 | 23.0 | 7.35% |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p99` | 6 (2.3%) | 183 (70.7%) | 0 | 0 | 70 (27.0%) | 23.83 | 25.5 | 9.64% |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p995` | 8 (3.1%) | 149 (57.5%) | 0 | 0 | 102 (39.4%) | 23.0 | 23.0 | 7.85% |
| **FD003** | Protocol_B_OOF | `PB_OOF_p99` | 2 (2.0%) | 54 (54.0%) | 0 | 0 | 44 (44.0%) | 23.0 | 23.0 | 9.84% |
| **FD003** | Protocol_B_OOF | `PB_OOF_p995` | 1 (1.0%) | 48 (48.0%) | 0 | 0 | 51 (51.0%) | 19.0 | 19.0 | 8.45% |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p99` | 2 (2.0%) | 55 (55.0%) | 0 | 0 | 43 (43.0%) | 23.5 | 23.5 | 11.93% |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p995` | 2 (2.0%) | 52 (52.0%) | 0 | 0 | 46 (46.0%) | 23.0 | 23.0 | 10.94% |
| **FD004** | Protocol_B_OOF | `PB_OOF_p99` | 2 (0.8%) | 194 (78.2%) | 0 | 0 | 52 (21.0%) | 24.0 | 24.0 | 31.28% |
| **FD004** | Protocol_B_OOF | `PB_OOF_p995` | 5 (2.0%) | 172 (69.3%) | 0 | 0 | 71 (28.6%) | 22.4 | 27.0 | 23.76% |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p99` | 1 (0.4%) | 194 (78.2%) | 0 | 0 | 53 (21.4%) | 20.0 | 20.0 | 31.79% |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p995` | 4 (1.6%) | 175 (70.6%) | 0 | 0 | 69 (27.8%) | 25.25 | 28.0 | 25.27% |

## 6. Verification Checklist

- **`[PASS]`** 1. Zero engine overlap across fit / cal / inner_va / held_out (computed) — *sum(all pairwise intersections)=0*
- **`[PASS]`** 2. No official test data entered Stage A fitting or calibration — *freeze<=eval on 4/4 LODO; Stage B AST fit_calls=0*
- **`[PASS]`** 3. Exact 28-feature schema matched Protocol A & IF baseline — *14 common sensors + 14 causal rmean10 verified*
- **`[PASS]`** 4. No future-cycle leakage (half-life truncation on test unit 1) — *max causal diff=0.000e+00*
- **`[PASS]`** 5. LOF score direction verified (higher = more anomalous, 8/8) — *mean(RUL<=30) > mean(RUL>30) on all 8 bundle×dataset evals*
- **`[PASS]`** 6. Exact test engine ↔ official RUL alignment (707/707 engines) — *FD001=100, FD002=259, FD003=100, FD004=248 aligned*
- **`[PASS]`** 7. Zero NaN/Inf in transformed features & deterministic scores — *max repeat diff=0.000e+00*
- **`[PASS]`** 8. All 24 guarded raw NASA & IF/PB bundles unchanged (SHA-256) — *24/24 SHA-256 bit-identical*
- **`[WARNING]`** 9. Methodological caveats: proxy labels, right-censoring & LOF estimator IDs — *RUL<=30 is proxy (not certified anomaly ground truth); cycles 1..30 is experimental healthy-ref assumption; p99/p995 are empirical (not formal 1%/0.5% FAR guarantees); sklearn LOF does not store row IDs inside estimator*

## 7. Methodological Limitations
- `cycles 1..30` per training engine is an experimental healthy-reference assumption, not NASA-certified healthy ground truth.
- `RUL <= 30` is a proxy evaluation label, not certified anomaly ground truth; flagged cycles at `RUL > 30` may indicate early degradation rather than false alarms.
- Official test engines are right-censored; high `Never` counts reflect engines stopping well before entering the final 30-cycle window.
- `p99` and `p995` are empirical thresholds, not formal `1%` or `0.5%` false-alarm guarantees.

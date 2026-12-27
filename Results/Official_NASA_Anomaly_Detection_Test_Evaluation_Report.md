# NASA C-MAPSS — Final Official Test Evaluation Report (Unified Anomaly Detection)

- **Overall Status:** **`PASS WITH WARNING`** (`9` PASS, `1` WARNING, `0` FAIL / `10` total)
- **Evaluation Timestamp (UTC):** `2026-12-26T09:53:04.380900+00:00`
- **Mode:** **Strict Evaluation-Only (Zero-Shot LODO → Official NASA Test Sets)** — zero retraining, zero refitting, zero threshold tuning!
- **Algorithm & Schema:** Frozen `Isolation Forest (n_estimators=200, contamination='auto', random_state=42)` | `Strategy_B_FullTrain` | Exact **`28` common anomaly features**

> **Important Scientific Distinctions:**
> - `RUL <= 30` is an **RUL-derived proxy label**, not certified real-world anomaly ground truth.
> - Official NASA test engines are **right-censored** (`estimated_failure_cycle = last_observed_cycle + official_RUL`); official RUL values are used strictly for evaluation and failure-cycle estimation, **never** as model inputs.
> - `p99` and `p995` are **empirical** thresholds from the experimental `cycles 1..30` healthy-reference assumption, not formal `1%` or `0.5%` false-alarm guarantees.

---

## 1. Exact Frozen Bundles & Thresholds Used (Verified SHA-256)
| Dataset | Bundle Family | Bundle File | Threshold Strategy | Frozen Thr | SHA-256 (prefix) |
|---|---|---|---|---:|---|
| **FD001** | `Protocol_B_OOF` | `LODO_FD001__Strategy_B_FullTrain__Isolation_Forest.joblib` | `PB_OOF_p99` | 0.60013 | `1abaccd98a63…` |
| **FD001** | `Protocol_B_OOF` | `LODO_FD001__Strategy_B_FullTrain__Isolation_Forest.joblib` | `PB_OOF_p995` | 0.61271 | `1abaccd98a63…` |
| **FD001** | `Method_C_IndepCal` | `LODO_FD001__MethodC_IndepCal__Isolation_Forest.joblib` | `MethodC_cal_p99` | 0.59045 | `d004b9038113…` |
| **FD001** | `Method_C_IndepCal` | `LODO_FD001__MethodC_IndepCal__Isolation_Forest.joblib` | `MethodC_cal_p995` | 0.60810 | `d004b9038113…` |
| **FD002** | `Protocol_B_OOF` | `LODO_FD002__Strategy_B_FullTrain__Isolation_Forest.joblib` | `PB_OOF_p99` | 0.59066 | `f8c2ad443ebd…` |
| **FD002** | `Protocol_B_OOF` | `LODO_FD002__Strategy_B_FullTrain__Isolation_Forest.joblib` | `PB_OOF_p995` | 0.60713 | `f8c2ad443ebd…` |
| **FD002** | `Method_C_IndepCal` | `LODO_FD002__MethodC_IndepCal__Isolation_Forest.joblib` | `MethodC_cal_p99` | 0.61372 | `32640fd09b2b…` |
| **FD002** | `Method_C_IndepCal` | `LODO_FD002__MethodC_IndepCal__Isolation_Forest.joblib` | `MethodC_cal_p995` | 0.62076 | `32640fd09b2b…` |
| **FD003** | `Protocol_B_OOF` | `LODO_FD003__Strategy_B_FullTrain__Isolation_Forest.joblib` | `PB_OOF_p99` | 0.60376 | `55fb2bb111f6…` |
| **FD003** | `Protocol_B_OOF` | `LODO_FD003__Strategy_B_FullTrain__Isolation_Forest.joblib` | `PB_OOF_p995` | 0.62335 | `55fb2bb111f6…` |
| **FD003** | `Method_C_IndepCal` | `LODO_FD003__MethodC_IndepCal__Isolation_Forest.joblib` | `MethodC_cal_p99` | 0.60904 | `9054bac2f55a…` |
| **FD003** | `Method_C_IndepCal` | `LODO_FD003__MethodC_IndepCal__Isolation_Forest.joblib` | `MethodC_cal_p995` | 0.61909 | `9054bac2f55a…` |
| **FD004** | `Protocol_B_OOF` | `LODO_FD004__Strategy_B_FullTrain__Isolation_Forest.joblib` | `PB_OOF_p99` | 0.61360 | `0b6b1b970380…` |
| **FD004** | `Protocol_B_OOF` | `LODO_FD004__Strategy_B_FullTrain__Isolation_Forest.joblib` | `PB_OOF_p995` | 0.62927 | `0b6b1b970380…` |
| **FD004** | `Method_C_IndepCal` | `LODO_FD004__MethodC_IndepCal__Isolation_Forest.joblib` | `MethodC_cal_p99` | 0.58884 | `679136612257…` |
| **FD004** | `Method_C_IndepCal` | `LODO_FD004__MethodC_IndepCal__Isolation_Forest.joblib` | `MethodC_cal_p995` | 0.60517 | `679136612257…` |

---

## 2. Cycle-Level Official Test Metrics (`RUL <= 30` Proxy)
| Dataset | Bundle Family | Thr Strategy | Thr | N (`pos`) | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | Proxy FAR (`RUL>30`) | CM (`TN/FP/FN/TP`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **FD001** | Protocol_B_OOF | `PB_OOF_p99` | 0.60013 | 13,096 (332) | 0.7633 | 0.9888 | 0.4944 | 0.8042 | 0.6124 | 0.8914 | 2.14% | `12491/273/65/267` |
| **FD001** | Protocol_B_OOF | `PB_OOF_p995` | 0.61271 | 13,096 (332) | 0.7633 | 0.9888 | 0.5708 | 0.7410 | 0.6448 | 0.8632 | 1.45% | `12579/185/86/246` |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p99` | 0.59045 | 13,096 (332) | 0.7636 | 0.9889 | 0.4603 | 0.8554 | 0.5985 | 0.9147 | 2.61% | `12431/333/48/284` |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p995` | 0.60810 | 13,096 (332) | 0.7636 | 0.9889 | 0.5590 | 0.7711 | 0.6481 | 0.8776 | 1.58% | `12562/202/76/256` |
| **FD002** | Protocol_B_OOF | `PB_OOF_p99` | 0.59066 | 33,991 (1,087) | 0.6992 | 0.9817 | 0.4751 | 0.8602 | 0.6121 | 0.9144 | 3.14% | `31871/1033/152/935` |
| **FD002** | Protocol_B_OOF | `PB_OOF_p995` | 0.60713 | 33,991 (1,087) | 0.6992 | 0.9817 | 0.5743 | 0.7755 | 0.6599 | 0.8783 | 1.90% | `32279/625/244/843` |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p99` | 0.61372 | 33,991 (1,087) | 0.7407 | 0.9830 | 0.6890 | 0.6440 | 0.6657 | 0.8172 | 0.96% | `32588/316/387/700` |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p995` | 0.62076 | 33,991 (1,087) | 0.7407 | 0.9830 | 0.7422 | 0.5906 | 0.6578 | 0.7919 | 0.68% | `32681/223/445/642` |
| **FD003** | Protocol_B_OOF | `PB_OOF_p99` | 0.60376 | 16,596 (291) | 0.6312 | 0.9683 | 0.1426 | 0.8763 | 0.2453 | 0.8911 | 9.40% | `14772/1533/36/255` |
| **FD003** | Protocol_B_OOF | `PB_OOF_p995` | 0.62335 | 16,596 (291) | 0.6312 | 0.9683 | 0.1876 | 0.8351 | 0.3064 | 0.8853 | 6.45% | `15253/1052/48/243` |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p99` | 0.60904 | 16,596 (291) | 0.6472 | 0.9731 | 0.1568 | 0.8969 | 0.2669 | 0.9054 | 8.61% | `14901/1404/30/261` |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p995` | 0.61909 | 16,596 (291) | 0.6472 | 0.9731 | 0.1809 | 0.8522 | 0.2984 | 0.8917 | 6.89% | `15182/1123/43/248` |
| **FD004** | Protocol_B_OOF | `PB_OOF_p99` | 0.61360 | 41,214 (864) | 0.2894 | 0.9181 | 0.1741 | 0.6366 | 0.2734 | 0.7860 | 6.47% | `37741/2609/314/550` |
| **FD004** | Protocol_B_OOF | `PB_OOF_p995` | 0.62927 | 41,214 (864) | 0.2894 | 0.9181 | 0.2330 | 0.5301 | 0.3237 | 0.7464 | 3.74% | `38842/1508/406/458` |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p99` | 0.58884 | 41,214 (864) | 0.2874 | 0.9179 | 0.1120 | 0.7882 | 0.1962 | 0.8272 | 13.38% | `34953/5397/183/681` |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p995` | 0.60517 | 41,214 (864) | 0.2874 | 0.9179 | 0.1369 | 0.7153 | 0.2299 | 0.8094 | 9.65% | `36455/3895/246/618` |

---

## 3. Final-Cycle-Per-Engine Official Test Metrics (`100 / 259 / 100 / 248` Engines)
| Dataset | Bundle Family | Thr Strategy | Thr | N (`pos`) | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | Proxy FAR | CM (`TN/FP/FN/TP`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **FD001** | Protocol_B_OOF | `PB_OOF_p99` | 0.60013 | 100 (25) | 0.9437 | 0.9813 | 0.8462 | 0.8800 | 0.8627 | 0.9133 | 5.33% | `71/4/3/22` |
| **FD001** | Protocol_B_OOF | `PB_OOF_p995` | 0.61271 | 100 (25) | 0.9437 | 0.9813 | 0.8400 | 0.8400 | 0.8400 | 0.8933 | 5.33% | `71/4/4/21` |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p99` | 0.59045 | 100 (25) | 0.9449 | 0.9808 | 0.7931 | 0.9200 | 0.8519 | 0.9200 | 8.00% | `69/6/2/23` |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p995` | 0.60810 | 100 (25) | 0.9449 | 0.9808 | 0.8462 | 0.8800 | 0.8627 | 0.9133 | 5.33% | `71/4/3/22` |
| **FD002** | Protocol_B_OOF | `PB_OOF_p99` | 0.59066 | 259 (61) | 0.9499 | 0.9796 | 0.7532 | 0.9508 | 0.8406 | 0.9274 | 9.60% | `179/19/3/58` |
| **FD002** | Protocol_B_OOF | `PB_OOF_p995` | 0.60713 | 259 (61) | 0.9499 | 0.9796 | 0.8143 | 0.9344 | 0.8702 | 0.9344 | 6.57% | `185/13/4/57` |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p99` | 0.61372 | 259 (61) | 0.9556 | 0.9813 | 0.8644 | 0.8361 | 0.8500 | 0.8978 | 4.04% | `190/8/10/51` |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p995` | 0.62076 | 259 (61) | 0.9556 | 0.9813 | 0.9259 | 0.8197 | 0.8696 | 0.8997 | 2.02% | `194/4/11/50` |
| **FD003** | Protocol_B_OOF | `PB_OOF_p99` | 0.60376 | 100 (20) | 0.8732 | 0.9612 | 0.6207 | 0.9000 | 0.7347 | 0.8813 | 13.75% | `69/11/2/18` |
| **FD003** | Protocol_B_OOF | `PB_OOF_p995` | 0.62335 | 100 (20) | 0.8732 | 0.9612 | 0.6667 | 0.9000 | 0.7660 | 0.8938 | 11.25% | `71/9/2/18` |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p99` | 0.60904 | 100 (20) | 0.9001 | 0.9694 | 0.6429 | 0.9000 | 0.7500 | 0.8875 | 12.50% | `70/10/2/18` |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p995` | 0.61909 | 100 (20) | 0.9001 | 0.9694 | 0.6429 | 0.9000 | 0.7500 | 0.8875 | 12.50% | `70/10/2/18` |
| **FD004** | Protocol_B_OOF | `PB_OOF_p99` | 0.61360 | 248 (53) | 0.7584 | 0.9352 | 0.6618 | 0.8491 | 0.7438 | 0.8656 | 11.79% | `172/23/8/45` |
| **FD004** | Protocol_B_OOF | `PB_OOF_p995` | 0.62927 | 248 (53) | 0.7584 | 0.9352 | 0.7018 | 0.7547 | 0.7273 | 0.8338 | 8.72% | `178/17/13/40` |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p99` | 0.58884 | 248 (53) | 0.7278 | 0.9257 | 0.5495 | 0.9434 | 0.6944 | 0.8666 | 21.03% | `154/41/3/50` |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p995` | 0.60517 | 248 (53) | 0.7278 | 0.9257 | 0.5854 | 0.9057 | 0.7111 | 0.8657 | 17.44% | `161/34/5/48` |

---

## 4. Early-Warning Analysis (First Alert Relative to `estimated_failure_cycle`)
> Category B (`>30` cycles) is **NOT** counted as a useful early warning.

| Dataset | Bundle Family | Thr Strategy | A: Useful (10–30) | B: Premature (>30) | C: Late (0–9) | D | E: Never | Cat A Mean Lead | Cat A Med Lead | Cycle Proxy FAR |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | Protocol_B_OOF | `PB_OOF_p99` | 7 (7.0%) | 19 (19.0%) | 0 | 0 | 74 (74.0%) | 24.0 | 24.0 | 2.14% |
| **FD001** | Protocol_B_OOF | `PB_OOF_p995` | 8 (8.0%) | 17 (17.0%) | 0 | 0 | 75 (75.0%) | 23.12 | 23.5 | 1.45% |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p99` | 8 (8.0%) | 21 (21.0%) | 0 | 0 | 71 (71.0%) | 25.12 | 25.5 | 2.61% |
| **FD001** | Method_C_IndepCal | `MethodC_cal_p995` | 8 (8.0%) | 18 (18.0%) | 0 | 0 | 74 (74.0%) | 24.38 | 24.0 | 1.58% |
| **FD002** | Protocol_B_OOF | `PB_OOF_p99` | 14 (5.4%) | 75 (29.0%) | 0 | 0 | 170 (65.6%) | 23.79 | 24.5 | 3.14% |
| **FD002** | Protocol_B_OOF | `PB_OOF_p995` | 23 (8.9%) | 56 (21.6%) | 0 | 0 | 180 (69.5%) | 23.96 | 26.0 | 1.90% |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p99` | 25 (9.7%) | 40 (15.4%) | 0 | 0 | 194 (74.9%) | 21.44 | 22.0 | 0.96% |
| **FD002** | Method_C_IndepCal | `MethodC_cal_p995` | 27 (10.4%) | 34 (13.1%) | 1 | 0 | 197 (76.1%) | 21.7 | 22.0 | 0.68% |
| **FD003** | Protocol_B_OOF | `PB_OOF_p99` | 2 (2.0%) | 35 (35.0%) | 0 | 0 | 63 (63.0%) | 24.5 | 24.5 | 9.40% |
| **FD003** | Protocol_B_OOF | `PB_OOF_p995` | 3 (3.0%) | 33 (33.0%) | 0 | 0 | 64 (64.0%) | 19.33 | 20.0 | 6.45% |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p99` | 1 (1.0%) | 37 (37.0%) | 0 | 0 | 62 (62.0%) | 22.0 | 22.0 | 8.61% |
| **FD003** | Method_C_IndepCal | `MethodC_cal_p995` | 2 (2.0%) | 34 (34.0%) | 0 | 0 | 64 (64.0%) | 20.0 | 20.0 | 6.89% |
| **FD004** | Protocol_B_OOF | `PB_OOF_p99` | 18 (7.3%) | 88 (35.5%) | 0 | 0 | 142 (57.3%) | 19.94 | 19.0 | 6.47% |
| **FD004** | Protocol_B_OOF | `PB_OOF_p995` | 22 (8.9%) | 69 (27.8%) | 0 | 0 | 157 (63.3%) | 20.5 | 19.0 | 3.74% |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p99` | 17 (6.8%) | 111 (44.8%) | 0 | 0 | 120 (48.4%) | 23.35 | 24.0 | 13.38% |
| **FD004** | Method_C_IndepCal | `MethodC_cal_p995` | 17 (6.8%) | 100 (40.3%) | 0 | 0 | 131 (52.8%) | 20.88 | 21.0 | 9.65% |

---

## 5. Verification Checklist

- **`[PASS]`** 1. All 8 frozen model bundle SHA-256 hashes unchanged (pre & post) — *4 Protocol B + 4 Method C bundles bit-identical*
- **`[PASS]`** 2. All 16 frozen thresholds identical before & after evaluation — *Zero threshold recalibration or mixing across bundles*
- **`[PASS]`** 3. All 12 raw NASA dataset files unchanged (SHA-256 pre & post) — *12/12 raw train/test/RUL files bit-identical*
- **`[PASS]`** 4. Zero fit() / fit_transform() / fit_predict() calls in notebook — *AST-checked; fit_calls=0*
- **`[PASS]`** 5. Exact 100% test engine ↔ official RUL alignment — *FD001=100, FD002=259, FD003=100, FD004=248 aligned by integer unit*
- **`[PASS]`** 6. Exact 28-feature schema & zero NaN/Inf across all 4 test sets — *Exact order verified across all 8 bundle×dataset pairs*
- **`[PASS]`** 7. Causal half-life truncation check (zero future-cycle leakage) — *max causal diff = 0.000e+00*
- **`[PASS]`** 8. Higher anomaly score means more anomalous on all 8 evaluations — *mean(RUL<=30) > mean(RUL>30) verified on 8/8 pairs*
- **`[PASS]`** 9. Deterministic repeated inference (diff == 0.0) — *max repeat diff = 0.000e+00*
- **`[WARNING]`** 10. Proxy label, right-censoring & empirical threshold caveats — *RUL<=30 is proxy (not certified anomaly ground truth); official test engines are right-censored; p99/p995 are empirical (not formal 1%/0.5% FAR guarantees)*

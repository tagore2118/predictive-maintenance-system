# NASA C-MAPSS FD003 — Anomaly Detection Cross-Dataset Verification Report

- **Overall Status:** **PASS** (`19/19` passed, `0` failed)
- **Frozen Source Model:** **Original Isolation Forest (`15_FD003_Anomaly_Detection.ipynb`)**
- **Source Model SHA-256:** `6d73505e1b8b9aa531506ada7371e4448403212bf361d12baf4ee2c72ef2af67`
- **Frozen Thresholds:** `val_opt_f1 = 0.6246` | `train_p99 = 0.5842`
- **Proxy Labels:** `anomaly_proxy_label = 1 if RUL <= 30 else 0` *(experimental proxy labels, NOT certified real-world anomaly labels)*

## Consolidated Proxy-Label Metrics (FD003 Source Test vs Targets)

| Dataset | Protocol | Strategy | Thr | PR-AUC | ROC-AUC | F1 | Precision | Recall | BalAcc | FAR | CM (TN/FP/FN/TP) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FD003 (Source Test) | Cycle-level | `val_opt_f1` | 0.6246 | 0.5885 | 0.9818 | 0.3938 | 0.2540 | 0.8763 | 0.9152 | 4.59% | 15556/749/36/255 |
| FD003 (Source Test) | Final-cycle | `val_opt_f1` | 0.6246 | 0.8501 | 0.9531 | 0.7500 | 0.6429 | 0.9000 | 0.8875 | 12.50% | 70/10/2/18 |
| FD003 (Source Test) | Cycle-level | `train_p99` | 0.5842 | 0.5885 | 0.9818 | 0.2926 | 0.1725 | 0.9622 | 0.9399 | 8.24% | 14962/1343/11/280 |
| FD003 (Source Test) | Final-cycle | `train_p99` | 0.5842 | 0.8501 | 0.9531 | 0.6897 | 0.5263 | 1.0000 | 0.8875 | 22.50% | 62/18/0/20 |
| FD001 | Cycle-level | `val_opt_f1` | 0.6246 | 0.7639 | 0.9890 | 0.6615 | 0.6794 | 0.6446 | 0.8183 | 0.79% | 12663/101/118/214 |
| FD001 | Final-cycle | `val_opt_f1` | 0.6246 | 0.9456 | 0.9813 | 0.8261 | 0.9048 | 0.7600 | 0.8667 | 2.67% | 73/2/6/19 |
| FD001 | Cycle-level | `train_p99` | 0.5842 | 0.7639 | 0.9890 | 0.5692 | 0.4168 | 0.8976 | 0.9325 | 3.27% | 12347/417/34/298 |
| FD001 | Final-cycle | `train_p99` | 0.5842 | 0.9456 | 0.9813 | 0.8421 | 0.7500 | 0.9600 | 0.9267 | 10.67% | 67/8/1/24 |
| FD002 | Cycle-level | `val_opt_f1` | 0.6246 | 0.0339 | 0.5080 | 0.0621 | 0.0320 | 1.0000 | 0.5009 | 99.82% | 59/32845/0/1087 |
| FD002 | Final-cycle | `val_opt_f1` | 0.6246 | 0.2376 | 0.4995 | 0.3812 | 0.2355 | 1.0000 | 0.5000 | 100.00% | 0/198/0/61 |
| FD002 | Cycle-level | `train_p99` | 0.5842 | 0.0339 | 0.5080 | 0.0621 | 0.0320 | 1.0000 | 0.5009 | 99.83% | 56/32848/0/1087 |
| FD002 | Final-cycle | `train_p99` | 0.5842 | 0.2376 | 0.4995 | 0.3812 | 0.2355 | 1.0000 | 0.5000 | 100.00% | 0/198/0/61 |
| FD004 | Cycle-level | `val_opt_f1` | 0.6246 | 0.0249 | 0.5343 | 0.0411 | 0.0210 | 1.0000 | 0.5008 | 99.84% | 66/40284/0/864 |
| FD004 | Final-cycle | `val_opt_f1` | 0.6246 | 0.2401 | 0.5416 | 0.3522 | 0.2137 | 1.0000 | 0.5000 | 100.00% | 0/195/0/53 |
| FD004 | Cycle-level | `train_p99` | 0.5842 | 0.0249 | 0.5343 | 0.0411 | 0.0210 | 1.0000 | 0.5006 | 99.88% | 50/40300/0/864 |
| FD004 | Final-cycle | `train_p99` | 0.5842 | 0.2401 | 0.5416 | 0.3522 | 0.2137 | 1.0000 | 0.5000 | 100.00% | 0/195/0/53 |

## Target Dataset Compatibility & Domain Shift (Frozen FD003 Scaler)

| Dataset | Test Eng | Test Rows | Const Raw (of 16) | Median `|z|` | Max `|z|` | Causal Trunc Diff |
|---|---:|---:|---|---:|---:|---:|
| FD001 | 100 | 13096 | `s10` | 0.63 | 11.06 | 0.0e+00 |
| FD002 | 259 | 33991 | `None` | 79.05 | 3924.02 | 0.0e+00 |
| FD004 | 248 | 41214 | `None` | 79.09 | 3923.69 | 0.0e+00 |

## First-Alert Early-Warning Categories (Mutually Exclusive, Proxy-Based)

| Dataset | Strategy | Thr | A: Useful (10–30) | B: Premature (>30) | C: Late (0–9) | D: Post-fail (<0) | E: Never | Cat A Mean / Med |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| FD001 | `val_opt_f1` | 0.6246 | 9 (9.0%) | 14 (14.0%) | 0 (0.0%) | 0 (0.0%) | 77 (77.0%) | 24.7 / 24.0 |
| FD001 | `train_p99` | 0.5842 | 7 (7.0%) | 27 (27.0%) | 0 (0.0%) | 0 (0.0%) | 66 (66.0%) | 26.0 / 27.0 |
| FD002 | `val_opt_f1` | 0.6246 | 0 (0.0%) | 259 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | N/A / N/A |
| FD002 | `train_p99` | 0.5842 | 0 (0.0%) | 259 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | N/A / N/A |
| FD004 | `val_opt_f1` | 0.6246 | 0 (0.0%) | 248 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | N/A / N/A |
| FD004 | `train_p99` | 0.5842 | 0 (0.0%) | 248 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | N/A / N/A |

## Verification Checklist (19/19)

- **`[PASS]`** 1. Correct original FD003 model selected — *Original 15 Isolation Forest (not 15B)*
- **`[PASS]`** 2. Model SHA-256 unchanged — *6d73505e1b8b9aa531506ada...*
- **`[PASS]`** 3. Exact 32 feature names and order preserved — *FD003 scaled repro diff = 7.105e-15*
- **`[PASS]`** 4. Frozen preprocessing artifacts unchanged — *prep_sha256_ok=True*
- **`[PASS]`** 5. No model retraining — *Zero .fit() calls executed*
- **`[PASS]`** 6. No new scaler or KMeans fitting — *Only frozen FD003 anomaly_pipeline.transform() used*
- **`[PASS]`** 7. No target-specific healthy-reference fitting — *FD003 n_samples_seen_=2400 unchanged*
- **`[PASS]`** 8. Both original thresholds unchanged — *val_opt_f1=0.6246, train_p99=0.5842*
- **`[PASS]`** 9. Higher anomaly score means more anomalous — *score = -IF.score_samples(X); FD001 RUL<=30 mean > FD003 healthy-ref mean*
- **`[PASS]`** 10. No future-cycle leakage — *FD001:0.0e+00, FD002:0.0e+00, FD004:0.0e+00*
- **`[PASS]`** 11. No RUL or failure information in model inputs — *Strictly 32 sensor/rmean10 cols passed*
- **`[PASS]`** 12. Correct proxy-label construction — *anomaly_proxy_label = (RUL <= 30)*
- **`[PASS]`** 13. Correct official RUL alignment — *FD001=100, FD002=259, FD004=248 aligned*
- **`[PASS]`** 14. Correct cycle-level evaluation — *Independent PR-AUC check passed (< 1e-12)*
- **`[PASS]`** 15. Correct final-cycle evaluation — *Independent F1 check passed (< 1e-12)*
- **`[PASS]`** 16. Correct first-alert analysis — *Mutually exclusive A..E sums match 100/259/248 engines*
- **`[PASS]`** 17. Deterministic anomaly scores — *repeat max |diff| = 0.000e+00*
- **`[PASS]`** 18. Original FD003 artifacts unchanged — *raw_13=True, prep=True, orig_anom=True*
- **`[PASS]`** 19. All target datasets evaluated successfully — *3 targets × 2 protocols × 2 thresholds = 12 rows*

## Generalisation Limitations
- FD003 is a single-operating-condition dataset; applying its frozen scaler directly to FD002/FD004 (6 operating conditions) induces massive multi-condition z-score shifts without regime normalisation.
- Both proxy labels (`RUL <= 30`) and first-alert categories are RUL-derived estimates, not certified real-world anomaly labels or warnings.
- Zero retraining, zero refitting, and zero threshold optimisation were performed on any target dataset.

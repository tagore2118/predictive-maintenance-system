# NASA C-MAPSS — Unified Anomaly Detection Protocol A Verification Report

- **Overall Status:** **`PASS WITH WARNING`** (`11` PASS, `1` WARNING, `0` FAIL / `12` total)
- **Scope:** **In-Domain Development & Validation ONLY** (`567` train / `142` val engines, `17,010` healthy-ref rows) — **NO official test datasets loaded or evaluated!**
- **Feature Schema:** Exact **`28` common features** (`14` common sensors + `14` causal `_rmean10`, `Branch B`)
- **Timestamp (UTC):** `2026-12-26T08:16:41.257059+00:00`

---

## 1. Combined Validation Results (`142` Unseen Engines)

| Strategy | Algorithm | Config | Thr Strategy | Thr | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | Proxy FAR (`RUL>30`) | HR FAR | Fit (s) | Pred (s) |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategy_B_FullTrain | **LOF (novelty=True)** | `LOF_k35` | `train_p99` | 1.4990 | 0.8590 | 0.9753 | 0.5602 | 0.9741 | 0.7113 | 0.9271 | 11.98% | 0.82% | 2.58 | 4.55 |
| Strategy_B_FullTrain | **One-Class SVM** | `OCSVM_nu001_g001` | `train_p99` | 0.4292 | 0.8536 | 0.9764 | 0.4818 | 0.9952 | 0.6493 | 0.9138 | 16.77% | 0.68% | 1.05 | 2.52 |
| Strategy_A_HealthyOnly | **LOF (novelty=True)** | `LOF_k50` | `train_p99` | 1.4454 | 0.8376 | 0.9717 | 0.5369 | 0.9732 | 0.6920 | 0.9208 | 13.15% | 0.96% | 1.95 | 4.00 |
| Strategy_A_HealthyOnly | **One-Class SVM** | `OCSVM_nu001_g001` | `train_p99` | 0.5623 | 0.8268 | 0.9713 | 0.4584 | 0.9943 | 0.6275 | 0.9051 | 18.41% | 0.77% | 0.96 | 2.46 |
| Strategy_A_HealthyOnly | **Isolation Forest** | `IF_n200_auto` | `train_p99` | 0.6058 | 0.8264 | 0.9709 | 0.6929 | 0.8505 | 0.7637 | 0.8957 | 5.91% | 0.09% | 2.14 | 1.08 |
| Strategy_B_FullTrain | **Isolation Forest** | `IF_n200_auto` | `train_p99` | 0.6031 | 0.8047 | 0.9685 | 0.6872 | 0.8373 | 0.7549 | 0.8888 | 5.97% | 0.09% | 2.35 | 1.36 |
| Strategy_B_FullTrain | **LOF (novelty=True)** | `LOF_k35` | `val_opt_f1` | 1.9397 | 0.8590 | 0.9753 | 0.6813 | 0.9003 | 0.7756 | 0.9171 | 6.60% | 0.05% | 2.58 | 4.55 |
| Strategy_B_FullTrain | **One-Class SVM** | `OCSVM_nu001_g001` | `val_opt_f1` | 11.3873 | 0.8536 | 0.9764 | 0.6840 | 0.9039 | 0.7787 | 0.9192 | 6.54% | 0.05% | 1.05 | 2.52 |
| Strategy_A_HealthyOnly | **LOF (novelty=True)** | `LOF_k50` | `val_opt_f1` | 1.8803 | 0.8376 | 0.9717 | 0.6530 | 0.9014 | 0.7573 | 0.9132 | 7.51% | 0.02% | 1.95 | 4.00 |
| Strategy_A_HealthyOnly | **One-Class SVM** | `OCSVM_nu001_g001` | `val_opt_f1` | 13.2308 | 0.8268 | 0.9713 | 0.6526 | 0.9010 | 0.7569 | 0.9129 | 7.51% | 0.02% | 0.96 | 2.46 |
| Strategy_A_HealthyOnly | **Isolation Forest** | `IF_n200_auto` | `val_opt_f1` | 0.5890 | 0.8264 | 0.9709 | 0.6456 | 0.9007 | 0.7521 | 0.9116 | 7.75% | 0.26% | 2.14 | 1.08 |
| Strategy_B_FullTrain | **Isolation Forest** | `IF_n200_auto` | `val_opt_f1` | 0.5841 | 0.8047 | 0.9685 | 0.6386 | 0.9005 | 0.7473 | 0.9103 | 7.98% | 0.31% | 2.35 | 1.36 |

### Label-Free Diagnostic `train_p995` (OOF 99.5th Percentile Healthy-Ref)

| Strategy | Algorithm | Thr (`p995`) | Prec | Rec | F1 | Proxy FAR (`RUL>30`) | HR FAR |
|---|---|---:|---:|---:|---:|---:|---:|
| Strategy_B_FullTrain | LOF (novelty=True) | 1.5969 | 0.5966 | 0.9602 | 0.7360 | 10.17% | 0.47% |
| Strategy_B_FullTrain | One-Class SVM | 1.8471 | 0.5103 | 0.9893 | 0.6733 | 14.88% | 0.40% |
| Strategy_A_HealthyOnly | LOF (novelty=True) | 1.5396 | 0.5704 | 0.9607 | 0.7158 | 11.34% | 0.56% |
| Strategy_A_HealthyOnly | One-Class SVM | 1.5984 | 0.4774 | 0.9911 | 0.6444 | 17.00% | 0.52% |
| Strategy_A_HealthyOnly | Isolation Forest | 0.6194 | 0.7285 | 0.7919 | 0.7589 | 4.62% | 0.00% |
| Strategy_B_FullTrain | Isolation Forest | 0.6191 | 0.7282 | 0.7572 | 0.7424 | 4.43% | 0.00% |

---

## 2. Per-Dataset Validation Results (`Strategy_A_HealthyOnly` & `Strategy_B_FullTrain`, `val_opt_f1` & `train_p99`)

| Strategy | Algorithm | Dataset | Thr Strategy | PR-AUC | ROC-AUC | Prec | Rec | F1 | Proxy FAR (`RUL>30`) | HR FAR |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Strategy_A_HealthyOnly | Isolation Forest | **FD001** | `train_p99` | 0.9422 | 0.9878 | 0.7523 | 0.9403 | 0.8358 | 5.62% | 0.00% |
| Strategy_A_HealthyOnly | One-Class SVM | **FD001** | `train_p99` | 0.9107 | 0.9830 | 0.4738 | 0.9935 | 0.6417 | 20.01% | 0.17% |
| Strategy_A_HealthyOnly | LOF (novelty=True) | **FD001** | `train_p99` | 0.8987 | 0.9794 | 0.5810 | 0.9839 | 0.7305 | 12.87% | 0.33% |
| Strategy_A_HealthyOnly | Isolation Forest | **FD002** | `train_p99` | 0.9150 | 0.9827 | 0.8809 | 0.7525 | 0.8116 | 1.84% | 0.00% |
| Strategy_A_HealthyOnly | LOF (novelty=True) | **FD002** | `train_p99` | 0.7954 | 0.9627 | 0.5644 | 0.9541 | 0.7092 | 13.34% | 1.22% |
| Strategy_A_HealthyOnly | One-Class SVM | **FD002** | `train_p99` | 0.7946 | 0.9659 | 0.4929 | 0.9901 | 0.6581 | 18.46% | 1.03% |
| Strategy_A_HealthyOnly | LOF (novelty=True) | **FD003** | `train_p99` | 0.9227 | 0.9872 | 0.5238 | 0.9935 | 0.6860 | 12.85% | 1.17% |
| Strategy_A_HealthyOnly | One-Class SVM | **FD003** | `train_p99` | 0.9065 | 0.9851 | 0.4357 | 1.0000 | 0.6070 | 18.43% | 0.67% |
| Strategy_A_HealthyOnly | Isolation Forest | **FD003** | `train_p99` | 0.8938 | 0.9829 | 0.5935 | 0.9677 | 0.7357 | 9.43% | 0.33% |
| Strategy_A_HealthyOnly | LOF (novelty=True) | **FD004** | `train_p99` | 0.8417 | 0.9739 | 0.5020 | 0.9806 | 0.6640 | 13.20% | 0.87% |
| Strategy_A_HealthyOnly | One-Class SVM | **FD004** | `train_p99` | 0.8313 | 0.9727 | 0.4306 | 0.9968 | 0.6014 | 17.89% | 0.80% |
| Strategy_A_HealthyOnly | Isolation Forest | **FD004** | `train_p99` | 0.7940 | 0.9659 | 0.6018 | 0.8697 | 0.7113 | 7.81% | 0.13% |
| Strategy_A_HealthyOnly | Isolation Forest | **FD001** | `val_opt_f1` | 0.9422 | 0.9878 | 0.6962 | 0.9645 | 0.8087 | 7.63% | 0.00% |
| Strategy_A_HealthyOnly | One-Class SVM | **FD001** | `val_opt_f1` | 0.9107 | 0.9830 | 0.7242 | 0.9403 | 0.8182 | 6.49% | 0.00% |
| Strategy_A_HealthyOnly | LOF (novelty=True) | **FD001** | `val_opt_f1` | 0.8987 | 0.9794 | 0.7127 | 0.9323 | 0.8078 | 6.81% | 0.00% |
| Strategy_A_HealthyOnly | Isolation Forest | **FD002** | `val_opt_f1` | 0.9150 | 0.9827 | 0.8223 | 0.8325 | 0.8274 | 3.26% | 0.06% |
| Strategy_A_HealthyOnly | LOF (novelty=True) | **FD002** | `val_opt_f1` | 0.7954 | 0.9627 | 0.6947 | 0.8567 | 0.7672 | 6.82% | 0.06% |
| Strategy_A_HealthyOnly | One-Class SVM | **FD002** | `val_opt_f1` | 0.7946 | 0.9659 | 0.7156 | 0.8474 | 0.7759 | 6.10% | 0.06% |
| Strategy_A_HealthyOnly | LOF (novelty=True) | **FD003** | `val_opt_f1` | 0.9227 | 0.9872 | 0.6387 | 0.9694 | 0.7700 | 7.80% | 0.00% |
| Strategy_A_HealthyOnly | One-Class SVM | **FD003** | `val_opt_f1` | 0.9065 | 0.9851 | 0.6151 | 0.9742 | 0.7541 | 8.68% | 0.00% |
| Strategy_A_HealthyOnly | Isolation Forest | **FD003** | `val_opt_f1` | 0.8938 | 0.9829 | 0.5433 | 0.9806 | 0.6993 | 11.73% | 0.67% |
| Strategy_A_HealthyOnly | LOF (novelty=True) | **FD004** | `val_opt_f1` | 0.8417 | 0.9739 | 0.6025 | 0.9084 | 0.7245 | 8.13% | 0.00% |
| Strategy_A_HealthyOnly | One-Class SVM | **FD004** | `val_opt_f1` | 0.8313 | 0.9727 | 0.5934 | 0.9116 | 0.7189 | 8.48% | 0.00% |
| Strategy_A_HealthyOnly | Isolation Forest | **FD004** | `val_opt_f1` | 0.7940 | 0.9659 | 0.5596 | 0.9142 | 0.6943 | 9.76% | 0.40% |
| Strategy_B_FullTrain | Isolation Forest | **FD001** | `train_p99` | 0.9432 | 0.9878 | 0.8017 | 0.9065 | 0.8509 | 4.07% | 0.00% |
| Strategy_B_FullTrain | One-Class SVM | **FD001** | `train_p99` | 0.9198 | 0.9845 | 0.4952 | 0.9935 | 0.6609 | 18.37% | 0.17% |
| Strategy_B_FullTrain | LOF (novelty=True) | **FD001** | `train_p99` | 0.9167 | 0.9816 | 0.5992 | 0.9839 | 0.7448 | 11.93% | 0.17% |
| Strategy_B_FullTrain | Isolation Forest | **FD002** | `train_p99` | 0.9037 | 0.9811 | 0.8618 | 0.7469 | 0.8003 | 2.17% | 0.00% |
| Strategy_B_FullTrain | One-Class SVM | **FD002** | `train_p99` | 0.8232 | 0.9715 | 0.5192 | 0.9913 | 0.6814 | 16.63% | 0.64% |
| Strategy_B_FullTrain | LOF (novelty=True) | **FD002** | `train_p99` | 0.8142 | 0.9657 | 0.5805 | 0.9553 | 0.7222 | 12.51% | 1.28% |
| Strategy_B_FullTrain | LOF (novelty=True) | **FD003** | `train_p99` | 0.9545 | 0.9924 | 0.5898 | 0.9903 | 0.7393 | 9.80% | 0.33% |
| Strategy_B_FullTrain | One-Class SVM | **FD003** | `train_p99` | 0.9380 | 0.9902 | 0.4825 | 1.0000 | 0.6509 | 15.26% | 0.67% |
| Strategy_B_FullTrain | Isolation Forest | **FD003** | `train_p99` | 0.8711 | 0.9789 | 0.5960 | 0.9565 | 0.7344 | 9.23% | 0.33% |
| Strategy_B_FullTrain | LOF (novelty=True) | **FD004** | `train_p99` | 0.8588 | 0.9768 | 0.5180 | 0.9832 | 0.6785 | 12.42% | 0.80% |
| Strategy_B_FullTrain | One-Class SVM | **FD004** | `train_p99` | 0.8534 | 0.9769 | 0.4438 | 0.9981 | 0.6144 | 16.98% | 0.93% |
| Strategy_B_FullTrain | Isolation Forest | **FD004** | `train_p99` | 0.7769 | 0.9626 | 0.5843 | 0.8561 | 0.6946 | 8.27% | 0.13% |
| Strategy_B_FullTrain | Isolation Forest | **FD001** | `val_opt_f1` | 0.9432 | 0.9878 | 0.7230 | 0.9516 | 0.8217 | 6.61% | 0.00% |
| Strategy_B_FullTrain | One-Class SVM | **FD001** | `val_opt_f1` | 0.9198 | 0.9845 | 0.7439 | 0.9323 | 0.8275 | 5.82% | 0.00% |
| Strategy_B_FullTrain | LOF (novelty=True) | **FD001** | `val_opt_f1` | 0.9167 | 0.9816 | 0.7247 | 0.9258 | 0.8130 | 6.38% | 0.00% |
| Strategy_B_FullTrain | Isolation Forest | **FD002** | `val_opt_f1` | 0.9037 | 0.9811 | 0.8060 | 0.8400 | 0.8226 | 3.66% | 0.06% |
| Strategy_B_FullTrain | One-Class SVM | **FD002** | `val_opt_f1` | 0.8232 | 0.9715 | 0.7454 | 0.8517 | 0.7950 | 5.27% | 0.06% |
| Strategy_B_FullTrain | LOF (novelty=True) | **FD002** | `val_opt_f1` | 0.8142 | 0.9657 | 0.7163 | 0.8536 | 0.7789 | 6.13% | 0.06% |
| Strategy_B_FullTrain | LOF (novelty=True) | **FD003** | `val_opt_f1` | 0.9545 | 0.9924 | 0.7096 | 0.9694 | 0.8194 | 5.65% | 0.00% |
| Strategy_B_FullTrain | One-Class SVM | **FD003** | `val_opt_f1` | 0.9380 | 0.9902 | 0.6799 | 0.9694 | 0.7992 | 6.50% | 0.17% |
| Strategy_B_FullTrain | Isolation Forest | **FD003** | `val_opt_f1` | 0.8711 | 0.9789 | 0.5567 | 0.9742 | 0.7085 | 11.04% | 0.67% |
| Strategy_B_FullTrain | LOF (novelty=True) | **FD004** | `val_opt_f1` | 0.8588 | 0.9768 | 0.6256 | 0.9110 | 0.7418 | 7.40% | 0.07% |
| Strategy_B_FullTrain | One-Class SVM | **FD004** | `val_opt_f1` | 0.8534 | 0.9769 | 0.6167 | 0.9206 | 0.7386 | 7.77% | 0.00% |
| Strategy_B_FullTrain | Isolation Forest | **FD004** | `val_opt_f1` | 0.7769 | 0.9626 | 0.5392 | 0.9135 | 0.6782 | 10.60% | 0.53% |

---

## 3. Early-Warning Analysis (Combined `142` Validation Engines, Mutually Exclusive First Alert)

> **Important:** Category B (`>30` cycles before failure) is **NOT** counted as a useful early warning.

| Strategy | Algorithm | Thr Strategy | A: Useful (10–30) | B: Premature (>30) | C: Late (0–9) | D: Post-fail | E: Never | Cat A Mean Lead | Cat A Med Lead | Cycle Proxy FAR |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategy_A_HealthyOnly | Isolation Forest | `train_p99` | 50 (35.2%) | 91 (64.1%) | 1 (0.7%) | 0 | 0 (0.0%) | 22.82 | 23.0 | 5.91% |
| Strategy_A_HealthyOnly | Isolation Forest | `val_opt_f1` | 36 (25.4%) | 106 (74.7%) | 0 (0.0%) | 0 | 0 (0.0%) | 24.19 | 24.5 | 7.75% |
| Strategy_A_HealthyOnly | LOF (novelty=True) | `train_p99` | 11 (7.8%) | 131 (92.2%) | 0 (0.0%) | 0 | 0 (0.0%) | 25.45 | 25.0 | 13.15% |
| Strategy_A_HealthyOnly | LOF (novelty=True) | `val_opt_f1` | 46 (32.4%) | 96 (67.6%) | 0 (0.0%) | 0 | 0 (0.0%) | 23.09 | 23.0 | 7.51% |
| Strategy_A_HealthyOnly | One-Class SVM | `train_p99` | 2 (1.4%) | 140 (98.6%) | 0 (0.0%) | 0 | 0 (0.0%) | 27.5 | 27.5 | 18.41% |
| Strategy_A_HealthyOnly | One-Class SVM | `val_opt_f1` | 44 (31.0%) | 98 (69.0%) | 0 (0.0%) | 0 | 0 (0.0%) | 23.0 | 23.5 | 7.51% |
| Strategy_B_FullTrain | Isolation Forest | `train_p99` | 56 (39.4%) | 85 (59.9%) | 1 (0.7%) | 0 | 0 (0.0%) | 21.89 | 22.0 | 5.97% |
| Strategy_B_FullTrain | Isolation Forest | `val_opt_f1` | 37 (26.1%) | 105 (73.9%) | 0 (0.0%) | 0 | 0 (0.0%) | 23.51 | 24.0 | 7.98% |
| Strategy_B_FullTrain | LOF (novelty=True) | `train_p99` | 12 (8.4%) | 130 (91.5%) | 0 (0.0%) | 0 | 0 (0.0%) | 27.0 | 28.0 | 11.98% |
| Strategy_B_FullTrain | LOF (novelty=True) | `val_opt_f1` | 46 (32.4%) | 96 (67.6%) | 0 (0.0%) | 0 | 0 (0.0%) | 23.07 | 24.0 | 6.60% |
| Strategy_B_FullTrain | One-Class SVM | `train_p99` | 3 (2.1%) | 139 (97.9%) | 0 (0.0%) | 0 | 0 (0.0%) | 28.33 | 29.0 | 16.77% |
| Strategy_B_FullTrain | One-Class SVM | `val_opt_f1` | 47 (33.1%) | 95 (66.9%) | 0 (0.0%) | 0 | 0 (0.0%) | 23.34 | 24.0 | 6.54% |

---

## 4. Secondary Experiment — Pooled vs `6` Regime-Specific Detectors (`Strategy_A_HealthyOnly` + `LOF (novelty=True)`)

| Architecture | Thr Strategy | PR-AUC | ROC-AUC | Prec | Rec | F1 | Proxy FAR (`RUL>30`) | HR FAR | Fit (s) | Pred (s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Pooled (1 detector)** | `train_p99` | 0.8376 | 0.9717 | 0.5369 | 0.9732 | 0.6920 | 13.15% | 0.96% | 1.95 | 4.00 |
| **6 Regime-Specific (per-reg p99)** | `reg_p99_oof` | 0.8277 | 0.9702 | 0.5252 | 0.9711 | 0.6818 | 13.75% | 1.27% | 2.30 | 1.09 |
| **Pooled (1 detector)** | `val_opt_f1` | 0.8376 | 0.9717 | 0.6530 | 0.9014 | 0.7573 | 7.51% | 0.02% | 1.95 | 4.00 |
| **6 Regime-Specific (z-calib)** | `val_opt_f1` | 0.8277 | 0.9702 | 0.6456 | 0.9007 | 0.7521 | 7.75% | 0.05% | 2.30 | 1.09 |

---

## 5. Clear Recommendations

1. **Best Detector:** **`LOF (novelty=True)`** (highest combined validation PR-AUC `0.8590`, ROC-AUC `0.9753` under `Strategy_B_FullTrain`). Best primary `Strategy A` detector: **`LOF (novelty=True)`** (PR-AUC `0.8376`, ROC-AUC `0.9717`).
2. **Best Preprocessing Strategy:** **`Strategy_B_FullTrain`** (leads `Strategy_A_HealthyOnly` by `+0.0214` PR-AUC: `0.8590` vs `0.8376`).
3. **Best Threshold Strategy:** Retain **`train_p99` (OOF 99th percentile)** as the **label-free primary deployment threshold** (with `train_p995` diagnostic for lower false-alarm operations) and **`val_opt_f1` (`max F1 s.t. Recall >= 0.90`)** as the **proxy-guided operating threshold** for maintenance scheduling comparison.
4. **Pooled vs Regime-Specific:** **Pooled Healthy-Reference Detector** (simpler, single calibrated score scale, PR-AUC diff of 6-regime vs pooled = `-0.0099`: `0.8277` vs `0.8376`).
5. **Ready for Official Test Evaluation?** **YES — after completing Protocol B (LODO) design/evaluation if cross-dataset zero-shot evidence is desired, OR directly as a frozen Protocol A evaluation**, because all candidate bundles, preprocessing objects, feature ordering (`28`), and thresholds are frozen with `max_reload_diff = 0.000e+00`, `max_causal_diff = 0.000e+00`, and zero official test access so far!

---

## 6. Scientific Distinctions & Limitations

- **Unsupervised anomaly scores** reflect statistical deviation from the healthy-reference distribution (`cycles 1..30`), **NOT** failure probabilities.
- **Proxy validation metrics (`RUL <= 30`)** measure alignment with an engineered near-failure horizon, **NOT** certified real-world anomaly labels.
- **Anomaly detection does NOT guarantee failure prediction**; premature alerts (`Category B`) may reflect real incipient degradation rather than false alarms, and must remain separated from useful early warnings (`Category A: 10–30 cycles`).

---

## 7. Verification Checklist

- **`[PASS]`** 1. No official test or RUL data loaded — *Zero pd.read_csv calls on test_*.txt / RUL_*.txt; SHA-256 read-only only*
- **`[PASS]`** 2. Exact engine split (567 train / 142 val, 17,010 HR) — *FD001=80/20, FD002=208/52, FD003=80/20, FD004=199/50; 0 overlap*
- **`[PASS]`** 3. No RUL or proxy labels used for fitting — *Preprocessing & detectors receive sensor/setting features only (healthy-ref rows)*
- **`[PASS]`** 4. No validation engine leakage in CV or final fits — *11 prep fits logged; all excl_overlap == 0*
- **`[PASS]`** 5. All preprocessing fold-specific in GroupKFold(3) — *6 CV + 3 6-regime OOF fold-specific prep fits logged (op_scaler, KMeans6, reg_stats)*
- **`[PASS]`** 6. Exact 28-feature schema & order verified — *14 common sensors + 14 causal rmean10; 0 forbidden columns*
- **`[PASS]`** 7. No future-cycle leakage (half-life truncation) — *max causal diff = 0.000e+00*
- **`[PASS]`** 8. Label-free train_p99 computed strictly out-of-fold — *17,010 GroupKFold(3) OOF healthy-ref scores per config*
- **`[PASS]`** 9. Deterministic predictions (repeat diff == 0.0) — *All 6 candidates bit-identical across repeated inference*
- **`[PASS]`** 10. Saved bundle reload consistency (6/6) — *max reload diff = 0.000e+00*
- **`[PASS]`** 11. Previous artifacts & raw NASA files unchanged — *17/17 SHA-256 unchanged*
- **`[WARNING]`** 12. Healthy-ref (cycles 1..30) & proxy label caveats — *Experimental healthy-ref assumption (not NASA-certified); RUL<=30 is proxy evaluation only; official test still UNTOUCHED*

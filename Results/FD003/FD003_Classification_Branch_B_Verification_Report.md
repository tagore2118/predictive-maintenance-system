# NASA C-MAPSS FD003 — Classification Branch B Verification Report

- **Overall Status:** **PASS** (`15/15` passed, `0` failed)
- **Target Sensors (5):** `s12, s9, s11, s14, s7` (`+25` causal features → `107` total features)
- **Best Branch B Model:** **`Gradient Boosting`** (threshold: **`0.440`**, `max F1 s.t. Recall >= 0.95`)
- **Best Branch B Hyperparameters:** `default untuned`
- **Branch B Model Bundle SHA-256:** `45bbd385ad648afc4300263d01b56238f3fed7bc538b26bf3aa0f2e31b458205`
- **Final Branch Selection:** **`Branch_A`**
- **Decision Rationale:** Branch B (Gradient Boosting, thr=0.440, 107 feats) did NOT meet the meaningful validation improvement threshold over Branch A (Gradient Boosting, thr=0.430, 82 feats): dF1=+0.0014, dPR-AUC=+0.0012, dRecall=-0.0032, dPrecision=+0.0059 (+25 features). Retaining simpler Branch A per parsimony and validation-only selection rules.

## Branch A vs Branch B Comparison (Validation Set — 20 Unseen Engines, 4,708 Rows)

| Metric | Branch A | Branch B | Delta (B - A) |
|---|---:|---:|---:|
| Selected algorithm | Gradient Boosting | Gradient Boosting | — |
| Selected threshold | 0.430 | 0.440 | +0.010 |
| Precision | 0.9446 | 0.9505 | +0.0059 |
| Recall | 0.9629 | 0.9597 | -0.0032 |
| F1 | 0.9537 | 0.9551 | +0.0014 |
| PR-AUC | 0.9919 | 0.9930 | +0.0012 |
| ROC-AUC | 0.9987 | 0.9989 | +0.0002 |
| Balanced Accuracy | 0.9772 | 0.9760 | -0.0011 |
| Accuracy | 0.9877 | 0.9881 | +0.0004 |
| False Negatives (FN) | 23 | 25 | +2 |
| False Positives (FP) | 35 | 31 | -4 |
| Train F1 (at thr) | 0.9897 | 0.9932 | +0.0034 |
| Train-Val F1 Gap | 0.0361 | 0.0381 | +0.0020 |
| CV PR-AUC (GroupKFold 3) | N/A (untuned) | N/A (untuned) | — |
| Number of features | 82 | 107 | +25 |
| Fit / Search time (s) | 33.3 | 32.3 | -1.0 |

## Official FD003 Test Results

Branch A remained selected on validation data. Branch B was **NOT** evaluated on the official test set. Original Branch A official test results (preserved unchanged):
- **Cycle-level (16,596 rows):** Acc=`0.9954`, Prec=`0.8452`, Rec=`0.9003`, F1=`0.8719`, ROC-AUC=`0.9992`, PR-AUC=`0.9597`, BalAcc=`0.9487`, CM=`TN=16257, FP=48, FN=29, TP=262`
- **Final-cycle-per-engine (100 engines):** Acc=`0.9700`, Prec=`0.9048`, Rec=`0.9500`, F1=`0.9268`, ROC-AUC=`0.9969`, PR-AUC=`0.9883`, BalAcc=`0.9625`, CM=`TN=78, FP=2, FN=1, TP=19`

## Top 10 Branch B Features (Validation Permutation Importance — PR-AUC)

- New Branch B features in Top 10: **`6/10`** | Top 20: **`7/20`**

| Feature | New (B) | Native Imp | Perm Imp Mean | Perm Imp Std |
|---|---:|---:|---:|---:|
| `s9_slope40` | Yes | 0.02983 | 0.00242 | 0.00021 |
| `s11_slope40` | Yes | 0.07959 | 0.00241 | 0.00064 |
| `s11_dbase` | No | 0.10807 | 0.00111 | 0.00052 |
| `s12_slope20` | No | 0.00575 | 0.00089 | 0.00009 |
| `s12_slope40` | Yes | 0.02056 | 0.00085 | 0.00024 |
| `time_cycles` | No | 0.00629 | 0.00084 | 0.00020 |
| `s14_slope40` | Yes | 0.00664 | 0.00082 | 0.00007 |
| `s9_slope20` | No | 0.00104 | 0.00065 | 0.00006 |
| `s9_rstd20` | Yes | 0.00388 | 0.00061 | 0.00005 |
| `s12_rstd20` | Yes | 0.00422 | 0.00057 | 0.00007 |

## Verification Checklist (15/15)

- **`[PASS]`** 1. Exact original 82 Branch A features retained
- **`[PASS]`** 2. Additional 25 Branch B features correctly generated (107 total, no NaN/Inf)
- **`[PASS]`** 3. Same 80/20 engine-wise split preserved (zero overlap)
- **`[PASS]`** 4. No target/RUL/unit leakage in Branch B model inputs
- **`[PASS]`** 5. No future-cycle leakage (half-life truncation test < 1e-12)
- **`[PASS]`** 6. Rolling calculations remain engine-specific (order-independence diff == 0)
- **`[PASS]`** 7. No official test data used for training, tuning or branch selection
- **`[PASS]`** 8. GroupKFold(3) uses engine IDs as groups
- **`[PASS]`** 9. Transformations fitted on training data only
- **`[PASS]`** 10. Threshold selected using validation only (max F1 s.t. Recall >= 0.95)
- **`[PASS]`** 11. Independent metric calculations match (diff < 1e-12)
- **`[PASS]`** 12. Predictions are deterministic (diff == 0.0)
- **`[PASS]`** 13. Saved model reload reproduces predictions (diff < 1e-12)
- **`[PASS]`** 14. Original Branch A model & artifacts unchanged (SHA-256)
- **`[PASS]`** 15. Raw NASA files & FD003 preprocessing artifacts unchanged (SHA-256)

- `causal_trunc_diff=0.000e+00` | `eng_indep_diff=0.000e+00` | `s20_cross_check_max=4.441e-16`
- `metric_diff=0.000e+00` | `repro_diff=0.000e+00` | `reload_diff=0.000e+00`

# NASA C-MAPSS — Final Unified Classification Verification Report

- **Overall Status:** **`PASS WITH WARNING`** (`14` PASS, `1` WARNING, `0` FAIL / `15` total)
- **Model:** `XGBoost Classifier` (`v1.0.0`, Branch B, **`72` common features**, `14` sensors, `KMeans(6)`)
- **Hyperparameters:** `{"n_estimators": 200, "max_depth": 4, "learning_rate": 0.1, "subsample": 0.8, "colsample_bytree": 0.8, "min_child_weight": 1, "scale_pos_weight": 6.296009827562673, "tree_method": "hist", "random_state": 42}`
- **Frozen OOF Threshold:** **`0.7350`** — *Maximises OOF F1 (0.9419) subject to OOF Recall >= 0.95 (achieved Recall=0.9545, Precision=0.9295).*
- **Deployment Bundle:** `Models/Unified_Classification/unified_cmapss_cls_deployment_bundle.joblib`
- **Bundle SHA-256:** `24a25ed6bee9e5ea7313b0dcf4a177973acf7cbb47acc34fc25cc76cbf721774`

## 1. Combined 5-Fold `GroupKFold` Out-of-Fold Metrics (`160,359` Rows, `709` Engines)
- PR-AUC=`0.98662`, ROC-AUC=`0.99792`, Accuracy=`0.9838`, Precision=`0.9295`, Recall=`0.9545`, F1=`0.9419`, BalAcc=`0.9715`, CM=`136790/1590/1000/20979`

## 2. Official Test Results (Reloaded Frozen Bundle, `thr* = 0.7350`)
| Dataset | Protocol | N (`pos`) | PR-AUC | ROC-AUC | Prec | Rec | F1 | BalAcc | Acc | CM (`TN/FP/FN/TP`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **FD001** | cycle_level | 13,096 (332) | 0.98017 | 0.99945 | 0.8915 | 0.9157 | 0.9034 | 0.9564 | 0.9950 | `12727/37/28/304` |
| **FD001** | final_cycle | 100 (25) | 1.00000 | 1.00000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | `75/0/0/25` |
| **FD002** | cycle_level | 33,991 (1,087) | 0.97181 | 0.99896 | 0.9019 | 0.9135 | 0.9077 | 0.9551 | 0.9941 | `32796/108/94/993` |
| **FD002** | final_cycle | 259 (61) | 0.99805 | 0.99942 | 0.9683 | 1.0000 | 0.9839 | 0.9949 | 0.9923 | `196/2/0/61` |
| **FD003** | cycle_level | 16,596 (291) | 0.98054 | 0.99963 | 0.9070 | 0.9381 | 0.9223 | 0.9682 | 0.9972 | `16277/28/18/273` |
| **FD003** | final_cycle | 100 (20) | 0.99512 | 0.99875 | 0.9500 | 0.9500 | 0.9500 | 0.9688 | 0.9800 | `79/1/1/19` |
| **FD004** | cycle_level | 41,214 (864) | 0.91462 | 0.99828 | 0.8291 | 0.9039 | 0.8649 | 0.9500 | 0.9941 | `40189/161/83/781` |
| **FD004** | final_cycle | 248 (53) | 0.98379 | 0.99526 | 0.8929 | 0.9434 | 0.9174 | 0.9563 | 0.9637 | `189/6/3/50` |

## 3. Unified Model vs Individual In-Domain Models
| Dataset | Unified Cyc F1 | In-Domain Cyc F1 | Δ Cyc F1 | Unified FC F1 | In-Domain FC F1 | Δ FC F1 | Unified FC PR-AUC | In-Domain FC PR-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | 0.9034 | 0.8636 | +0.0398 | 1.0000 | 0.9412 | +0.0588 | 1.0000 | 0.9938 |
| **FD002** | 0.9077 | 0.8702 | +0.0375 | 0.9839 | 0.9760 | +0.0079 | 0.9981 | 0.9979 |
| **FD003** | 0.9223 | 0.8719 | +0.0504 | 0.9500 | 0.9268 | +0.0232 | 0.9951 | 0.9883 |
| **FD004** | 0.8649 | 0.8385 | +0.0264 | 0.9174 | 0.9009 | +0.0165 | 0.9838 | 0.9812 |

## 4. Verification & Audit Checklist

- **`[PASS]`** 1. All four training datasets included — *FD001+FD002+FD003+FD004 = 709 engines / 160,359 rows*
- **`[PASS]`** 2. Engine IDs globally unique — *global_unit = f'{dataset}_{unit}'; 0 collisions*
- **`[PASS]`** 3. Dataset identity not a model feature — *Metadata excluded from X*
- **`[PASS]`** 4. Exact 72-feature schema used — *Verified exact match vs ExpA_BranchB_72f_bundle.joblib*
- **`[PASS]`** 5. Feature order consistent across train/OOF/test/bundle — *Exact 72-col order verified everywhere*
- **`[PASS]`** 6. All features causal / no future-cycle leakage — *max half-life trunc diff=0.000e+00*
- **`[PASS]`** 7. No RUL or target leakage — *0 ID/RUL/target cols in MODEL_FEATURES*
- **`[PASS]`** 8. OOF predictions genuinely out-of-fold — *5-fold GroupKFold; 160,359/160,359 rows scored OOF*
- **`[PASS]`** 9. Preprocessing fitted separately inside every OOF fold — *15 OOF prep fits + 5 OOF model fits logged; excl_overlap=0*
- **`[PASS]`** 10. Final preprocessing & model use training data only — *n_samples_seen_=160,359 (709 train engines only)*
- **`[PASS]`** 11. Threshold selected from OOF predictions only — *thr*=0.7350 (Rec>=0.95:True)*
- **`[PASS]`** 12. Official test accessed only after freezing & saving — *freeze=2026-12-25T20:39:26.727024+00:00 <= eval=2026-12-25T20:39:26.946505+00:00*
- **`[PASS]`** 13. Deployment bundle reloads & reproduces predictions — *max reload=0.000e+00, max repeat=0.000e+00*
- **`[PASS]`** 14. Previous project artifacts & raw files unchanged — *17/17 SHA-256 unchanged*
- **`[WARNING]`** 15. OOF threshold transfer calibration note — *Threshold chosen on 4/5-fold (~567 eng) models and transferred to 709-eng final refit; minor calibration shift possible*

## 5. Limitations
- The OOF threshold was selected on `4/5`-fold models (`~567` engines) and transferred to the final `709`-engine model; minor calibration differences are possible.
- Strong performance on `FD001–FD004` does **not** guarantee generalisation to turbofan engines or industrial assets outside NASA C-MAPSS operating conditions and fault modes.
- `freeze_timestamp_utc = 2026-12-25T20:39:26.727024+00:00` | `test_eval_timestamp_utc = 2026-12-25T20:39:26.946505+00:00`
- `max_causal_diff = 0.000e+00` | `max_reload_diff = 0.000e+00` | `max_repeat_diff = 0.000e+00`

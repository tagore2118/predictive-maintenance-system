# NASA C-MAPSS FD004 — Classification Verification Report

- **Overall Status:** **PASS** (`24/24` passed, `0` failed)
- **Branch A Winner:** `Logistic Regression` | `thr*=0.6450` | params=`{"C": 10.0}` | Val PR-AUC=`0.93326`, F1=`0.8810`, Rec=`0.9503`
- **Branch B Winner:** `XGBoost` | `thr*=0.6200` | params=`{"n_estimators": 200, "max_depth": 4, "learning_rate": 0.1, "subsample": 0.8, "colsample_bytree": 0.8}` | Val PR-AUC=`0.96449`, F1=`0.9090`, Rec=`0.9503`
- **Final Selected Model:** **`Branch_B — XGBoost`** | frozen threshold: **`0.6200`** (`max F1 s.t. Recall >= 0.95`)
- **Final Bundle SHA-256:** `51b9b561b5ab978267d1dc75aa0549f7de2613292867dfb7169f35548e61d29a`

## Official FD004 Test Results (Frozen Winners & Thresholds)
- **Branch_A (Logistic Regression) — cycle_level (41,214 samples, 864 pos):** Acc=`0.9879`, Prec=`0.6676`, Rec=`0.8438`, F1=`0.7454`, ROC-AUC=`0.9946`, PR-AUC=`0.7408`, BalAcc=`0.9174`, CM=`TN=39987, FP=363, FN=135, TP=729`
- **Branch_A (Logistic Regression) — final_cycle (248 samples, 53 pos):** Acc=`0.9355`, Prec=`0.8033`, Rec=`0.9245`, F1=`0.8596`, ROC-AUC=`0.9891`, PR-AUC=`0.9633`, BalAcc=`0.9315`, CM=`TN=183, FP=12, FN=4, TP=49`
- **Branch_B (XGBoost) — cycle_level (41,214 samples, 864 pos):** Acc=`0.9928`, Prec=`0.7954`, Rec=`0.8866`, F1=`0.8385`, ROC-AUC=`0.9977`, PR-AUC=`0.8845`, BalAcc=`0.9408`, CM=`TN=40153, FP=197, FN=98, TP=766`
- **Branch_B (XGBoost) — final_cycle (248 samples, 53 pos):** Acc=`0.9556`, Prec=`0.8621`, Rec=`0.9434`, F1=`0.9009`, ROC-AUC=`0.9943`, PR-AUC=`0.9812`, BalAcc=`0.9512`, CM=`TN=187, FP=8, FN=3, TP=50`

## Verification Checklist (24/24)

- **`[PASS]`** 1. Correct preprocessing artifacts loaded — *50 preprocessing+raw files verified; prep overall_status=PASS*
- **`[PASS]`** 2. Correct Branch A feature schema — *82 features exact match & order*
- **`[PASS]`** 3. Correct Branch B feature schema — *82 features exact match & order*
- **`[PASS]`** 4. Same train/validation engine split — *199 train / 50 val identical across A & B*
- **`[PASS]`** 5. No engine overlap — *intersection size = 0*
- **`[PASS]`** 6. No target leakage — *0 unit/RUL/target cols in features*
- **`[PASS]`** 7. No future-cycle leakage — *Verified in FD004 preprocessing Check 18 (diff_A=0.0, diff_B=0.0)*
- **`[PASS]`** 8. No preprocessing refitting — *Preprocessing artifacts loaded read-only; raw SHA-256 unchanged*
- **`[PASS]`** 9. Correct GroupKFold engine grouping — *GroupKFold(3) grouped by unit*
- **`[PASS]`** 10. No CV group leakage — *0 engine overlap in every fold*
- **`[PASS]`** 11. Correct class imbalance handling — *balanced class_weight (LR/RF), balanced sample_weight (GB), scale_pos_weight (XGB)*
- **`[PASS]`** 12. Correct hyperparameter tuning — *36 CV configs evaluated (exact same grid A & B)*
- **`[PASS]`** 13. Threshold selected using validation only — *Frozen before test eval; A thr*=0.6450 (Rec>=0.95:True), B thr*=0.6200 (Rec>=0.95:True)*
- **`[PASS]`** 14. Correct final model selection — *Objective winner: Branch_B XGBoost*
- **`[PASS]`** 15. Official test evaluated only after freezing — *freeze=2026-12-25T16:26:54.920791+00:00 <= eval=2026-12-25T16:27:01.976490+00:00*
- **`[PASS]`** 16. Correct cycle-level evaluation — *41,214 official test cycles scored*
- **`[PASS]`** 17. Correct final-cycle evaluation — *248 official test final cycles scored*
- **`[PASS]`** 18. Correct official RUL alignment — *Exact match vs RUL_FD004.txt (248/248)*
- **`[PASS]`** 19. Correct metric calculations — *Independent recomputation max diff = 1.110e-16*
- **`[PASS]`** 20. Deterministic reproducibility — *RANDOM_STATE=42; repeat inference diff = 0.000e+00*
- **`[PASS]`** 21. Model reload consistency — *Branch_A f64 diff=1.110e-16; Branch_B (XGB float32) f32 diff=0.0, CSV f64 round-trip diff=2.980e-08*
- **`[PASS]`** 22. Saved feature schema consistency — *82-feature order identical across JSON & all 3 winner bundles*
- **`[PASS]`** 23. Original preprocessing artifacts unchanged — *All 4 raw FD004 SHA-256 hashes match preprocessing_config.json exactly*
- **`[PASS]`** 24. All generated artifacts exist and reload correctly — *11 joblib files reloaded cleanly*

## Audit Diagnostics
- `max_metric_diff = 1.110e-16` | `repro_diff = 0.000e+00` | `reload_diffs = {'Branch_A': 1.1102230246251565e-16, 'Branch_B': 2.9800415024539006e-08}`
- `freeze_timestamp_utc = 2026-12-25T16:26:54.920791+00:00` | `test_eval_timestamp_utc = 2026-12-25T16:27:01.976490+00:00`
- **No causal claims** are made for permutation importance; operating-regime error analysis uses frozen `operating_setting_scaler.joblib` and `operating_regime_kmeans.joblib` read-only.

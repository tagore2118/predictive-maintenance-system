# FD001 Anomaly Detection — Cross-Dataset Verification Report

- **Overall Status:** **PASS** (`12/12` passed, `0` failed)
- **Source Model Bundle:** `Isolation Forest` (`SHA-256: 2d482db8c40b65b2c33dbda042dcbf4252f24f6b073fe81cf98d9dece650c8b4`)
- **Frozen Thresholds:** `val_opt_f1=0.6500`, `train_p99=0.5277`
- **Best Cross-Dataset:** `FD003` | **Worst Cross-Dataset:** `FD004`

## Verification Checks (12/12)
- `[PASS]` 1. Original FD001 model bundle SHA-256 unchanged
- `[PASS]` 2. Original FD001 preprocessing artifacts unchanged (SHA-256)
- `[PASS]` 3. Zero model retraining or scaler refitting occurred
- `[PASS]` 4. Original FD001 frozen thresholds unchanged (0.6500 / 0.5277)
- `[PASS]` 5. Exact 28-feature schema preserved across all datasets
- `[PASS]` 6. Feature order matches source model on FD002/FD003/FD004
- `[PASS]` 7. Zero target/RUL/unit/time_cycles leakage in model inputs
- `[PASS]` 8. Zero future-cycle leakage (causal rolling truncation diff == 0)
- `[PASS]` 9. Official RUL alignment verified (FD002=259, FD003=100, FD004=248)
- `[PASS]` 10. Independent metric recomputation matches (diff < 1e-12)
- `[PASS]` 11. Repeated predictions deterministic across all destinations (diff == 0.0)
- `[PASS]` 12. Raw NASA files unchanged & all destination datasets evaluated independently

- `repro_pipe_diff=1.776e-15` | `causal_diff=0.000e+00` | `metric_diff=0.000e+00` | `repro_diff=0.000e+00`

## Cross-Dataset Results Table (Frozen FD001 Thresholds)
- **FD001 (Val, Source) | Cycle-level | `val_opt_f1`:** PR-AUC=`0.9426`, ROC-AUC=`0.9890`, Prec=`0.8036`, Rec=`0.9306`, F1=`0.8625`, Neg-FAR=`4.09%`, CM=`TN=3309, FP=141, FN=43, TP=577`
- **FD001 (Val, Source) | Cycle-level | `train_p99`:** PR-AUC=`0.9426`, ROC-AUC=`0.9890`, Prec=`0.4321`, Rec=`1.0000`, F1=`0.6034`, Neg-FAR=`23.62%`, CM=`TN=2635, FP=815, FN=0, TP=620`
- **FD001 (Test, Source) | Cycle-level | `val_opt_f1`:** PR-AUC=`0.7517`, ROC-AUC=`0.9884`, Prec=`0.6208`, Rec=`0.7199`, F1=`0.6667`, Neg-FAR=`1.14%`, CM=`TN=12618, FP=146, FN=93, TP=239`
- **FD001 (Test, Source) | Final-cycle | `val_opt_f1`:** PR-AUC=`0.9425`, ROC-AUC=`0.9781`, Prec=`0.9000`, Rec=`0.7200`, F1=`0.8000`, Neg-FAR=`2.67%`, CM=`TN=73, FP=2, FN=7, TP=18`
- **FD001 (Test, Source) | Cycle-level | `train_p99`:** PR-AUC=`0.7517`, ROC-AUC=`0.9884`, Prec=`0.2172`, Rec=`0.9910`, F1=`0.3563`, Neg-FAR=`9.29%`, CM=`TN=11578, FP=1186, FN=3, TP=329`
- **FD001 (Test, Source) | Final-cycle | `train_p99`:** PR-AUC=`0.9425`, ROC-AUC=`0.9781`, Prec=`0.5952`, Rec=`1.0000`, F1=`0.7463`, Neg-FAR=`22.67%`, CM=`TN=58, FP=17, FN=0, TP=25`
- **FD002 (Cross-Dataset) | Cycle-level | `val_opt_f1`:** PR-AUC=`0.0913`, ROC-AUC=`0.6621`, Prec=`0.0361`, Rec=`0.9982`, F1=`0.0696`, Neg-FAR=`88.10%`, CM=`TN=3915, FP=28989, FN=2, TP=1085`
- **FD002 (Cross-Dataset) | Final-cycle | `val_opt_f1`:** PR-AUC=`0.3925`, ROC-AUC=`0.6884`, Prec=`0.2531`, Rec=`1.0000`, F1=`0.4040`, Neg-FAR=`90.91%`, CM=`TN=18, FP=180, FN=0, TP=61`
- **FD002 (Cross-Dataset) | Cycle-level | `train_p99`:** PR-AUC=`0.0913`, ROC-AUC=`0.6621`, Prec=`0.0320`, Rec=`1.0000`, F1=`0.0621`, Neg-FAR=`99.85%`, CM=`TN=50, FP=32854, FN=0, TP=1087`
- **FD002 (Cross-Dataset) | Final-cycle | `train_p99`:** PR-AUC=`0.3925`, ROC-AUC=`0.6884`, Prec=`0.2355`, Rec=`1.0000`, F1=`0.3812`, Neg-FAR=`100.00%`, CM=`TN=0, FP=198, FN=0, TP=61`
- **FD003 (Cross-Dataset) | Cycle-level | `val_opt_f1`:** PR-AUC=`0.7229`, ROC-AUC=`0.9835`, Prec=`0.3853`, Rec=`0.8660`, F1=`0.5333`, Neg-FAR=`2.47%`, CM=`TN=15903, FP=402, FN=39, TP=252`
- **FD003 (Cross-Dataset) | Final-cycle | `val_opt_f1`:** PR-AUC=`0.9341`, ROC-AUC=`0.9812`, Prec=`0.8261`, Rec=`0.9500`, F1=`0.8837`, Neg-FAR=`5.00%`, CM=`TN=76, FP=4, FN=1, TP=19`
- **FD003 (Cross-Dataset) | Cycle-level | `train_p99`:** PR-AUC=`0.7229`, ROC-AUC=`0.9835`, Prec=`0.0414`, Rec=`1.0000`, F1=`0.0795`, Neg-FAR=`41.31%`, CM=`TN=9569, FP=6736, FN=0, TP=291`
- **FD003 (Cross-Dataset) | Final-cycle | `train_p99`:** PR-AUC=`0.9341`, ROC-AUC=`0.9812`, Prec=`0.3333`, Rec=`1.0000`, F1=`0.5000`, Neg-FAR=`50.00%`, CM=`TN=40, FP=40, FN=0, TP=20`
- **FD004 (Cross-Dataset) | Cycle-level | `val_opt_f1`:** PR-AUC=`0.0559`, ROC-AUC=`0.6846`, Prec=`0.0227`, Rec=`1.0000`, F1=`0.0444`, Neg-FAR=`92.12%`, CM=`TN=3180, FP=37170, FN=0, TP=864`
- **FD004 (Cross-Dataset) | Final-cycle | `val_opt_f1`:** PR-AUC=`0.3538`, ROC-AUC=`0.6764`, Prec=`0.2218`, Rec=`1.0000`, F1=`0.3630`, Neg-FAR=`95.38%`, CM=`TN=9, FP=186, FN=0, TP=53`
- **FD004 (Cross-Dataset) | Cycle-level | `train_p99`:** PR-AUC=`0.0559`, ROC-AUC=`0.6846`, Prec=`0.0210`, Rec=`1.0000`, F1=`0.0411`, Neg-FAR=`99.93%`, CM=`TN=30, FP=40320, FN=0, TP=864`
- **FD004 (Cross-Dataset) | Final-cycle | `train_p99`:** PR-AUC=`0.3538`, ROC-AUC=`0.6764`, Prec=`0.2137`, Rec=`1.0000`, F1=`0.3522`, Neg-FAR=`100.00%`, CM=`TN=0, FP=195, FN=0, TP=53`

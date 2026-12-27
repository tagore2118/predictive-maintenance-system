# FD002 Classification — Independent Verification Report

- **Overall Status:** **PASS** (`14/14` passed, `0` failed)
- **Branch A Best Model:** `Logistic Regression (Tuned)` (threshold `0.50`)
- **Branch B Best Model:** `Logistic Regression` (threshold `0.68`)
- **Final Selected Pipeline:** **`Branch B` | `Logistic Regression`** (threshold `0.68`)
- **Final Model SHA-256:** `e2c82939f89fe0b913dbf4db90ea03ca3d3f199fcdd85de79700130cb32770ae`

## Validation Metrics (52 Unseen Engines, Selected Threshold)
- Accuracy=`0.9801`, Precision=`0.9215`, Recall=`0.9541`, F1=`0.9375`, ROC-AUC=`0.9979`, PR-AUC=`0.9897`, BalAcc=`0.9695`
- Confusion Matrix: `TN=8552, FP=131, FN=74, TP=1538`

## Official FD002 Test Metrics (Frozen Model & Threshold)
- **Final-cycle-per-engine (259 engines, 61 pos):** Acc=`0.9884`, Prec=`0.9531`, Rec=`1.0000`, F1=`0.9760`, ROC-AUC=`0.9993`, PR-AUC=`0.9979`, BalAcc=`0.9924` (`TN=195, FP=3, FN=0, TP=61`)
- **Cycle-level (33,991 rows, 1,087 pos):** Acc=`0.9913`, Prec=`0.8339`, Rec=`0.9098`, F1=`0.8702`, ROC-AUC=`0.9983`, PR-AUC=`0.9583`, BalAcc=`0.9519` (`TN=32707, FP=197, FN=98, TP=989`)

## Verification Checks
- `[PASS]` Correct train/val row counts (43,464 / 10,295)
- `[PASS]` Exact 72 features & order in both branches
- `[PASS]` Zero NaN/Inf in train/val/test probabilities
- `[PASS]` Zero target/RUL/unit/excluded columns in X
- `[PASS]` Zero engine overlap between 208 train and 52 val engines
- `[PASS]` GroupKFold(3) used for CV tuning (no engine split across folds)
- `[PASS]` Preprocessing pipelines fitted strictly on training data
- `[PASS]` Branch B reused pre-fitted regime artifacts unchanged (SHA-256)
- `[PASS]` Official test set untouched during training, tuning & threshold selection
- `[PASS]` Independent validation metric recomputation matches (diff < 1e-12)
- `[PASS]` Repeated prediction reproducibility (max |diff| == 0.0)
- `[PASS]` Reloaded saved pipeline matches live predictions (diff < 1e-12)
- `[PASS]` Saved model files exist & non-empty
- `[PASS]` Official test labels match independent raw NASA derivation
- Independent metric max `|diff|` = `0.000e+00`
- Reproducibility max `|diff|` = `0.000e+00`
- Reloaded pipeline max `|diff|` = `0.000e+00`

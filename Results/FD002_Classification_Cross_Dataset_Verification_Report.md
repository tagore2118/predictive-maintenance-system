# FD002 Classification (Branch B) — Cross-Dataset Verification Report

- **Overall Status:** **PASS** (`10/10` passed, `0` failed)
- **Source Model:** FD002 Branch B `Logistic Regression` (`class_weight='balanced'`, `SHA-256: e2c82939f89fe0b913dbf4db90ea03ca3d3f199fcdd85de79700130cb32770ae`)
- **Frozen Threshold:** `0.675`
- **FD002 Branch B Reproduction Diff:** `1.137e-13` | **Causal Truncation Diff:** `0.000e+00`
- **Metric Recomputation Diff:** `0.000e+00` | **Determinism Diff:** `0.000e+00`
- **Best Target Generalisation (Final-cycle):** **`FD001`** | **Worst:** **`FD003`**

## Consolidated Comparison Table

| Dataset | Evaluation Protocol | Accuracy | Precision | Recall | F1 | ROC-AUC | PR-AUC | Balanced Accuracy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| FD002 (Source) | Cycle-level | 0.9913 | 0.8339 | 0.9098 | 0.8702 | 0.9983 | 0.9583 | 0.9519 |
| FD002 (Source) | Final-cycle | 0.9884 | 0.9531 | 1.0000 | 0.9760 | 0.9993 | 0.9979 | 0.9924 |
| FD001 (Target) | Cycle-level | 0.9888 | 0.7208 | 0.9096 | 0.8043 | 0.9976 | 0.9241 | 0.9502 |
| FD001 (Target) | Final-cycle | 0.9900 | 1.0000 | 0.9600 | 0.9796 | 0.9995 | 0.9985 | 0.9800 |
| FD003 (Target) | Cycle-level | 0.9823 | 0.4936 | 0.2646 | 0.3445 | 0.4064 | 0.2306 | 0.6299 |
| FD003 (Target) | Final-cycle | 0.8600 | 0.8750 | 0.3500 | 0.5000 | 0.4725 | 0.4634 | 0.6687 |
| FD004 (Target) | Cycle-level | 0.9886 | 0.8254 | 0.5799 | 0.6812 | 0.7353 | 0.5899 | 0.7886 |
| FD004 (Target) | Final-cycle | 0.9073 | 0.9167 | 0.6226 | 0.7416 | 0.7562 | 0.7339 | 0.8036 |

## Verification Checklist (10/10)

- **`[PASS]`** 1. Loaded model is original FD002 Branch B Logistic Regression
- **`[PASS]`** 2. Model artifact SHA-256 matches original saved artifact
- **`[PASS]`** 3. Frozen decision threshold is exactly 0.675
- **`[PASS]`** 4. Exact 72-feature count, names & ordering match source
- **`[PASS]`** 5. Zero target dataset fitting or refitting occurred
- **`[PASS]`** 6. No target labels used to modify predictions or threshold
- **`[PASS]`** 7. Official RUL alignment verified for every engine (FD001=100, FD003=100, FD004=248)
- **`[PASS]`** 8. Independent classification metric recomputation matches (diff < 1e-12)
- **`[PASS]`** 9. Deterministic predictions verified across all target datasets (diff == 0.0)
- **`[PASS]`** 10. Original FD002 artifacts & raw NASA files unchanged (SHA-256)

## Observations vs Hypotheses
- **Observation:** Operating-condition-aware normalization mapped FD001 and FD003 sea-level flights cleanly onto FD002's sea-level cluster with low centroid distance (see `target_dataset_inspection.csv`).
- **Observation:** Cycle-level metrics show lower precision/F1 than final-cycle metrics on every dataset due to severe class imbalance (`1.75%–3.20%` positive rows vs `20%–25%` positive engines at final cycle).
- **Hypothesis (not proven causally here):** Differences on FD003 and FD004 likely reflect the unseen Fan degradation fault mode, which alters sensor drift relationships relative to FD002's HPC-only training distribution.

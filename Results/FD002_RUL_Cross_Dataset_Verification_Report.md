# FD002 RUL Prediction (Branch B) — Cross-Dataset Verification Report

- **Overall Status:** **PASS** (`15/15` passed, `0` failed)
- **Source Model:** FD002 **Branch B** `XGBoost (Tuned)` (`RUL_capped=125`, `SHA-256: b239a771ec26c29d0268f4591a18f66a887fd2648c472ba4069faafe1a2620bc`)
- **Best Target (Final-cycle):** **`FD001`** | **Worst:** **`FD003`**
- **Schema Note:** Exact original 72-feature FD002 Branch B schema preserved (includes `time_cycles` as feature #1; `unit`, `RUL`, `RUL_capped` excluded).
- **Diffs:** `repro_bb_diff=1.137e-13` | `causal_diff=0.000e+00` | `err_reg_diff=0.000e+00` | `err_nasa_diff=0.000e+00` | `repro_diff=0.000e+00`

## Cycle-Level Results (Primary Raw Predictions vs `RUL_capped=125`)

| Dataset | RMSE | MAE | R² | NASA Score |
|---|---:|---:|---:|---:|
| FD002 (Source Ref) | 9.9965 | 6.5955 | 0.8797 | 51,522.07 |
| FD001 | 9.7968 | 6.2516 | 0.8738 | 19,467.05 |
| FD003 | 14.7223 | 9.4912 | 0.6486 | 104,098.76 |
| FD004 | 14.0898 | 9.0682 | 0.6938 | 262,548.71 |

## Final-Cycle-Per-Engine Results (Primary Raw Predictions vs `RUL_capped=125`)

| Dataset | RMSE | MAE | R² | NASA Score |
|---|---:|---:|---:|---:|
| FD002 (Source Ref) | 11.1249 | 7.5615 | 0.9329 | 624.77 |
| FD001 | 11.8514 | 8.6406 | 0.9125 | 250.62 |
| FD003 | 22.3039 | 17.4383 | 0.6757 | 1,478.32 |
| FD004 | 20.8732 | 14.6723 | 0.7642 | 3,887.99 |

## Verification Checklist (15/15)

- **`[PASS]`** 1. Original selected FD002 Branch B XGBoost loaded
- **`[PASS]`** 2. Model SHA-256 matches original saved artifact
- **`[PASS]`** 3. Exact 72-feature schema & ordering preserved (incl. time_cycles per source)
- **`[PASS]`** 4. Original target transformation & RUL_cap=125 preserved
- **`[PASS]`** 5. Zero target dataset fitting or refitting occurred
- **`[PASS]`** 6. Zero retraining or hyperparameter tuning occurred
- **`[PASS]`** 7. Zero target RUL labels or unit IDs used as model inputs
- **`[PASS]`** 8. Official RUL alignment verified (FD001=100, FD003=100, FD004=248)
- **`[PASS]`** 9. Causal feature generation verified
- **`[PASS]`** 10. Zero future-cycle leakage (half-life truncation diff == 0.0)
- **`[PASS]`** 11. Independent RMSE, MAE & R² calculations match (diff < 1e-10)
- **`[PASS]`** 12. Independent NASA scoring recomputation matches (diff < 1e-8)
- **`[PASS]`** 13. Predictions are deterministic across all targets (diff == 0.0)
- **`[PASS]`** 14. Original FD002 artifacts & raw NASA files unchanged (SHA-256)
- **`[PASS]`** 15. FD002 source Branch B feature reproduction matches saved (diff < 1e-11)

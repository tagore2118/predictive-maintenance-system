# NASA C-MAPSS FD004 — Preprocessing Verification Report

- **Overall Status:** **PASS** (`27/27` passed, `0` failed)
- **Raw Data:** `train_FD004.txt` `(61,249, 26)` (`249` eng, life `128–543`) | `test_FD004.txt` `(41,214, 26)` (`248` eng, obs `19–486`) | `RUL_FD004.txt` (`248` values, `[6, 195]`)
- **Split:** `GroupShuffleSplit(test_size=0.2, random_state=42)` → **`199` train engines (`49,294` rows)** / **`50` val engines (`11,955` rows)** / **`248` official test engines (`41,214` rows)**
- **Operating Regimes:** `6` regimes (`StandardScaler + KMeans(n_clusters=6, n_init=20, random_state=42)`, train only, `min ARI = 1.000000`, max centroid dist `train=0.00486, test=0.00486`)
- **Retained Sensors (`16` — identical in Branch A & B):** `['s2', 's3', 's4', 's6', 's7', 's8', 's9', 's10', 's11', 's12', 's13', 's14', 's15', 's17', 's20', 's21']` (retains `s6` and `s10`!)
- **Excluded Sensors (`5`):** `['s1', 's5', 's16', 's18', 's19']` (`s1, s5, s18, s19` constant in all 6 regimes; `s16` constant in at least one regime)
- **Feature Counts (both branches):** Classification = **`82`** | RUL = **`82`** | Anomaly = **`32`** (`5,970` healthy-ref rows = experimental assumption)

## Operating-Regime Distribution

| Regime | Train Count (%) | Val Count (%) | Test Count (%) |
|---:|---:|---:|---:|
| 0 | 7375 (14.96%) | 1787 (14.95%) | 6232 (15.12%) |
| 1 | 7447 (15.11%) | 1791 (14.98%) | 6054 (14.69%) |
| 2 | 7371 (14.95%) | 1768 (14.79%) | 6107 (14.82%) |
| 3 | 7307 (14.82%) | 1784 (14.92%) | 6254 (15.17%) |
| 4 | 7385 (14.98%) | 1839 (15.38%) | 6185 (15.01%) |
| 5 | 12409 (25.17%) | 2986 (24.98%) | 10382 (25.19%) |

## Verification Checklist (27/27)

- **`[PASS]`** 1. Correct raw data loading — *train=61249x26, test=41214x26, RUL=248*
- **`[PASS]`** 2. Correct column names — *26 NASA columns: unit, time_cycles, setting_1..3, s1..s21*
- **`[PASS]`** 3. No missing values — *train=0, test=0, RUL=0*
- **`[PASS]`** 4. No duplicate rows — *train=0, test=0*
- **`[PASS]`** 5. No duplicate engine-cycle pairs — *train=0, test=0*
- **`[PASS]`** 6. Correct engine-wise split — *GroupShuffleSplit(0.2, 42): 199 train / 50 val engines*
- **`[PASS]`** 7. No train-validation engine overlap — *intersection size = 0*
- **`[PASS]`** 8. No preprocessing leakage — *All scalers & KMeans fitted strictly on 199 train engines*
- **`[PASS]`** 9. Correct sensor selection — *16 retained (incl. s6, s10), 5 excluded (s1, s5, s16, s18, s19)*
- **`[PASS]`** 10. Same sensor list across both branches — *Exact same 16 FD004 sensors in Branch A & B*
- **`[PASS]`** 11. Branch A contains raw sensor features — *Exact match to raw sensor readings (diff == 0.0)*
- **`[PASS]`** 12. Branch B contains regime-aware normalised features — *max |B-A|=9188.60; physical hpc_temp_rise diff=0.0e+00*
- **`[PASS]`** 13. Correct operating-regime assignment — *All 6 regimes covered; ARI min=1.000000; max dist=0.00486*
- **`[PASS]`** 14. No validation/test fitting — *feat_pipe n=49,294; anom_pipe n=5,970*
- **`[PASS]`** 15. Correct feature dimensions — *Cls/RUL=82, Anomaly=32, zero NaN/Inf*
- **`[PASS]`** 16. Correct feature ordering — *Fixed, zero duplicates, identical across train/val/test*
- **`[PASS]`** 17. No target leakage — *Zero unit/RUL/target columns in any schema*
- **`[PASS]`** 18. No future-cycle leakage — *A=0.0e+00, B=0.0e+00*
- **`[PASS]`** 19. Causal truncation verification — *Half-life truncation passed across all 199 train engines*
- **`[PASS]`** 20. Correct classification labels — *Exactly 31 positive cycles per complete train/val engine*
- **`[PASS]`** 21. Correct RUL calculation — *max_cycle - time_cycles verified step -1*
- **`[PASS]`** 22. Correct capped RUL — *min(RUL, 125) verified across train/val/test*
- **`[PASS]`** 23. Correct official test RUL alignment — *248 test final-cycle RULs match RUL_FD004.txt exactly*
- **`[PASS]`** 24. Anomaly feature preparation — *32 features, 5,970 healthy-ref rows (199 train × 1..30)*
- **`[PASS]`** 25. Original raw files unchanged — *SHA-256 verified on all 4 FD004 raw files: True*
- **`[PASS]`** 26. Deterministic reproducibility — *RANDOM_STATE=42 fixed; KMeans ARI=1.000000*
- **`[PASS]`** 27. All saved artifacts exist and can be reloaded — *All 6 joblib pipelines/models reloaded cleanly*

## Important Notes
- **Healthy-reference assumption:** The first `30` cycles of the `199` training engines (`5,970` rows) are an experimental assumption, NOT certified NASA healthy ground truth.
- **Physical `hpc_temp_rise`:** Computed as raw `s3 - s2` BEFORE operating-condition normalisation, verified byte-for-byte identical in Branch A and Branch B (`diff = 0.0`).
- **Zero ML training performed:** This notebook performs preprocessing and verification only.

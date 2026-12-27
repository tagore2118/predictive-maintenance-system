# NASA C-MAPSS FD003 — Preprocessing Verification Report

- **Overall Status:** **PASS** (`18/18` passed, `0` failed)
- **Raw Dimensions:** `train_FD003.txt` `(24,720, 26)` (`100` eng) | `test_FD003.txt` `(16,596, 26)` (`100` eng) | `RUL_FD003.txt` (`100` values, `[6, 145]`)
- **Split:** `GroupShuffleSplit(test_size=0.2, random_state=42)` → `80` train engines (`20,012` rows) / `20` val engines (`4,708` rows)
- **Retained Sensors (`16`):** `['s2', 's3', 's4', 's6', 's7', 's8', 's9', 's10', 's11', 's12', 's13', 's14', 's15', 's17', 's20', 's21']` (**FD003-specific:** retains `s6` and `s10` due to 2 fault modes!)
- **Excluded Sensors (`5`):** `['s1', 's5', 's16', 's18', 's19']` (constant zero-variance on training set)
- **Model Features:** **`82`** | **Anomaly Features:** **`32`** (`2,400` healthy-reference rows, experimental assumption)
- **Causal Truncation Diff:** `0.000e+00`

## Verification Checklist (18/18)

- **`[PASS]`** 1. Correct FD003 files loaded (train=24720x26, test=16596x26, RUL=100)
- **`[PASS]`** 2. Expected 26 raw columns & integer ID/cycle dtypes
- **`[PASS]`** 3. Zero missing values in train & test
- **`[PASS]`** 4. Zero duplicate rows in train & test
- **`[PASS]`** 5. Zero duplicate (unit, time_cycles) pairs
- **`[PASS]`** 6. Sensor selection computed strictly on 80 FD003 training engines
- **`[PASS]`** 7. Engine-wise train/val separation (80 / 20, zero overlap)
- **`[PASS]`** 8. Reproducible GroupShuffleSplit(test_size=0.2, random_state=42)
- **`[PASS]`** 9. Rolling calculations engine-specific (unit-grouped, sorted)
- **`[PASS]`** 10. Zero future-cycle leakage (half-life truncation diff < 1e-12)
- **`[PASS]`** 11. Consistent feature names & order across train/val/test
- **`[PASS]`** 12. Classification targets correctly generated (RUL <= 30)
- **`[PASS]`** 13. Anomaly healthy-reference exact (2,400 rows, 80 train engines x 1..30)
- **`[PASS]`** 14. RUL calculations independently verified (train & official test)
- **`[PASS]`** 15. RUL cap=125 correctly applied
- **`[PASS]`** 16. Zero target or unit leakage in feature matrices
- **`[PASS]`** 17. Official test set untouched by scalers & sensor selection
- **`[PASS]`** 18. All original raw NASA files unchanged (SHA-256)

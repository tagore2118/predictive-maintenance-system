# FD002 Preprocessing — Independent Verification Report

- **Overall Status:** **PASS** (`25/25` passed, `0` failed)
- **Ready for Model Development (Branch A & Branch B):** **YES**
- **Models trained in this notebook:** None

## 1. Dataset Dimensions & Quality
- Raw train: `(53759, 26)` (`260` engines, lifetimes `128–378` cycles); engine-level split: **`208` train (`43,464` rows) / `52` val (`10,295` rows)**.
- Raw test: `(33991, 27)` (`259` engines, observed `21–367` cycles); `RUL_FD002.txt`: `259` values (`6–194` cycles).
- Missing values: `0`; duplicate `(unit, time_cycles)` keys: `0`; continuous cycles starting at `1`.
- Retained sensors (`14`): s2, s3, s4, s7, s8, s9, s11, s12, s13, s14, s15, s17, s20, s21 (variable in all 6 regimes on both train and test).
- Excluded sensors (`7`): s1, s5, s6, s10, s16, s18, s19 (constant/near-constant in ≥1 regime; documented).

## 2. Operating-Condition Verification
- `StandardScaler + KMeans(n_clusters=6, n_init=20, random_state=42)` fitted strictly on the `208` training engines (`n_samples_seen_=43464`).
- Reproducibility ARI = `1.000000`; independent per-regime mean/std recomputation `max |diff| = 0.000e+00`.
- On unseen official test data, `s11` max `|r|` with operating settings drops from **`0.8001`** (Branch A raw) to **`0.0207`** (Branch B normalized).
- Cluster IDs `0–5` are arbitrary labels, not asserted as certified physical flight envelopes.

## 3. RUL, Feature Engineering & Critical `hpc_temp_rise` Check
- Train/val RUL (`max_cycle - cycle`) and official test RUL (`official_final_RUL + last_obs_cycle - cycle`) verified via keyed `one_to_one` merge on `(unit, time_cycles)` across all splits (both uncapped `RUL` and `RUL_capped = min(RUL, 125)`).
- **Critical physical `hpc_temp_rise = s3 - s2` check:** `Branch A vs Branch B max |diff| = 0.000e+00`, `vs raw physical s3 - s2 max |diff| = 1.137e-13` (**PASS**).
- Independent rolling mean/std/slope recalculation on Unit `1` (`s11`, Branch B): `max |diff| = 1.554e-15` (**PASS**).
- Causal half-life truncation: Branch A = `0.000e+00`, Branch B = `0.000e+00` (**PASS**).

## 4. Branch A vs Branch B Comparison & ML Task Preparation
- Both branches contain exact **`72` model features** in identical order (`unit` only as metadata; `0` target/RUL/excluded columns in `X`; `0` NaN/Inf).
- **Classification (`failure_within_30`):** train `6,448` / `43,464` (`14.84%`), val `1,612` / `10,295` (`15.66%`), test cycle-level `1,087` / `33,991` (`3.20%`), test final-cycle `61` / `259` (`23.55%`).
- **Anomaly detection:** `28` regime-normalized features (no `RUL`, labels, or `time_cycles`); healthy reference = first `30` cycles of `208` training engines (`6,240` rows — **experimental assumption, not NASA-certified anomaly labels**); evaluation labels kept separately.
- **RUL regression:** uncapped `RUL` and `RUL_capped` saved separately with `unit` and `time_cycles` for grouped CV.

## 5. Issues Found & Corrections Made
- **Critical bug caught & fixed:** Branch B's `hpc_temp_rise` was previously calculated from normalized `z_s3 - z_s2` instead of original physical sensor readings `s3 - s2`. Fixed by passing the raw unnormalized DataFrame (`raw_df`) into `engineer_causal_features()`, re-executed cleanly, and verified exact equality (`0.000e+00`) across all splits.

## 6. Complete PASS / FAIL Checklist
- `[PASS]` Raw train dimensions (53759 x 26) (expected: `(53759, 26)`, actual: `(53759, 26)`)
- `[PASS]` Raw test dimensions (33991 x 26) (expected: `(33991, 26)`, actual: `(33991, 26)`)
- `[PASS]` 26 exact column names assigned (expected: `26 NASA cols`, actual: `26 cols`)
- `[PASS]` Unique engines (train=260, test=259, RUL=259) (expected: `260/259/259`, actual: `260/259/259`)
- `[PASS]` Zero missing & duplicate records in raw FD002 (expected: `0 missing, 0 dup`, actual: `0 missing, 0 dup`)
- `[PASS]` All 14 retained sensors variable in all 6 regimes (train & test) (expected: `std > 0 everywhere`, actual: `train=True, test=True`)
- `[PASS]` All 7 excluded sensors constant/near-constant in ≥1 regime (test agrees) (expected: `consistent with train`, actual: `True`)
- `[PASS]` Operating-setting scaler fitted strictly on 208 train engines (expected: `43464`, actual: `43464`)
- `[PASS]` KMeans(6) reproducible & fitted strictly on 208 train engines (ARI=1.0) (expected: `ARI=1.0`, actual: `ARI=1.000000`)
- `[PASS]` Saved regime IDs match reloaded scaler+KMeans (train, val, test) (expected: `exact match`, actual: `exact match`)
- `[PASS]` Saved per-regime mean/std match independent recomputation on train split (expected: `<1e-12`, actual: `0.000e+00`)
- `[PASS]` Keyed RUL, RUL_capped(125) & failure_within_30 verified (train) (expected: `exact match`, actual: `exact match`)
- `[PASS]` Keyed RUL, RUL_capped(125) & failure_within_30 verified (val) (expected: `exact match`, actual: `exact match`)
- `[PASS]` Keyed RUL, RUL_capped(125) & failure_within_30 verified (test) (expected: `exact match`, actual: `exact match`)
- `[PASS]` Keyed RUL, RUL_capped(125) & failure_within_30 verified (test_last_cycle) (expected: `exact match`, actual: `exact match`)
- `[PASS]` CRITICAL: hpc_temp_rise = physical s3 - s2 identical in Branch A & B (all splits) (expected: `diff < 1e-12`, actual: `A vs B=0.000e+00, vs raw=1.137e-13`)
- `[PASS]` Independent rolling/slope recalculation on Branch B (Unit 1, s11) (expected: `<1e-10`, actual: `1.554e-15`)
- `[PASS]` Branch A & B exact 72 features, order, shapes, alignment & finite values (expected: `all splits match`, actual: `True`)
- `[PASS]` Zero target/RUL/unit/excluded cols in MODEL_FEATURES (expected: `0 forbidden`, actual: `0`)
- `[PASS]` Zero overlap between train (208) and val (52) engines (expected: `0 overlap`, actual: `0`)
- `[PASS]` Branch B removes operating-setting correlation on unseen test (s11) (expected: `raw>0.70, norm<0.05`, actual: `raw=0.8001, norm=0.0207`)
- `[PASS]` Anomaly features (28), healthy ref (6,240 rows) & separate eval labels verified (expected: `all valid`, actual: `True`)
- `[PASS]` Causal half-life truncation passed (Branch A & Branch B) (expected: `<1e-8`, actual: `A=0.000e+00, B=0.000e+00`)
- `[PASS]` FD001 saved model unchanged (SHA-256) (expected: `exact SHA-256 match`, actual: `True`)
- `[PASS]` All 13 original NASA raw files unchanged (SHA-256) (expected: `13/13 unchanged`, actual: `verified`)

## 7. Saved Report Locations
- Markdown: `C:\Users\tagor\ML\Predictive Maintenance System for Industrial Machinery\Results\Preprocessing_Verification\FD002\FD002_Preprocessing_Verification_Report.md`
- JSON: `C:\Users\tagor\ML\Predictive Maintenance System for Industrial Machinery\Results\Preprocessing_Verification\FD002\FD002_Preprocessing_Verification_Report.json`

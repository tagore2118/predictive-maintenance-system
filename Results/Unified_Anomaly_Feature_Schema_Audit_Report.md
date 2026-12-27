# NASA C-MAPSS — Unified Anomaly Detection Feature Schema Audit & Experimental Design Report

- **Overall Audit Status:** **`PASS WITH WARNING`** (`9` PASS, `3` WARNING, `0` FAIL / `12` total)
- **Stage:** **Audit & Design Only** — *zero new models or preprocessing objects fitted; zero official test evaluations executed.*
- **Audit Timestamp (UTC):** `2026-12-26T08:00:33.881935+00:00`
- **Companion Notebook:** `Notebooks/26_Unified_Anomaly_Feature_Schema_Audit.ipynb`

---

## 1. Verified Existing Anomaly Detection Configurations (`FD001–FD004`)

| Dataset | Algorithm | Branch | Feats | Pipeline | Healthy Ref (`eng × 30`) | `val_opt_f1` Thr | `train_p99` Thr | SHA-256 (prefix) |
|---|---|---|---:|---|---:|---:|---:|---|
| **FD001** | Isolation Forest | Raw (single condition) | 28 | `imputer -> scaler` | 80 × 30 = 2,400 | 0.6500 | 0.527682 | `2d482db8c40b…` |
| **FD002** | Isolation Forest | Branch_B (KMeans-6 regime z-score) | 28 | `scaler (NO imputer!)` | 208 × 30 = 6,240 | 0.5942 | 0.531709 | `4f6ea378deaa…` |
| **FD003** | Isolation Forest | Raw (single condition, 2 fault modes) | 32 | `imputer -> scaler` | 80 × 30 = 2,400 | 0.6246 | 0.584240 | `6d73505e1b8b…` |
| **FD004** | One-Class SVM | Branch_B (KMeans-6 regime z-score, 2 fault modes) | 32 | `imputer -> scaler -> clf` | 199 × 30 = 5,970 | 4.6860 | 0.000004 | `d6f02d655fc4…` |

> **Verified discrepancies discovered in saved artifacts:**
> - `FD001` uses `n_estimators=300` while `FD002` and `FD003` use `n_estimators=200`.
> - `FD002` uses `StandardScaler` **without** `SimpleImputer(median)`, whereas `FD001`, `FD003`, and `FD004` include `SimpleImputer(median)`.
> - All 4 configurations match the expected algorithm, feature count, and branch (`IF/28/raw`, `IF/28/Branch_B`, `IF/32/raw`, `OCSVM/32/Branch_B`).

---

## 2. Feature Schema Comparison Summary (`32` Union Features)

- **A. Common to all 4 datasets (`28` features, exact order matches `FD001` & `FD002`):**
  `14` sensors (`s2, s3, s4, s7, s8, s9, s11, s12, s13, s14, s15, s17, s20, s21`) + their `14` causal `_rmean10` rolling means (`window=10, min_periods=1`).
- **B. Present ONLY in `FD003` & `FD004` (`4` features):** `s6`, `s10`, `s6_rmean10`, `s10_rmean10`.
- **C. Mathematical definition equivalence:** The rolling-mean formula is identical across all 4 notebooks (`groupby(unit)[sensor].rolling(10, min_periods=1).mean()`, strictly causal). **Zero** anomaly pipelines include `rstd10`, `slope20`, `dbase`, `hpc_temp_rise`, or `time_cycles`.
- **D. Critical preprocessing difference:** In `FD001`/`FD003`, `rmean10` is computed on **raw** sensors. In `FD002`/`FD004` (`Branch B`), sensors are **first z-scored per KMeans(6) operating regime** (fitted on *full* training trajectories of `208`/`199` engines), **then** `rmean10` is computed on the z-scored sensors.

---

## 3. Common Sensor Compatibility (`train_FD001..4.txt` Only)

- **Defensible Common Core (`14` sensors):** `s2, s3, s4, s7, s8, s9, s11, s12, s13, s14, s15, s17, s20, s21` — continuous variation in all 4 datasets and all operating regimes.
- **Excluded — Always Constant (`5` sensors):** `s1, s5, s16, s18, s19`.
- **Excluded — Incompatible in `FD001` (`2` sensors):** `s10` (strictly constant in raw `FD001`, `nunique=1, std=0.0`; discrete step in `FD003` whose rare jumps get amplified by healthy-ref z-scoring) and `s6` (near-constant/discrete in `FD001`).
- **Consequence of excluding `s6` and `s10`:** Minor loss of two-fault-mode auxiliary signal in `FD003`/`FD004`, which can be tested later only as a separate optional ablation on multi-fault subsets — NOT in the unified cross-dataset core.

---

## 4. Healthy-Reference Analysis (`cycles 1..30`, Training Data Only)

| Dataset | All Train Eng | All Train HR Rows | Split Train Eng | Split Train HR Rows | Min Life | Median Life | Max Life | Life `<130` | Max `%` Life in HR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **FD001** | 100 | 3,000 | 80 | 2,400 | 128 | 199.0 | 362 | 1 | 23.4% |
| **FD002** | 260 | 7,800 | 208 | 6,240 | 128 | 199.0 | 378 | 2 | 23.4% |
| **FD003** | 100 | 3,000 | 80 | 2,400 | 145 | 220.5 | 525 | 0 | 20.7% |
| **FD004** | 249 | 7,470 | 199 | 5,970 | 128 | 234.0 | 543 | 1 | 23.4% |

- **Operating-regime coverage:** Using FD004's frozen `StandardScaler + KMeans(6)` read-only transform, every single regime has healthy-ref observations in both `FD002` and `FD004` (min cell = `1,061` rows). `FD001` and `FD003` map completely into the single sea-level regime (`regime=1`).
- **Cross-dataset domain shift within the sea-level regime:** Max absolute healthy-ref mean shift vs `FD001` = **`1.10` FD001 std units** — demonstrating subtle baseline differences between datasets even at identical nominal operating conditions (attributable to engine fleet variance and fault-mode mix).
- **Contamination risk:** In the shortest-lived training engines, `cycles 1..30` spans up to **`23.4%`** of total engine life (`min_life=128` cycles). Keep `cycles 1..30` frozen for fair comparability with existing baselines, and document it explicitly as an **experimental assumption** (not NASA-certified healthy truth).

---

## 5. Historical Validation Baselines (`IF` vs `LOF` vs `One-Class SVM`)

| Algorithm | Mean Val PR-AUC | Mean Val ROC-AUC | Mean Val F1 | Mean Val Prec | Mean Val Rec | Mean Proxy FAR (%) | Mean Fit (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Isolation Forest** | 0.8408 | 0.9740 | 0.7883 | 0.6929 | 0.9234 | 6.92% | 0.387 |
| **LOF (novelty=True)** | 0.8078 | 0.9644 | 0.7559 | 0.6620 | 0.8910 | 7.77% | 1.345 |
| **One-Class SVM** | 0.7811 | 0.9657 | 0.7627 | 0.6685 | 0.9033 | 7.75% | 0.060 |

- **Why Branch B is mandatory:** On `FD004` validation, raw `Branch A` collapses (`IF PR-AUC=0.2747, FAR=54.35%`; `OCSVM PR-AUC=0.4312, FAR=76.30%`; `LOF PR-AUC=0.7105, FAR=18.91%`), whereas `Branch B` dramatically lifts all three (`OCSVM 0.7825 / 8.06%`, `LOF 0.7789 / 8.74%`, `IF 0.7306 / 9.03%`).
- **Why all 3 candidates deserve testing (NOT just one):** `IF` led `FD001`, `FD002`, and `FD003` validation; `OCSVM` narrowly edged `LOF` and `IF` on `FD004` validation; `LOF (novelty=True)` was competitive across all four and achieved `30%` Category A early-warning rate on `FD004` val (vs `28%` OCSVM, `24%` IF).
- **Ensemble justification:** Defer any rank/z-score ensemble (e.g., `IF + OCSVM` or `IF + LOF`) until **after** single detectors are benchmarked on identical splits; keep it only if it beats the best single detector consistently on cross-dataset / GroupKFold CV without excessive complexity or latency.

---

## 6. Direct Answers to All 9 Design Questions

1. **Can we construct one common anomaly feature schema?** **Yes** — exact **`28` common features** (`14` common sensors + `14` causal `_rmean10`, `window=10, min_periods=1`), verified across all four datasets with identical mathematical formula.
2. **Which features should be retained?** Retain the **`28` common features** (`s2, s3, s4, s7, s8, s9, s11, s12, s13, s14, s15, s17, s20, s21` and their `_rmean10` causal rolling means). Exclude `s1, s5, s16, s18, s19` (always constant) and `s6, s10` (constant/discrete in `FD001`). Do not add `rstd10`/`slope20`/`dbase` in the primary common baseline (keep as a separate optional ablation).
3. **Should we use Branch A or Branch B?** **Strongly recommend `Branch B` (operating-condition-aware regime z-score normalisation before `rmean10`).** Raw `Branch A` fails catastrophically on multi-condition `FD002`/`FD004`. *Important methodological note:* Existing `Branch B` fitted regime z-score stats on full training trajectories (`208`/`199` engines). The unified experiment must fit `op_scaler`, `KMeans(6)`, and regime z-score stats **strictly on training engines inside every fold**, and explicitly compare *full-train-engine* vs *healthy-ref-only* regime normalisation (since healthy-ref-only removes even the theoretical label-free trajectory-end shift, while full-train-engine has lower variance).
4. **Which algorithms deserve consideration?** Benchmark all three core unsupervised families head-to-head on identical folds and features: **`Isolation Forest`**, **`One-Class SVM (RBF)`**, and **`Local Outlier Factor (novelty=True)`** (plus an optional simple score-normalised ensemble **only** if justified by CV gains). Standardise every pipeline with `SimpleImputer(median) + StandardScaler` fitted strictly on training healthy-ref rows.
5. **Pooled healthy reference vs separate regime-specific normality models?** **Recommend pooled `Branch B` normality model as PRIMARY** (regime z-scoring already puts all 6 regimes on a common `μ≈0, σ≈1` scale, yields `17,010–21,270` pooled healthy rows for stable density estimation, and guarantees a single calibrated score scale across regimes), and test **6 regime-specific detectors** only as a controlled secondary ablation (with careful per-regime calibration, checking sample sparsity per regime and cross-regime score comparability).
6. **How will thresholds be selected without test leakage?** Report **both** frozen threshold strategies, selected **exclusively before loading official test data**:
   - **Primary label-free (`train_p99`, plus `train_p995` diagnostic):** 99th percentile of out-of-fold or training healthy-reference anomaly scores — zero proxy labels used.
   - **Secondary proxy-guided (`val_opt_f1` / OOF `max F1 s.t. Recall >= 0.90`):** Selected strictly on held-out validation engines (Protocol A) or inner-fold held-out training engines (Protocol B).
7. **How will we evaluate early-warning usefulness?** Evaluate **separately** from cycle-level metrics using the project's **5 mutually exclusive first-alert categories** on every engine (`failure_cycle = last_observed_cycle + official_final_RUL`, `RUL_at_first_alert = failure_cycle - first_alert_cycle`): `A: Useful (10–30 cycles)`, `B: Premature (>30)`, `C: Late (0–9)`, `D: Post-fail (<0)`, `E: Never alerted` — plus Cat A lead-time mean/median and cycle-level proxy FAR (`RUL > 30`). Never count Category B as useful early warning!
8. **Recommended Evaluation Protocols:**
   - **Protocol A — Unified In-Domain Evaluation:** Combined `train_FD001..4.txt` engine-wise split (`567` train / `142` val engines, `GroupShuffleSplit(0.20, 42)` stratified by dataset ID so all 4 datasets are proportionally represented in both train and val!). Fit Branch B preprocessing, healthy-ref scaler, and detectors on the `567` training engines' healthy-ref rows (`17,010` rows). Select/freeze thresholds using **train healthy-ref (`train_p99`)** and **142 validation engines (`val_opt_f1`)**. Only **after freezing**, evaluate separately on `test_FD001..4.txt`.
   - **Protocol B — Leave-One-Dataset-Out (LODO) Generalisation:** 4 independent experiments; in each, fit ALL preprocessing (`op_scaler`, `KMeans(6)`, regime z-score stats), healthy-ref `SimpleImputer+StandardScaler`, detector, and thresholds strictly on the **3 source datasets** (completely excluding the 4th dataset!). Evaluate zero-shot on the excluded 4th dataset's validation/official test set. *(Key distinction: Protocol A measures unified multi-condition deployment performance when all operating/fault distributions are seen; Protocol B measures true unseen-dataset / unseen-fault-mode generalisation!)*
9. **Recommended Experimental Architecture:** Single unified `Branch B` pipeline → `28` common features (`14` sensors + `14` causal `_rmean10`) → `SimpleImputer(median) + StandardScaler` (healthy-ref only) → head-to-head comparison of `IF`, `LOF (novelty=True)`, and `OCSVM (RBF)` (plus `6-regime` ablation & optional ensemble ablation) → dual threshold freeze (`train_p99` & `OOF/val_opt_f1`) → separate reporting of cycle-level, final-cycle, proxy FAR, and Category A–E early-warning usefulness.

---

## 7. Scientific Limitations (Preserved Explicitly)

- **Unsupervised fitting:** Detectors are fitted using **zero** failure or RUL labels.
- **Proxy evaluation labels:** `RUL <= 30` is an engineered near-failure proxy, **not** certified anomaly ground truth.
- **Healthy-reference assumption:** The first `30` cycles per training engine are an experimental assumption, **not** NASA-certified healthy ground truth.
- **Proxy false positives ≠ real-world false alarms:** Flagged cycles at `RUL > 30` may reflect genuine incipient degradation prior to the arbitrary 30-cycle cutoff.
- **Anomaly ≠ imminent failure:** Detecting an unusual operating state does not automatically imply failure within 30 cycles; early-warning usefulness must be audited separately (Category A–E).

---

## 8. PASS / WARNING / FAIL Audit Checklist

- **`[PASS]`** 1. All 4 existing anomaly model bundles verified (SHA-256) — *4/4 SHA-256 match expected hashes*
- **`[PASS]`** 2. Zero official test files used for analysis, tuning, or fitting — *Only train_FD001..4.txt loaded; test/RUL files SHA-256 snapshotted only*
- **`[PASS]`** 3. Zero new preprocessing objects or detectors fitted — *Read-only audit; 0 .fit() calls executed*
- **`[PASS]`** 4. Common 28-feature schema mathematically verified — *Exact 28 features (14 common sensors + 14 causal rmean10, window=10, min_periods=1)*
- **`[PASS]`** 5. Extra 4 sensors (s6, s10, _rmean10) incompatibility documented — *s10 strictly constant in raw FD001; s6 near-constant/discrete in FD001*
- **`[WARNING]`** 6. Existing preprocessing pipeline discrepancy identified — *FD001/FD003 scale raw sensors (+imputer); FD002 omits imputer; FD002/FD004 regime-z-score uses full train trajectories (not healthy-ref only)*
- **`[WARNING]`** 7. Healthy-reference (cycles 1..30) early-degradation & assumption check — *Experimental assumption only; min train life=128 cyc (FD001/2/3/4=[128, 128, 145, 128]); cycles 1..30 covers up to 23.4% of shortest engine life*
- **`[WARNING]`** 8. Sea-level healthy-ref cross-dataset sensor shift measured — *Max |mean shift| vs FD001 in sea-level regime = 1.10 FD001 std (domain shift exists even within same operating regime)*
- **`[PASS]`** 9. All 6 frozen operating regimes populated in FD002 & FD004 healthy ref — *Min healthy-ref cell count in FD002/FD004 = 1,061 rows*
- **`[PASS]`** 10. Raw NASA files unchanged (SHA-256) — *12/12 raw files bit-identical*
- **`[PASS]`** 11. Dual evaluation protocols (Unified In-Domain + LODO) specified — *Both leakage-safe protocols defined before implementation*
- **`[PASS]`** 12. Scientific limitations preserved explicitly — *Proxy labels (RUL<=30), healthy-ref assumption, proxy FP, and early-warning separation documented*

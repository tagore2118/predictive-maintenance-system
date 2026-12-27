# NASA C-MAPSS FD003 — Anomaly Detection Final Verification Report (`15C`)

- **Overall Status:** **PASS** (`12/12` passed, `0` failed)
- **Final Selected Model:** **Original Isolation Forest (`15_FD003_Anomaly_Detection.ipynb`)**
- **Configuration:** `{'n_estimators': 200, 'max_samples': 'auto', 'contamination': 'auto', 'random_state': 42}` (`32` anomaly features, `higher = more anomalous`)
- **Frozen Thresholds:** `val_opt_f1 = 0.6246` (`0.6245672037`) | `train_p99 = 0.5842` (`0.5842400275`)
- **Model Bundle SHA-256:** `6d73505e1b8b9aa531506ada7371e4448403212bf361d12baf4ee2c72ef2af67`

## 1. Final Model-Selection Validation Comparison (20 Unseen Engines, 4,708 Rows)

| Model | Config | PR-AUC | F1 | Precision | Recall | BalAcc | FAR (`RUL>30`) |
|---|---|---:|---:|---:|---:|---:|---:|
| Original Isolation Forest (15) | `n=200, ms=auto` | 0.7788 | 0.7418 | 0.6085 | 0.9500 | 0.9286 | 9.27% |
| Improved Isolation Forest (15B) | `n=100, ms=512` | 0.7191 | 0.7158 | 0.5874 | 0.9161 | 0.9093 | 9.76% |
| Improved LOF (15B) | `k=25` | 0.7308 | 0.7106 | 0.5892 | 0.8952 | 0.9002 | 9.47% |

**Rationale:** GroupKFold(3) provided systematic, leak-free hyperparameter selection strictly on the 80 training engines, but neither the improved Isolation Forest (`n=100, ms=512`: `PR-AUC 0.7191`, `F1 0.7158`) nor the improved LOF (`k=25`: `PR-AUC 0.7308`, `F1 0.7106`) outperformed the original Isolation Forest (`PR-AUC 0.7788`, `F1 0.7418`). Therefore, the original Isolation Forest bundle and frozen thresholds are retained unchanged.

## 2. Corrected Early-Warning Categories (First Alert Only, Mutually Exclusive)

> **Important:** Official FD003 test results are a **retrospective secondary analysis** because this test set was already evaluated in `15_FD003_Anomaly_Detection.ipynb`. Premature alerts (`>30` cycles) are **NOT** counted as useful early warnings.

| Dataset | Strategy | Threshold | A: Useful (10–30) | B: Premature (>30) | C: Late (0–9) | D: Post-fail (<0) | E: Never | Cat A Mean Lead | Cat A Med Lead |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Validation (20 eng) | `val_opt_f1` | 0.6246 | 4 (20.0%) | 16 (80.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 25.5 | 26.0 |
| Validation (20 eng) | `train_p99` | 0.5842 | 1 (5.0%) | 19 (95.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 27.0 | 27.0 |
| Official Test (100 eng, retro) | `val_opt_f1` | 0.6246 | 3 (3.0%) | 28 (28.0%) | 0 (0.0%) | 0 (0.0%) | 69 (69.0%) | 25.0 | 24.0 |
| Official Test (100 eng, retro) | `train_p99` | 0.5842 | 2 (2.0%) | 46 (46.0%) | 0 (0.0%) | 0 (0.0%) | 52 (52.0%) | 27.0 | 27.0 |

## 3. Cycle-Level Proxy False-Alarm Analysis (`RUL > 30`)

> Proxy-based false alarms are **NOT** certified real-world false alarms.

| Dataset | Strategy | Threshold | Flagged `RUL>30` Cycles | Total `RUL>30` Cycles | `%` Flagged | Engines w/ Alert at `RUL>30` |
|---|---|---:|---:|---:|---:|---:|
| Validation (20 eng) | `val_opt_f1` | 0.6246 | 379 | 4088 | 9.27% | 16/20 (80.0%) |
| Validation (20 eng) | `train_p99` | 0.5842 | 663 | 4088 | 16.22% | 19/20 (95.0%) |
| Official Test (100 eng, retro) | `val_opt_f1` | 0.6246 | 749 | 16305 | 4.59% | 28/100 (28.0%) |
| Official Test (100 eng, retro) | `train_p99` | 0.5842 | 1343 | 16305 | 8.24% | 46/100 (46.0%) |

## 4. Verification Checklist (12/12)

- **`[PASS]`** 1. Original model bundle SHA-256 matches recorded hash
- **`[PASS]`** 2. Original frozen thresholds unchanged (0.6246 / 0.5842)
- **`[PASS]`** 3. All 100 official test engines accounted for
- **`[PASS]`** 4. All 20 validation engines accounted for
- **`[PASS]`** 5. Every engine belongs to exactly one early-warning category
- **`[PASS]`** 6. Useful warning (Category A) requires 10-30 cycles of lead time
- **`[PASS]`** 7. Premature alerts (>30) excluded from useful-warning (Category A) counts
- **`[PASS]`** 8. Never-detected engines included in denominator (100 test / 20 val)
- **`[PASS]`** 9. No RUL or failure-cycle info enters model predictions (score_repro_diff < 1e-12)
- **`[PASS]`** 10. Original models, preprocessing, raw NASA & 15B artifacts unchanged (SHA-256)
- **`[PASS]`** 11. Early-warning metrics independently recomputed & match exactly
- **`[PASS]`** 12. Results are deterministic (repeat run bit-identical)

- `score_repro_diff = 5.551e-17` | `raw_ok=True` | `prep_ok=True` | `orig_ok=True` | `imp_ok=True`

## 5. Final Conclusion & Scientific Limitations

1. **Original Isolation Forest remains the preferred FD003 anomaly-detection model** (`n_estimators=200`, `max_samples='auto'`, `contamination='auto'`, `val_opt_f1 = 0.6246`, `train_p99 = 0.5842`, SHA-256 `6d73505e1b8b9aa531506ada7371e4448403212bf361d12baf4ee2c72ef2af67`).
2. **GroupKFold hyperparameter selection was a useful methodological improvement** (eliminating validation-set tuning bias), **but did not produce a better model** on the held-out validation set.
3. **Early-warning results are retrospective proxy-based estimates** (and the official FD003 test set had already been evaluated in `15_FD003_Anomaly_Detection.ipynb`, so it is not a fresh independent holdout).
4. **The healthy-reference definition (first 30 cycles) and RUL-derived labels (`RUL <= 30`) are experimental assumptions, not certified anomaly ground truth.**
5. **FD003 has two documented fault modes, but this project does not separately classify those modes.**
6. **No additional anomaly-detection branches are required unless future evidence justifies them.**

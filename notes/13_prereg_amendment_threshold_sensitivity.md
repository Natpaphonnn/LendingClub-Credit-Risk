# 13 — Amendment A2 for the paper (2026-11-27) — threshold sensitivity of the alarm lag — descriptive, added for the paper

Status: **descriptive, added for the paper** in response to the independent referee review (item S2, confirmed by Nat's advisor).
Not a test; no model, label, sample, threshold of record or committed result changes. Written and committed before the table is computed.
Honesty note: two knife-edges are already known from the review — the 2015Q4 month-12 default rate (4.899%) sits just below 1.2 × the
window-(ii) rate (4.905%), and the as-of A/E for 2015Q2–Q3 (1.093) sits just below the 1.10 amber line. The table shows how much the
reported lags move under small changes of the two lines; it does not choose new lines.

## Inputs (committed aggregates only — no row-level recomputation)
- reports/phase1/monitoring.json: issue_q, n, def12_rate (month-12 default rate, 36-month individual loans), known_MOB12.
- reports/paper/alarm_lag_truth_windows.json (A1): window rates r_(i) (2012-09..2013-12) and r_(ii) (2012-09..2013-06).
- reports/phase4/asof_model.json: as-of A/E12 by issue quarter and its knowable date.

## Grid
- Deterioration line k ∈ {1.15, 1.20, 1.25} × window w ∈ {(i), (ii)}: a vintage q ≥ 2014Q1 is deteriorated if def12_rate(q) ≥ k · r_w
  (same "≥" as the Phase 1 rule). First worse vintage F = earliest such quarter (or "none").
- A/E amber line a ∈ {1.05, 1.10, 1.15}, strict ">" as pre-specified; first alarm = earliest as-of quarter with A/E12 > a, dated at its
  knowable month. The red line stays at 1.25 (first red reported once, unchanged).

## Reported for every (w, k, a)
first worse vintage F and its truth-knowable date; first alarm vintage and knowable date; months from the first day of F to the alarm;
months from F's truth-knowable date to the alarm (negative = before); loans issued from F through the alarm quarter (Σ n).
Plus a knife-edge list: every quarter whose def12_rate / r_w lies within ±0.05 of k, or whose A/E12 lies within ±0.03 of a.

## Output
reports/paper/threshold_sensitivity.{json,md} via src/paper/threshold_sensitivity.py; one appendix/§5.3 table labelled descriptive.

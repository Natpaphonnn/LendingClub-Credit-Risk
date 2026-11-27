# 12 — PREREG amendment A1 for the paper (2026-11-27) — descriptive, added for the paper

Status: **descriptive, added for the paper.** Not a test. No threshold, model, label, sample or committed result changes.
Written and committed before the numbers below are computed. Reason: the alarm lag ("about 26 months", C29) depends on which window
defines "deteriorated"; notes/05 (limitations, gate R6-3) states that against the as-of model's own development window the first worse
vintage is 2016Q1, but no results file holds that alternative. The paper must report both, with definitions (Nat's decision F4, 2026-11-27).

## Inputs (committed aggregates only — no row-level recomputation)
- reports/phase1/monitoring.json: issue_q, n, def12_rate (MOB-12 default rate of 36-month individual loans), def12_vs_train, known_MOB12.
- reports/phase4/asof_model.json: n_train, train_bad12, n_valid, valid_bad12, first_amber, first_red.
- Check done before writing this (definitions only): asof bad12 % equals monitoring def12_rate on every overlapping quarter (max |diff| 5e-9),
  so the two files use one MOB-12 definition.

## Definitions
- Window rate r_w = MOB-12 default rate of the 36-month loans issued in window w.
  - (i) reference window 2012-09..2013-12 = the Phase 1 training window. r_i = def12_rate / def12_vs_train (monitoring.json).
    This is the window behind C14 and C29 ("about 26 months").
  - (ii) as-of development window 2012-09..2013-06 = as-of train (2012-09..2013-03) + validation (2013-04..2013-06), pooled and
    n-weighted from asof_model.json. Primary for (ii).
  - (ii-t) as-of train window only (2012-09..2013-03) = train_bad12. Sensitivity for (ii), reported alongside.
- Deteriorated vintage under w: issue quarter q ≥ 2014Q1 with def12_rate(q) ≥ 1.2 × r_w (the Phase 1 rule, "≥").
- First worse vintage F_w = earliest such quarter. Its start date = first day of F_w. Its truth-knowable date = known_MOB12(F_w)
  (quarter end + 12 + 6 months, as in Phase 1).
- Alarms (unchanged, from asof_model.json): yellow (amber) knowable 2017-06 for 2015Q4; red knowable 2017-09 for 2016Q1.

## Numbers to report for each window (i), (ii), (ii-t)
1. r_w, F_w, start of F_w, truth-knowable date of F_w.
2. Lag in months from start of F_w to the yellow and to the red alarm date.
3. Lag in months from the truth-knowable date of F_w to the yellow and to the red alarm date (negative = alarm before truth was knowable).
4. Loans issued from F_w through the quarter in which the alarm became knowable (Σ n, monitoring.json) — for yellow and for red.
   Under (i)/yellow this is the existing 687,800 (2015Q2–2017Q2); it is re-derived, not assumed.

## Output
reports/paper/alarm_lag_truth_windows.json and .md, produced by src/paper/alarm_lag.py. Both windows go in the paper with definitions; neither
is chosen as "the" answer.

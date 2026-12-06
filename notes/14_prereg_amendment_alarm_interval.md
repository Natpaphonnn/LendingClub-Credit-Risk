# 14 — Amendment A3 for the paper (2026-12-06) — sampling interval for the alarm date — descriptive, added for the paper

Status: **descriptive, added for the paper** after the gate-e referee review (item 2: no uncertainty on the alarm date) and Nat's
decision of 2026-12-06. Not a test; no model, label, sample, threshold of record or committed result changes. Written and committed
before the interval is computed. Honesty note: the point results and the two knife-edges (2015Q4 month-12 rate 4.899% vs the
window-(ii) line 4.905%; as-of A/E 1.093 vs 1.10 for 2015Q2–Q3) are known; this amendment only adds binomial sampling noise around them.

## Inputs (committed aggregates only — no row-level data)
- reports/phase1/monitoring.json: per issue quarter q ≥ 2014Q1 with a month-12 outcome: n_q, def12_rate_q, known_MOB12_q.
- reports/phase4/asof_model.json: per quarter q ≥ 2015Q1: n_q, mean PD12 % (expected rate), bad12 %, knowable_q; n_train,
  train_bad12, n_valid, valid_bad12.
- reports/phase1/scorecard_selection.md: development-window n (120,683) for window (i);
  reports/paper/alarm_lag_truth_windows.json: window rates r_(i), r_(ii).

## Model of sampling noise (parametric bootstrap, B = 10,000, seed 20261206)
- Each quarter's month-12 default count D_q* ~ Binomial(n_q, observed rate_q); the as-of expected count E_q = n_q · mean PD12_q is held
  fixed (the model's prediction is not resampled). A/E_q* = D_q* / E_q.
- Window rates: r_(i)* = Binomial(n_(i), r_(i)) / n_(i) with n_(i) = 120,683; r_(ii)* = (Binomial(n_train, train_bad12) +
  Binomial(n_valid, valid_bad12)) / (n_train + n_valid).
- The same D_q* drives both the deterioration flag (D_q*/n_q ≥ 1.2 · r_w*) and the alarm (A/E_q* > 1.10), as in the data.
- Quarters are independent; loans are independent within a quarter. This ignores default correlation (vintage-level shocks), so the
  intervals are **too narrow** — they show sampling noise only. State this wherever they are used.

## Reported (pre-specified lines k = 1.2, a = 1.10, red 1.25; windows (i) and (ii))
- Share of replicates by first-alarm vintage (amber and red) and by first deteriorated vintage.
- Lag in months from the first day of the first deteriorated vintage to the amber alarm: median and 95% percentile interval, per window.
- Share of replicates in which the point result (amber on 2015Q4; first worse 2015Q2 under (i), 2016Q1 under (ii)) is reproduced.

## Output
reports/paper/alarm_interval.{json,md} via src/paper/alarm_interval.py; cited in §5.3 and Limitations as descriptive.

# Paper — Step 0 inventory (2026-11-27, branch paper-2026)

Read-only check of what already exists. Nothing in reports/ or the pre-registrations was changed.
"Commit" = last commit that touched the source file (all on main before branching).

## A. Headline numbers named in the paper brief — checked against source

| # | Brief wording | Value in source | Source file → key | Commit | Verdict |
|---|---|---|---|---|---|
| 1 | Gini 36.7 vs scorecard 33.7 vs LC grade 35.7 | 0.36742 / 0.33680 / 0.35728 (OOT 2015, n = 282,787); CIs [36.3, 37.3] / [33.1, 34.2] / [35.2, 36.3] | reports/phase1/metrics.json → oot_2015.{M2_lgbm,M1_scorecard,LC_subgrade}.gini | 0077c7f | MATCH |
| 2 | 2015 vintage PD 13.2% predicted vs 14.9% actual | mean PD 13.188% vs bad rate 14.884%; CITL −1.70 pp [−1.82, −1.58] | metrics.json → oot_2015.M2_lgbm.mean_pd / .bad_rate / .citl | 0077c7f | MATCH (see F6) |
| 3 | A/E at month 12 rising from 0.93 to 1.46 | 0.934 (2014Q1) → peak 1.463 (2016Q3); last 1.415 (2017Q3) | reports/phase1/monitoring.json → AE12_M2 | dde83f6 | MATCH; wording + model (F1, F2) |
| 4 | PSI never above 0.06 in 2014–2018 | champion PSI max 0.0568 (2018Q3), 2014Q1–2018Q4 | monitoring.json → PSI_M2 | dde83f6 | MATCH for the champion only (F3) |
| 5 | Month-12 default by risk group 7.0%→10.8% (top), 1.1%→2.3% (bottom) | B1@12 7.02 → 10.80; B5@12 1.09 → 2.28 (2013Q4 → 2016Q3) | reports/phase1/vintage.md → table "Cumulative default at MOB 12…", rows 2013Q4 / 2016Q3 | 5b35a6e | MATCH; the quarter pair is a chosen illustration (F7) |
| 6 | Point-in-time warning: yellow Jun 2017, red Sep 2017 | first_amber {2015Q4, 2017-06}; first_red {2016Q1, 2017-09} | reports/phase4/asof_model.json → first_amber / first_red | 0077c7f | MATCH |
| 7 | About 26 months late | 2015Q2 start (Apr 2015) → 2017-06 = 26 months | derived: monitoring.json → first deterioration == "YES" (2015Q2) + asof first_amber | — | MATCH as derived; depends on the truth window (F4) |
| 8 | 687,800 loans originated meanwhile | Σ n for 2015Q2–2017Q2 = 687,800 | derived: monitoring.json → n; re-derived from raw in reports/quality/note_numbers_check.md | dde83f6 / 1cda10c | MATCH ("36-month individual loans", not all loans — F8) |
| 9 | Month-6 signal fails its pre-set test: 9/9 caught, 2/6 false alarms | sensitivity 9/9; specificity 4/6 (CI 22–96%); verdict FAIL | reports/phase4/mob6_60m_test.json → results.M2 | 0077c7f | MATCH (60-month loans only — F9) |
| 10 | Lifetime ECL 2015: $232M expected vs $274M realised (1.18×) | predicted EL (undiscounted) $232.42m; realised $273.75m; ratio 1.1779 | reports/phase2/ecl_benchmark.json → "(a) reference A, undiscounted LGD"; realised_loss_m | dde83f6 | VALUES MATCH; LABEL WRONG (F5) |
| 11 | Refit at 31 Dec 2014 worse (1.27×) | 1.2699 (c); 1.2699 (c'); 1.408 (c''); 1.686 (c2) | ecl_benchmark.json → "(c) refit at 2014-12-31 …" | dde83f6 | MATCH; (c) is a lower bound (F10) |

## B. All findings that already exist
The full claim list with status labels is notes/05_claims_and_limitations.md (C1–C32: PRE-REG / DESC / EXPL / ILLUS), each with its
evidence file. Paper sentences must not upgrade a claim's status. Summary by paper section:

- 5.1 ranking good, level wrong: C5, C6, C7, C8, C9, C28 (as-of ranks worse), C18
- 5.2 why PSI stays green: C10, C11, C12, C13 (+ CSI table monitoring.md §5–6)
- 5.3 point-in-time lag: C14 (reference model, counterfactual), C29 (as-of, realistic), C15/C16 (MOB-6, exploratory), C27 (MOB-6 confirmatory FAIL)
- 5.4 ECL shortfall and refit paradox: C21, C22, C23, C30, C31, C32 (staging, illustration), C24 (overlay, ILLUS)
- Not core (candidate appendix / omit): C1–C4 data traps, C17 competing risks, C19–C20 macro FAIL, C25–C26 policy (EXPL)

## C. Figures that exist (PNG, aggregates only)
- reports/figures/article/: fig0_cover, fig1_data_traps, fig2_champion_vs_lc, fig3_ranking_vs_level, fig4_prepayment_competing_risk,
  fig5_policy_cutoff_vs_milp, fig6_alarm_timeline (reference model), fig7_bands_mob12, fig8_ecl_backtest_overlay — built by src/report/article_figures.py
- reports/figures/: p0_desc_share, p0_matured_share, p0_rate_by_fico, p0_volume_by_year, p1_ae_mob12, p1_calibration_oot, p1_psi,
  p1_strategy_curve, p1_vintage_curves, p2_A_vintage_ae, p2_C_policy, p2_ecl_backtest, p4_asof_monitoring
- reports/figures/article_th/: fig1–4_th (Thai social versions; not for the paper)
- No vector (PDF) versions yet → paper/figures/make_figures.py will redraw from the same aggregates (Step 3).

## D. Tables that exist (markdown/json, aggregates only)
audit: audit_tables.md, column_catalogue.md, fico_rate_profile.md, missingness_by_year.md ·
phase1: evaluation.md, metrics.json, monitoring.md/.json, vintage.md, iv_table.md, scorecard_points.md, scorecard_selection.md,
scorecard_stability.md/.json, lgbm_grid.md, lgbm_importance.md, exploratory_early_signal.md ·
phase2: ecl.md/.json, ecl_benchmark.md/.json, overlay.md/.json, survival_A.md, macro_B.md/.json, mob6_test.md, policy_C.md/.json ·
phase4: asof_model.md/.json, mob6_60m_test.md/.json ·
quality: claims_check.md, note_numbers_check.md, leakage_split_proof.md, grid_sensitivity.md, rederive_ecl_policy.md, gate_round1/2.md

## E. Pre-registration timeline (git)
- 0d30127 2026-11-19 20:40 first commit · 652b889 Phase 1 prereg · 1203ada Phase 2 prereg — local commits, first push 23:34 the same day,
  after their results → order is self-attested (notes/05 MA-10).
- 4562602 2026-11-19 23:35 E1–E5 prereg (MOB-6 60m test, as-of model, macro fix, staging, ECL benchmark) — pushed before computing.
- 9a493da 2026-11-19 23:40 gate rubric — pushed before the first gate run.
→ The paper can call C27, C28, C29, C30–C32 "pre-registered and pushed before computing"; Phase 1–2 tests only "pre-registered (self-timestamped)".

## F. Flags — mismatches and wording risks (nothing was changed)

- **F1 "rising from 0.93 to 1.46".** Not monotone: 1.46 is the peak (2016Q3); the series ends at 1.41. Say "from 0.93 (2014Q1) to a peak of 1.46 (2016Q3)".
- **F2 Two models, two A/E series.** 0.93→1.46 is the reference champion, trained on 2012–13 loans with full 36-month labels
  (complete only ~2017: look-ahead, MA-1). The point-in-time model (as-of) has its own series: 1.02 (2015Q1) → peak 1.41 (2017Q2).
  Timing claims must use as-of; drift-size claims should say which model.
- **F3 PSI "never above 0.06".** True for the champion score (max 0.057). The as-of model's PSI reaches 0.075 (2018Q3) and the scorecard's
  PSI is 0.11–0.12 (amber) in 2018, driven by better applicants (C11). Safe wording: "no PSI alarm on the scores used for monitoring
  (champion ≤ 0.057, as-of ≤ 0.075); the only amber — scorecard, 2018 — signalled better applicants, not worse".
- **F4 "26 months" depends on the truth window.** Truth = month-12 default ≥ 1.2× the 2012-09..2013-12 rate → first worse vintage 2015Q2.
  Against the as-of model's own development window the first worse vintage is 2016Q1, whose truth is knowable the month the red alarm rings
  (notes/05 limitations; notes/10). That alternative exists only as text in notes, not in a results file → cannot go in the paper as a number
  unless added under Rule 6 (descriptive) or stated without a number.
- **F5 "$232M expected" is not the lifetime ECL.** $232.4m is the undiscounted expected loss at origination used in the backtest. Lifetime ECL
  (C23) is $200.6m (5.5%); 12-month ECL $99.6m. Paper must say "expected loss at origination (undiscounted, backtest)".
- **F6 Committed note inconsistent.** notes/04_story.md line 59 says "mean PD 13.1%"; metrics.json gives 13.19% → 13.2%. Note only (not a
  results file); the published article uses 13.2%. Not fixed (notes are committed outputs) — the paper uses 13.2%.
- **F7 Band illustration is a chosen pair of quarters** (2013Q4 low point → 2016Q3 peak). The paper should show the full series (figure)
  so the endpoints are not cherry-picked in effect.
- **F8 Population.** All core results are 36-month, individual-application loans (60-month only in the MOB-6 test; joint excluded). 687,800 =
  36-month individual loans issued 2015Q2–2017Q2, not all LendingClub originations.
- **F9 Month-6 test is on 60-month loans** (E1); both false alarms (2015Q1–Q2) sit just under the truth line (1.14, 1.13 vs 1.20); specificity
  CI 22–96% with only 6 negative quarters. The 36-month MOB-6 result is descriptive/exploratory (C15–C16).
- **F10 Refit paradox wording.** (c) 1.27× uses the reference tail for MOB 22–36 (post-2014 information) → a lower bound; with a knowable tail
  (c'') 1.41×. The refit MOB-window split was a bug-driven deviation from the pre-registration (notes/10) — must be disclosed.
- **F11 Benchmark status.** Champion vs LC sub-grade (+1.01 [0.52, 1.46]) is descriptive, not a pre-registered test; on 2014 validation the
  LC sub-grade ranked below the scorecard (31.9 vs 32.4). Only champion vs scorecard (+3.06 Gini) is pre-registered.
- **F12 Bootstrap CIs are i.i.d. by loan** (no clustering); level metrics' CIs are too narrow (notes/05 Statistics). Must be in Limitations.

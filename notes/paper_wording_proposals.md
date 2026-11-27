# Wording proposals (F4 approved as D3; abstract rewritten as D4) — 2026-11-27

Source numbers: reports/paper/alarm_lag_truth_windows.md (A1, descriptive, added for the paper) and reports/phase4/asof_model.json.

| Truth window (first deteriorated vintage = first issue quarter with month-12 default ≥ 1.2 × window rate) | First worse vintage | Yellow (Jun 2017): months after it started / vs its outcome knowable | Red (Sep 2017): months after it started / vs its outcome knowable | Loans issued until yellow / red |
|---|---|---|---|---|
| (i) reference window 2012-09..2013-12 (rate 3.859%) | 2015Q2 | 26 / +6 | 29 / +9 | 687,800 / 768,328 |
| (ii) as-of development window 2012-09..2013-06 (rate 4.087%; train-only 4.144% gives the same answer) | 2016Q1 | 17 / −3 | 20 / 0 | 461,435 / 541,963 |

Reading: under (ii) the alarm is not "late" relative to what was observable — red fires the month the 2016Q1 outcome becomes knowable, and
yellow fires 3 months before it (triggered by 2015Q4, a borderline vintage that is not "deteriorated" under (ii)). Most of the lag is the
label's own observation time: a month-12 signal is knowable 18 months after the issue quarter ends (12 months on book + 6-month charge-off lag).

## Proposed §5.3 (draft text — not yet in the manuscript)

**5.3 How late is the alarm, dated point in time?**
We date each signal at the first month it could be known. For timing we use only the as-of model, built with data available at 31 December 2014.
Its month-12 actual-to-expected ratio first exceeds the 1.10 line for loans issued in 2015Q4. That reading becomes knowable in June 2017.
The ratio first exceeds 1.25 for 2016Q1 loans, knowable in September 2017.
Whether this is late depends on which vintage counts as the first "deteriorated" one. We report two definitions and do not pick one.
Under the reference window (2012-09 to 2013-12), the first deteriorated vintage is 2015Q2. The first alarm then comes 26 months after those
loans were first issued and 6 months after their own outcome was knowable. The platform wrote 687,800 loans in between.
Under the as-of model's own development window (2012-09 to 2013-06), the first deteriorated vintage is 2016Q1. The first alarm then comes
17 months after issue. The red alarm fires in the month the vintage's outcome first becomes knowable. The platform wrote 461,435 loans in between.
The lag is therefore mostly the label's own observation time: a month-12 signal is knowable only 18 months after the issue quarter ends.
A label-based monitor cannot beat that delay; it can only avoid adding to it. The monitor that needs no labels, the PSI, never alarmed.
The cost of relying on labels is the loans written while the evidence matures: between 461,435 and 687,800 here.

## Proposed abstract (≈ 230 words)

Lenders monitor credit models with population stability indices and periodic back-tests. We ask whether such monitoring would have
detected the deterioration of US marketplace loans issued in 2015–2017. Using LendingClub data, we train an application scorecard and a
monotone gradient-boosting model on 2012–13 loans and evaluate them out of time under pre-registered decision rules. The boosted model
outranks both the scorecard and LendingClub's own grade (Gini 36.7 vs 33.7 and 35.7), and its ranking holds on every quarter with complete
outcomes. Its default level does not. Month-12 defaults rise in every score band, and actual-to-expected defaults peak at 1.46.
The population stability index of the score never alarms (maximum 0.057), because the applicant mix improves while repayment worsens.
We then date every signal at the month it could first be known, using a model built only with data available at the end of 2014.
Its first label-based alarm becomes knowable in June 2017: 17 to 26 months after the first deteriorated loans were issued, depending on
the reference window, with 461,435 to 687,800 loans written in between. Under the stricter window the alarm fires as soon as the
deterioration is observable, so the delay is the label's own maturation time. An illustrative lifetime expected-loss back-test of the
2015 vintage under-predicts realised loss by a factor of 1.18; a refit on outcomes knowable at the reporting date widens the gap to 1.27.
A pre-registered month-6 early-warning signal fails its specificity test. We draw three implications for monitoring design.

## Status after D1–D5 (2026-11-27)
- §5.3: approved (D3) and inserted in paper/core/main.tex unchanged.
- Abstract: the draft above is superseded by the D4 rewrite in paper/core/main.tex (246 words; all numbers via paper/numbers_map.csv).

## Title options (built on contribution 1; none leads on PSI) — Nat to choose
A. Dating the Alarm: How Late Does Label-Based Monitoring Detect a Credit Deterioration?   ← working title
B. Labels Arrive Late: A Pre-Registered, Point-in-Time Evaluation of Credit-Model Monitoring on US Marketplace Loans
C. Alarm Lag, Look-Ahead and Loss Back-Testing: Point-in-Time Monitoring of a Credit Model Through a Vintage Deterioration
The earlier working title ("How Late Can a Lender Know?") is dropped: LendingClub itself flagged the 2015–early-2016 vintages from
delinquencies in October 2016 (SEC 8-K), so "a lender" could know earlier than our label-based alarm.

## Proposed addition to §5.3 (needs Nat's approval — not inserted)
"The platform itself moved earlier. In October 2016 it reported higher delinquencies in its 2015 and early-2016 vintages and said it had
tightened its credit policy in April 2016 \citep{lc2016investorletter}. That judgement used monthly delinquency data, which the public
file does not contain. Our lag is therefore the cost of monitoring with default labels at a fixed horizon, not a bound on what a lender
could know."

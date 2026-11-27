# Related work and novelty check (Step 1) — 2026-11-27 (revised the same day after Nat's Scholar pass, D1–D5)

Every entry below was checked against an external record: Crossref metadata (title, year and first author match, and doi.org redirects to the
publisher), or the official page itself (paper/references_verified.csv, built by scripts/verify_references.py; 41/41 pass, 7 by a
documented manual check in paper/references_manual.csv). After D5: 56/56 pass (11 manual). Summaries come from abstracts or official pages read on 2026-11-27, not from
memory. "UNSURE" marks a content point we have not read in full: check it before it is used in the paper.
Search: web, Crossref, arXiv, RePEc/IDEAS, SSRN, publisher pages and GitHub. Google Scholar blocked automated access, so a manual
Scholar pass is still open (see To do).

## (a) PSI and stability indices
1. **Yurdakul & Naranjo (2020)**, *J. Risk Model Validation* 14(4), 10.21314/JRMV.2020.227. Shows: the 0.10/0.25 PSI rules of thumb have no
   stated type I/II error basis; derives PSI's distribution, which depends on the number of bins and both sample sizes. Ours: we use their
   thresholds and show a case where PSI is far below them (max 0.057) while calibration fails.
2. **du Pisanie & Visagie (2020)**, *ORiON* 36(1), 10.5784/36-1-678. Shows: PSI is an asymmetric KL discrepancy with "little statistical
   merit"; proposes a test with a tolerance band. Ours: a scope critique, not a statistical one. PSI watches the wrong object when P(y|x) moves.
3. **Taplin & Hunt (2019)**, *Risks* 7(2):53, 10.3390/risks7020053. Shows: PSI is the industry standard but has several disadvantages;
   proposes an accuracy index on inputs and predictions. Ours: the failure here is in outcomes, which no input-side index can see.
4. **Siddiqi (2006/2012)**, *Credit Risk Scorecards*, Wiley, 10.1002/9781119201731. Practitioner standard for stability reports and
   post-implementation monitoring (ch. 9). UNSURE: PSI formula and cut-offs not yet seen on a page; check before quoting.
5. **Thomas, Crook & Edelman (2017)**, *Credit Scoring and Its Applications*, 2nd ed., SIAM, 10.1137/1.9781611974560. Textbook for
   scorecard performance measures and monitoring. UNSURE on what it says about PSI (chapter titles only).

## (b) Concept drift, dataset shift, PD back-testing
6. **Gama et al. (2014)**, *ACM Computing Surveys* 46(4), 10.1145/2523813. Defines concept drift as a change in the relation between inputs
   and target. Ours: an empirical case where P(y|x) drifts while P(x) improves.
7. **Moreno-Torres et al. (2012)**, *Pattern Recognition* 45(1), 10.1016/j.patcog.2011.06.019. Vocabulary: covariate, prior-probability and
   concept shift. (Record verified; content from abstract summaries — UNSURE on detail.)
8. **Kelly, Hand & Adams (1999)**, KDD '99, 10.1145/312129.312285. Early statement that population change degrades credit classifiers.
   UNSURE on findings (no abstract read).
9. **Pavlidis, Tasoulis, Adams & Hand (2012)**, *JORS* 63(12), 10.1057/jors.2012.15. Population drift is a central problem in consumer
   credit; proposes adaptive classifiers updated as labels arrive. Ours: labels arrive late — we measure how late, point in time.
10. **Hand (2006)**, *Statistical Science* 21(1), 10.1214/088342306000000060. Comparative accuracy gains can be illusory once real-world
    uncertainty is included. Ours: a small Gini gain survives out of time; the level does not.
11. **Lessmann, Baesens, Seow & Thomas (2015)**, *EJOR* 247(1), 10.1016/j.ejor.2015.05.030. Benchmark of classifiers for credit scoring.
    Ours: same benchmark logic (scorecard vs boosting vs the lender's grade) but out of time and with calibration.
12. **Castermans et al. (2010)**, *JORS* 61(3), 10.1057/jors.2009.69. PD back-testing across calibration, discrimination and stability, with
    a traffic-light indicator. Ours: the stability light stays green while calibration turns red, and we date when each light could change.
13. **Blöchlinger & Leippold (2011)**, *Management Science* 57(3), 10.1287/mnsc.1100.1283. Calibration test split into level and shape
    components. Ours: shape (ranking) holds, level drifts — their split names our finding.
14. **Tasche (2008)**, in *The Analytics of Risk Model Validation*, Academic Press, 10.1016/B978-075068158-2.50014-7. Calibration tests and
    the warning that default correlation weakens binomial tests. Ours: a whole vintage drifts together; our A/E lines are conventions, not
    binomial tests (Limitations). Editors to be checked.
15. **BCBS (2005)**, Working Paper 14, https://www.bis.org/publ/bcbs_wp14.htm. Discriminatory power and calibration validated separately.
    UNSURE which tests the appendix names.

## (c) Model risk governance and IFRS 9 ECL
16. **Fed & OCC (2011) SR 11-7**, archived at https://web.archive.org/web/2025/https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm.
    **Superseded**: the live page is gone.
17. **Fed, OCC & FDIC (2026) SR 26-2**, 17 Apr 2026, https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm — "supersedes and
    replaces SR letter 11-7" (read on the page). Outcomes analysis and ongoing monitoring; recalibration and overlays as responses. Ours: a case
    where recalibration on knowable outcomes makes the loss forecast worse. **The paper must cite SR 26-2 as current and SR 11-7 as historical.**
18. **IASB (2014) IFRS 9**, https://www.ifrs.org/issued-standards/list-of-standards/ifrs-9-financial-instruments/. ECL impairment model.
    Ours: an IFRS 9-style illustration only — LendingClub does not report under IFRS 9.
19. **BCBS (2015)**, *Guidance on credit risk and accounting for ECL*, https://www.bis.org/bcbs/publ/d350.htm. Supervisory expectations for
    ECL practice ("too little, too late" under incurred loss).
20. **ESRB (2017)**, *Financial stability implications of IFRS 9*, press release page
    https://www.esrb.europa.eu/news/pr/date/2017/html/esrb.pr170717.en.html. Procyclicality and modelling-risk concerns.
21. **Krüger, Rösch & Scheule (2018)**, *J. Financial Stability* 36, 10.1016/j.jfs.2018.02.009. ECL rules lower capital most in downturns.
22. **Breeden & Vaskouski (2020)**, *J. Credit Risk* 16(1), 10.21314/JCR.2020.258. Lifetime-loss estimates and their timing depend strongly
    on the model. Ours: they also depend on which outcomes are knowable at the reporting date (the refit result).
23. **Deng, Quigley & Van Order (2000)**, *Econometrica* 68(2), 10.1111/1468-0262.00110. Default and prepayment as competing risks.
24. **Stepanova & Thomas (2002)**, *Operations Research* 50(2), 10.1287/opre.50.2.277.426. Survival models for personal-loan default.
    (Cite for survival PD only; competing risks not confirmed in its abstract.)
25. **Beatty & Liao (2011)**, *J. Accounting & Economics* 52(1), 10.1016/j.jacceco.2011.02.002. Delayed loss recognition is associated with
    larger lending cuts in recessions — why recognition timing matters.

## (e) Point-in-time evaluation and vintage analysis
26. **Croushore & Stark (2001)**, *J. Econometrics* 105(1), 10.1016/S0304-4076(01)00072-0. Real-time data vintages change empirical results.
    Ours: the credit analogue — outcomes mature rather than get revised; we date each signal when it was knowable.
27. **Breeden (2007)**, *CSDA* 51(9), 10.1016/j.csda.2007.01.023. Vintage / maturation / calendar decomposition ("dual-time dynamics").
    UNSURE on wording (no abstract read).

## (d) P2P / LendingClub and household credit
28. **Serrano-Cinca et al. (2015)**, *PLOS ONE*, 10.1371/journal.pone.0139427. Default determinants on 24,449 LendingClub loans; LC grade
    strongest predictor. No out-of-time or monitoring analysis.
29. **Emekter et al. (2015)**, *Applied Economics* 47(1), 10.1080/00036846.2014.962222. Grade, DTI, FICO, revolving utilisation drive
    LendingClub default; higher rates do not offset risk. Cross-sectional.
30. **Jagtiani & Lemieux (2019)**, *Financial Management* 48(4), 10.1111/fima.12295. LC grade–FICO correlation fell from ~80% (2007) to
    ~35% (2014–15); grades still predict default. Context: the grade's meaning changed over vintages.
31. **Croux et al. (2020)**, *JEBO* 173, 10.1016/j.jebo.2020.03.016. Default determinants on >1M LendingClub loans, 2007–2018.
32. **Malekipirbazari & Aksakalli (2015)**, *ESWA* 42(10), 10.1016/j.eswa.2015.02.001. Random forest beats FICO and LC grade (static split).
33. **Li, Li, Bellotti & Yao (2023)**, *EJOR* 306(2), 10.1016/j.ejor.2022.08.013. Competing risks (default, prepayment) on >1M online loans;
    closest to our lifetime-PD component; no monitoring.
34. **Hughes, Jagtiani & Moon (2022)**, *Financial Innovation* 8, 10.1186/s40854-021-00326-1. LendingClub's lending *efficiency* improved
    2013–2016. **Counter-narrative the paper must address**: efficiency (a frontier measure) is not calibration of a fixed model.
35. **Di Maggio & Yao (2021)**, *RFS* 34(10), 10.1093/rfs/hhaa142. Fintech borrowers default more than observably similar borrowers and
    re-lever after origination — a candidate mechanism for P(y|x) drift (we cannot test it).
36. **Chava, Ganduri, Paradkar & Zhang (2021)**, *JFE* 142(3), 10.1016/j.jfineco.2021.06.005. Marketplace borrowers' later credit outcomes
    worsen (Prosper/bureau data). FIRN-relevant mechanism; not our data.
37. **Balyuk (2023)**, *Management Science* 69(1), 10.1287/mnsc.2022.4319. P2P loans expand bank credit access; many repay revolving debt.
38. **de Roure, Pelizzon & Thakor (2022)**, *RCFS* 11(2), 10.1093/rcfs/cfab026. P2P lenders "bottom fish" (German data).

## Closest prior work (novelty) — all verified on their arXiv pages
39. **Shoeibi, Shabanpour, Karwowski & Yousefi (14 Sep 2026)**, arXiv 2609.16102. Quote: "On a public LendingClub dataset (temporal 2013 to
    2016 and cross-segment transfer), ranking is stable and oracle gaps are small; the clearest temporal signal is a prevalence and
    probability-scale mismatch that intercept-only diagnostic recalibration largely reduces". Also: thresholds and decision rules "locked
    before interpretation". → Same core fact (ranking holds, level drifts, LendingClub) with a locked protocol. No PSI contrast, no
    point-in-time alarm dating, no loss back-test.
40. **Solozobov (20 Apr 2026)**, arXiv 2604.17836. Quote: "pure concept drift in P(Y|X) produces exactly zero delta across all proxy metrics in
    all windows" (Lending Club, 1.37M loans). → PSI-type monitors are blind to concept drift on LendingClub, shown with *injected* drift; no
    calendar-time lag.
41. **Rahman & Tabassum (1 Mar 2026)**, arXiv 2604.02351. Discrimination and calibration tracked over sequential windows on a "credit-risk
    dataset (1.35M loans, 2007-2018)"; drift-triggered retraining policies. → temporal calibration tracking; no PSI/label contrast, no lag.

Informal, non-peer-reviewed (verified on GitHub, 2026-11-27; README text read as data):
- **github.com/Omercan4/credit-risk-scorecard** (created 2026-10-25): LendingClub model monitored 2015–2018; "score PSI ≤ 0.006, but early
  defaults ran up to 1.49× what the model expected. The red light would have been visible from June 2017" (2016Q1 loans, red, "Jun 2017");
  "Lesson: input stability is not model health"; "concept drift".
- **github.com/3JSaunders1/credit-default-model** (created 2026-10-02): "13.2% predicted vs. 14.9% actual"; "Score PSI of 0.001"; "The 2015
  miss is concept drift, not data drift … PSI alone would not have caught it"; 2015 expected loss "$234.5M vs. $274.0M actual"; a strict
  2014-holdout recalibration moved 2015 mean PD only to ~13.4%.
- A dev.to post (author Odimayo) was reported by the search agent with similar statements — NOT verified by us; do not cite unless checked.

## D5 — Nat's Google Scholar pass (6 queries), verified 2026-11-27
Each source opened by a reading agent; the quotes marked ✓ were re-fetched and matched by us from the primary page/PDF. Page text = data.

| # | Source (verified record) | Class | Evidence (verbatim) |
|---|---|---|---|
| 1 | Gandy (2012), *Int. J. Forecasting* 28(1):139–144, 10.1016/j.ijforecast.2010.08.006 | CITE (methods ancestor of C1) | ✓ "We investigate the performances of monitoring schemes via a simulation study that uses several scenarios." Delay is simulated, not measured on real data; no point-in-time dating. Full paper not read (paywall); abstract + author's slides. |
| 2 | Bolelli, Padova thesis "Adaptive Lifecycle Management of Credit Risk Models Under Distributional Shift…" | UNREAD | Not found on Crossref or web search; thesis.unipd.it behind a Cloudflare challenge (403). Nat to open in a browser; existence not confirmed. |
| 3 | Li, Ye & Wang (2026), *J. Business and Data Analytics* 4(8):72–93, 10.63646/glnm2681 | DROP | "Model performance is measured by Gini coefficient and by population-stability index drift over a 12-month replay." Cloud-provider comparison; no vintage, out-of-time, alarm or back-test analysis; claims LendingClub "protected attributes" (credibility doubt). |
| 4 | Digalakis, Pérignon, Saurin & Sentenac (2025), arXiv 2512.18390 (DataCite 10.48550/arXiv.2512.18390) — four authors, not three | CITE (C2 motivation) | ✓ "…covering 705,302 loans issued between 2014 and 2017"; ✓ "The dataset is chronologically ordered by loan funding date." Its "look-ahead" is a switching rule; 0 hits for "look-ahead bias"/"out-of-time" (✓). Uses terminal outcomes as if known at funding — the convention whose cost C2 measures. |
| 5 | Dasari (2026), arXiv 2608.19488 (10.48550/arXiv.2608.19488) | CITE (names our C1 problem as open) | ✓ "Labels are assumed available immediately after prediction; label delay, ubiquitous in credit and fraud settings, would degrade all reactive policies further and is a priority extension." LendingClub 2007–2018 streams; latency = training/deployment, not labels. |
| 6 | Sufian, Singh, Varadarajan, Babar, Rana, Qazi & Berardinelli (12 Oct 2026), "Policy-Aware AI Governance in Credit Decisions: Outcome Construction, Temporal Alignment, Calibration, and Thresholds", OpenReview 2sLKNPD6Zw (NeurIPS 2026 workshop; listing shows an earlier title and a sole author) | CITE (adjacent to C2: outcome maturity, chronological validation; full text read) | "We do not claim that the retrospective experiment validates regulatory compliance or establishes that any proposed monitoring trigger would achieve an acceptable false-alarm rate or detection delay." LendingClub (Nigmonov v3 archive), 2015 vintages split chronologically; source-code audit of post-origination alignment of date/macro fields. No PSI, drift, alarm lag, refit back-test or early-warning test (0 hits). Note: "We therefore withdraw the earlier comparison of 2.96% versus 14.64%" — do not use the listing-abstract numbers. |
| 7 | Rahman, M.H. (2026), *Am. J. Data Science and Analytics* 7(1):280–316, 10.63125/mfv3c059 | DROP | "Results describe the synthetic portfolio only." Synthetic banks; quarterly AUC and PSI; no calibration timing. |
| 8a | Gao, Ding & Pan (2022), *Computing and Informatics* 41(5):1260–1283, 10.31577/cai_2022_5_1260 | CITE (supports "lag = label maturation") | "…the true labels can be available within a few months or a few years after making a prediction." Uses LendingClub 36-month loans 2007–2016 ("We set ∆t̃max = 37"). Online learning, not monitoring. |
| 8b | Gao & Ding (2022), IEEE ICNSC, 10.1109/ICNSC55942.2022.10004167 | CITE (weak) | "However, in many cases, the ground truth labels become available with a non-negligible delay." Abstract only; LendingClub use NOT verified. |
| 9 | Skoglund (2017), *J. Risk Management in Financial Institutions* 10(2):177–195, 10.69554/ICHC6682 | CITE (background, C3) | "The main focus is on the models for credit risk term-structures, which are a particularly important component that banks are currently struggling with." Abstract only. |
| 10 | Siarka (2011), *Mathematical Economics* 7(14):213–228, https://dbc.wroc.pl/dlibra/publication/edition/18921/content (no DOI) | CITE (vintage EWS, qualitative) | "…it may serve as an early warning system in a situation where each month represented by the row of another color (see Figure 5) is above the profile of the previous month." No lag measurement. |
| 11 | Szepannek (2022), *Risks* 10(3):67, 10.3390/risks10030067 — title "An Overview on the Landscape of R Packages for Open Source Scorecard Modelling" | CITE (PSI = development vs OOT sample) | Preprint arXiv 2006.11835v2: "typically the population stability index (PSI) is computed between the (historical) development sample data and a more recent out-of-time (OOT) sample (where typically performance information is not yet available)." Published wording not read (MDPI 403) — check before quoting. |
| 12a | Foo, Chua, Chin & Kamal Firdaus (2017), Bank Negara Malaysia WP11/2017 "Logistic Regression Models for Malaysian Housing Loan Default Prediction" — the brief's citation/name order was wrong | DROP (unless a household/EM framing needs it) | "The rationale for only including borrowers with 12 months on book is to ensure sufficient data history to compute certain behavioural factors." 12 MOB is an inclusion filter, not an early-warning test. |
| 12b | Touvras (2024), degree thesis, Arcada UAS, "An Analytics Process for Forecasting Expected Credit Losses for the Lifetime of Loans" (Santander Nordic auto loans), https://www.theseus.fi/bitstream/handle/10024/860989/Touvras_Alexandros.pdf | CITE (optional; background for implications — early performance reforecasts lifetime EL) | "A second model that incorporates the early performance as input is trained to predict the expected losses at loan maturity." No alarm lag, no refit back-test, no pre-registration; PSI used for monitoring. Full text read (PDF from Nat). |
| — | Museba (2022); Alfauzan (2026); Castilla Reyes (2025); Klimowicz & Spirzewski (2021) | DROP | Online-learning / random-split / training-population studies; Alfauzan not found. None touches C1–C4. |

Result: **no OVERLAP** (Sufian and Touvras full texts read 2026-11-27; Bolelli still UNREAD). Query 6 (Nat) found no pre-registered confirmatory test of a month-N early-warning signal → C4 stands.

## LendingClub's own disclosures (SEC EDGAR, CIK 1409970; primary, quotes re-fetched and matched by us)
- 8-K Ex. 99.1 investor letter, **14 Oct 2016**: "Higher delinquencies are more evident in 2015 and early 2016 vintages, which coincides with
  an uptick in consumer indebtedness in the U.S." · "The credit policy was tightened in April 2016 to remove populations primarily
  characterized by borrowers with high indebtedness, an increased propensity to accumulate debt, and lower credit scores." · "Today we are
  announcing updated loss forecasts and changes to credit and interest rates…"
- 10-K fiscal 2016 (filed 2017-02-28): "While these observations were initially limited to pockets of underperformance in the higher risk
  segments in the first half of 2016, starting in the third quarter of 2016, this trend was observed across all grades…"
- 10-Q Q3 2017 (filed 2017-11-08): "This trend was subsequently observed across all loan grades in the third quarter of 2016…"
- 10-K fiscal 2017 (filed 2018-02-22): "The loans originated between the second half of 2015 through the third quarter of 2016 continue to
  season and are charging off at higher rates than loans originated in prior vintages."
- No primary sentence says charge-offs were "higher than expected" (only risk-factor boilerplate); the Nov 2017 earnings release has no such
  language. Do not write that LendingClub "announced losses above expectations".

**Why it matters (C1 framing):** the platform itself, with monthly delinquency data that the public file does not contain, flagged the
2015 and early-2016 vintages in October 2016 and had tightened credit from April 2016 — about eight months before the first month-12
A/E alarm of our as-of model (June 2017). Its vintage dating matches truth window (i) (first worse vintage 2015Q2) better than (ii).
This is an external benchmark, not a result of ours. It sharpens C1: the lag we measure is the cost of monitoring with *default labels*
at a fixed horizon; earlier performance data (delinquency) can be faster. The paper must not say that "a lender" could only know in 2017.

## NOVELTY VERDICT (revised after D1–D5, 2026-11-27)

Unchanged in substance; no D5 source is an OVERLAP.
- **Prior observation, cited, never claimed as ours:** "PSI stays quiet while defaults rise" and "ranking holds, level drifts" — Solozobov
  (2026), Shoeibi et al. (2026), Rahman & Tabassum (2026), the PSI critiques (Taplin & Hunt 2019; du Pisanie & Visagie 2020; Yurdakul &
  Naranjo 2020) and, in a footnote, the two GitHub projects. Never "first" or "for the first time" for these.
- **Contributions (not found in any source checked):**
  (1) point-in-time alarm lag with an information-restricted (as-of) model under two truth windows (17–26 months; under window (ii) the
      red alarm fires the month the outcome becomes knowable, so the lag ≈ label maturation). Closest: Gandy (2012) — simulated delay;
      Dasari (2026) and Gao et al. (2022) — name label delay but do not measure an alarm lag. External benchmark: LendingClub flagged the
      vintages from delinquencies in Oct 2016 (SEC filings) — report it.
  (2) look-ahead cost of standard out-of-time validation (ΔGini −3.76 [−4.05, −3.46]). Adjacent: Sufian et al. (2026, outcome maturity, full text); Digalakis et al. (2025) as an example of the funding-date convention.
  (3) refit on knowable outcomes widens the lifetime-EL back-test gap (1.18× → 1.27×, lower bound; 1.41× with a knowable tail).
      Background only: Skoglund (2017), Breeden & Vaskouski (2020).
  (4) the pre-registered month-6 early-warning signal fails its confirmatory specificity test. Nat's query 6 found no comparable test.
- Novelty level: moderate. Unread item that could still matter: Bolelli (thesis; Nat has not obtained it — no claims based on it).

## To do
- ~~Manual Google Scholar pass~~ — DONE by Nat 2026-11-27 (D5 above). Former list: "population stability index" + "concept drift"; "Lending Club" + "out-of-time" + "calibration"; "early warning"
  + "vintage" + "credit"; "label delay" + "credit scoring"; "expected credit loss" + "backtest".
- ~~LendingClub disclosures~~ — DONE (primary SEC filings above). Open: the CIO quarterly blog update referenced in the 7 Nov 2017 8-K (UNREAD).
- Bolelli thesis: UNREAD (not obtained). Touvras and Sufian: DONE (full texts, 2026-11-27).
- Check the UNSURE content points (Siddiqi PSI page; BCBS WP14 appendix tests; Tasche editors; Kelly 1999 findings; Breeden 2007 wording).

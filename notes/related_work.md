# Related work and novelty check (Step 1) — 2026-11-27

Every entry below was checked against an external record: Crossref metadata (title, year and first author match, and doi.org redirects to the
publisher), or the official page itself (paper/references_verified.csv, built by scripts/verify_references.py; 41/41 pass, 7 by a
documented manual check in paper/references_manual.csv). Summaries come from abstracts or official pages read on 2026-11-27, not from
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

## NOVELTY VERDICT

**The main claim as originally framed is not new.** "PSI stays green while realised defaults drift up on LendingClub" is already shown:
- informally and almost exactly, on the same Kaggle data, by two public GitHub projects that predate our repository (Oct 2026), one of which
  even dates the red alarm point in time ("visible from June 2017") and one of which back-tests 2015 expected loss ($234.5M vs $274.0M);
- on arXiv, by Shoeibi et al. (Sep 2026: ranking stable, probability-scale mismatch on LendingClub 2013–2016, locked protocol) and
  Solozobov (Apr 2026: PSI-type proxies give zero delta under concept drift on LendingClub, synthetic drift);
- in general terms, by the PSI critiques (Taplin & Hunt 2019; du Pisanie & Visagie 2020; Yurdakul & Naranjo 2020).
We found no peer-reviewed journal article with exactly our claim, but a referee will find the arXiv papers and very likely the GitHub
projects; "not in a journal" is not a defensible novelty claim.

**What we did not find anywhere** (peer-reviewed, arXiv or informal):
1. A pre-registered, point-in-time measurement of alarm lag with an information-set-restricted (as-of) model, reported under two truth
   windows (17–26 months; under the stricter window the red alarm fires the month the outcome becomes observable) — i.e. the lag decomposed
   into label maturation vs monitoring delay. (The GitHub project dates one alarm but does not measure lag from the first deteriorated vintage,
   does not restrict the model's information set, and does not vary the truth window.)
2. The look-ahead cost of standard out-of-time validation: the as-of model ranks worse than the reference model (ΔGini −3.76 [−4.05, −3.46]).
3. The refit result for lifetime expected loss: re-estimating the hazard on outcomes knowable at the reporting date *widens* the back-test gap
   (1.18× → 1.27×, a lower bound; 1.41× with a knowable tail), because knowable outcomes come from better vintages. (3JSaunders1 recalibrates
   the 12-month PD on 2014 and finds it does not close the gap; that is related but not the same mechanism or quantity.)
4. A confirmatory, pre-registered test of a month-6 early-warning signal on held-out 60-month loans that fails on specificity.

**Recommendation (Nat to decide before any drafting):** keep the paper, but move the headline. "PSI misses concept drift" becomes the
motivating, cited observation (Shoeibi et al.; Solozobov; Taplin & Hunt; plus the GitHub projects in a footnote). The contribution becomes
"how late can a lender know, and what does acting on what is knowable do to the loss forecast" — items 1–4 above — under pre-registration.
Novelty is then moderate, not high; QRD's benchmark/model-risk framing fits it better than a "new phenomenon" framing. Drafting stays
stopped until Nat decides.

## To do (before drafting)
- Manual Google Scholar pass on: "population stability index" + "concept drift"; "Lending Club" + "out-of-time" + "calibration"; "early warning"
  + "vintage" + "credit"; "label delay" + "credit scoring"; "expected credit loss" + "backtest".
- Primary-source check of LendingClub's own disclosure that 2015–16 charge-offs exceeded expectations (Nov 2017; SEC filings) — an external
  "truth date" for when the lender itself noticed. Reported by the search agent from secondary pages only; not yet verified.
- Check the UNSURE content points (Siddiqi PSI page; BCBS WP14 appendix tests; Tasche editors; Kelly 1999 findings; Breeden 2007 wording).

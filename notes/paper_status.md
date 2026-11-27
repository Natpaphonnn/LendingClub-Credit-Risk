# Paper status (branch paper-2026)

Targets: QRD 2027 (paper due 20 Dec 2026) and FIRN 2027 Household Finance (due 20 Dec 2026 23:59 AEDT = 19:59 Thailand).
Internal freeze 17 Dec 2026. Venue rules and strategy: notes/venues_2026.md. Nat submits; Claude never submits, registers or emails.

## Already public (all non-peer-reviewed)
| What | Where | Date |
|---|---|---|
| Medium article "The alarm that never rang" | https://medium.com/@natpaphon.nukhunthod/the-alarm-that-never-rang-043d13f0ee20 | 2026-11-23 |
| LinkedIn post (short demo video; links in first comment) | Nat's LinkedIn profile | 2026-11-23 |
| Interactive demo (GitHub Pages) | https://natpaphonnn.github.io/LendingClub-Credit-Risk/ | 2026-11-22 |
| Public code repository | https://github.com/Natpaphonnn/LendingClub-Credit-Risk | public since 2026-11-22 |
| Thai social figures (fig1–4_th) | in the repo; posting on Facebook/LinkedIn — Nat to confirm | 2026-11-25 |

None of these is a journal article, working-paper series entry, or conference proceeding, and none was peer reviewed. The paper therefore
counts as unpublished for both venues. Both venues forbid submitting work published or (conditionally) accepted at a journal: nothing is.
FIRN eligibility of independent researchers and of this point was asked by email (Nat, 2026-11-27) — wait for the reply before FIRN submission.

## Public statements that the paper words more precisely (posts are NOT edited; Nat decides on any correction)
Checked against notes/07_article_draft.md (the text published on Medium — Nat to confirm no later edits on Medium), the demo
(reports/demo_screens/demo_text.txt) and the cover image. The LinkedIn post text is not in the repo (Nat to check it).

| Public statement | Where | Paper wording | Severity |
|---|---|---|---|
| A/E by month 12 "climbed from 0.93 … to 1.46" | Medium §7 | Reference model (labels matured ~2017, look-ahead): from 0.93 (2014Q1), peaked at 1.46 (2016Q3), ended at 1.41 (2017Q3). Point-in-time (as-of) model: 1.02 → max 1.41 | imprecise (model not named; peak read as endpoint) |
| "1.46× expectation … at the worst vintage (2016Q3)" | demo, cover | same as above — correct as a peak, but the model is the look-ahead reference | minor |
| PSI "at or below 0.06" / "max 0.057" for the champion; scorecard amber in 2018 because applicants improved | Medium §8, demo, cover | correct for the champion; paper adds the as-of model's max 0.075 and keeps the scorecard amber (0.11–0.12) | accurate; paper adds detail |
| "$232 million predicted vs $274 million realised (1.18×)"; lifetime ECL "$201 million" | Medium §10 | already distinguished in the article ($232.4m = undiscounted expected loss at origination, backtest basis; $200.6m = lifetime ECL). No "$232M lifetime ECL" statement found | accurate |
| "26 months after the first worse loans … 687,800 loans booked meanwhile" | demo, cover | true under truth window (i) (2012-09..2013-12). Under the as-of model's own development window (ii) the first worse vintage is 2016Q1: yellow 17 months, red 20 months after it started; red fires the month that vintage's outcome becomes knowable; 461,435 loans to the yellow alarm (reports/paper/alarm_lag_truth_windows.md) | incomplete (one window shown as the answer) |
| "about two years after the first worse loans" (with the 1.2× definition and "18 months of that is the observation window") | Medium §8 | as above; the article states the definition but not window (ii) | incomplete |

## Milestones (revised 2026-11-27: Nat in a hackathon 11–13 Dec, unavailable)
| Date | Milestone | Status |
|---|---|---|
| 27 Nov | branch paper-2026; venues note (375cfd1); Step 0 inventory; Step 1 related work + novelty (revised after D1–D5) | done |
| 3 Dec | if 6 Dec is at risk, tell Nat what to cut (never lower quality to make the date) | — |
| **6 Dec** | full draft WITH all figures (figures first, then text) | figures done 27 Nov (4 vector PDFs); text: all sections drafted |
| **10 Dec** | venue versions ready: QRD, FIRN, Bocconi; **Nat uploads Bocconi on 10 Dec** (after checking the CEPR page himself) | — |
| 11–13 Dec | Claude runs gates a–f alone; every issue logged in this file (do not wait for Nat) | — |
| 14–16 Dec | Nat's final read + remaining gates | — |
| 17 Dec | FREEZE — final PDFs, commit hash, submission sheets | — |
| 20 Dec | Nat submits QRD and FIRN (FIRN 23:59 AEDT = 19:59 Thailand) | — |

Length: no page target (Nat, 27 Nov). Write what the evidence needs; full numeric tables go to the appendix; report the page count.

## Decisions (Nat, 2026-11-27)
- Remote branch paper-2026 deleted; work locally; push nothing from paper-2026 until Nat says so after the freeze.
- F2: drift size from the champion (named, look-ahead stated; "peaked at 1.46 (2016Q3) and ended at 1.41"); timing from as-of only; both in one table.
- F3: "no PSI alarm on the monitored score; the one amber reading reflects improving borrowers"; table of max PSI per score.
- F4: option (a) — PREREG amendment A1 (af84b16) then descriptive lag under both truth windows; report both; Nat sees numbers + wording first.
- F5: $232.4m = undiscounted expected loss at origination (backtest basis); $200.6m = lifetime ECL; say what each ratio compares.
- F1, F6–F12: as proposed in notes/paper_inventory.md.

## Gate d (redefined, Nat 2026-11-27 — chktex is not on Homebrew; no TeX Live/BasicTeX)
Gate d passes when all four hold for every paper/**/main.tex:
1. `tectonic -X compile main.tex --keep-logs` finishes and main.log has no Warning / Underfull / Overfull / undefined lines
   (the infwarerr package banner is not a warning).
2. `aspell --lang=en_GB --mode=tex --add-tex-command="citep p" --add-tex-command="citet p" --add-tex-command="texttt p" --add-tex-command="url p" --personal=$PWD/paper/aspell_words.pws list < main.tex` prints nothing
   (the personal list holds names, acronyms and verbatim US spellings inside quotations, e.g. "characterized" from the SEC filing).
3. `python3 scripts/check_tex.py` reports 0 failures: straight quotes, " -- " misuse, missing ~ before \ref/\eqref/\cite/\citep,
   doubled words, unbalanced braces, undefined \ref. Sentences over 30 words are WARN only; verbatim quotations may exceed it.
4. Every figure and table is referenced in the text (check_tex.py extension, to add when figures go in).

## Draft progress (2026-11-27)
- paper/core/main.tex: all sections drafted (Intro, Related work, Data, Method, Results 5.1–5.4, Limitations, Implications, Conclusion,
  appendices: pre-registration record, reproducibility). 14 pages incl. 5 generated tables and 48 references; no figures yet.
- Tables: paper/tables/make_tables.py (sources: committed results only); check_paper_numbers.py regenerates and diffs them.
- Bibliography: scripts/make_bib.py (doi.org BibTeX for DOI references; paper/references_manual.bib for URL-only), only VERIFIED keys.
- Gates now: numbers PASS (101 rows + tables), references 57/57, check_tex 0 failures (2 WARN = verbatim SEC quotes), aspell clean,
  tectonic build with no warnings.
- Figures (27 Nov): paper/figures/make_figures.py → fig_rank_level, fig_psi_bands, fig_timeline, fig_ecl (vector PDF; palette validated with
  the dataviz validator: categorical blue/orange/aqua PASS, aqua < 3:1 → direct labels + own line style; ordinal blue ramp PASS;
  every series also differs by line style/marker for greyscale). Regenerated byte-identical; check_paper_numbers.py runs the check.
- Page count after figures: 16 (main text ≈ 11 pages; tables, references and appendices included).
- To do for 6 Dec: appendix full numbers table, sentence-length pass (QRD: mostly ≤ 20 words), internal review of each section.

## Internal review log (2026-11-27, after figures)
- Fixed: alarm-line style unified (red heavier than amber) in all figures; band convention 1 = riskiest fifth everywhere.
- Fixed: §5.3 sentence order after the F2 rewording ("It came about 8 months…" pointed at the snapshot); Figure 3 caption still said
  "delinquency data that the public file does not contain" → F2 wording; lag table "+0" → "0"; long SR issuer names shortened in
  citations (full names kept in the bib title); journal-issue years for Emekter (2015), Di Maggio & Yao (2021), de Roure et al. (2022).
- Sentence pass: main text 237 sentences, 30 over 20 words before → split 20 of them; the rest are Nat-approved text (abstract, §5.3)
  or verbatim SEC quotations.
- Appendix full tables: monitoring table moved from §5.2 to Appendix B (it duplicated Figures 1b/2a); added band table, ECL by quarter
  and band, and the full numbers table (generated from numbers_map.csv). Page count 21 (main text ≈ 11).
- ~~Open for Nat: af84b16 only on the local branch~~ → decided (below).

## Decision: publishing the amendment (Nat, 2026-11-27) — option 1, at the FREEZE
- On 17 Dec, after Nat's final read and **only after Nat's explicit go**: push branch paper-2026 and an annotated tag `prereg-A1` → af84b16.
- "Original PREREG tag": none exists (no tags locally or on the remote, checked 2026-11-27). Proposal for Nat at the freeze: annotated tags
  `prereg-phase1` → 652b889, `prereg-phase2` → 1203ada, `prereg-E1-E5` → 4562602 (all three commits are already on the public main);
  create only if Nat agrees.
- Before any push: audit the branch history (no data files, no PDFs from paper/sources_private/, no secrets, no absolute paths) and write
  the result to notes/push_audit.md.
- Paper (Appendix A and every venue version that keeps the link): cite the tag URL
  https://github.com/Natpaphonnn/LendingClub-Credit-Risk/tree/prereg-A1 and state that commit dates are recorded by the author; the
  amendment's content and order can be checked from the history. The URL resolves only after the 17 Dec push → freeze checklist item.
- AsianFA version (later, double-blind): remove the GitHub link and the author name; write "repository link withheld for blind review".

## Venue versions (2026-11-27) — same results, framing only
- Shared sections: paper/sections/{related,data,method,results_rank,results_psi,results_lag,results_ecl,limitations,appendix}.tex.
  Venue files (paper/qrd, paper/firn, paper/bocconi; plus paper/core as the neutral version) hold only abstract, introduction,
  implications and conclusion. All checks expand the shared sections (scripts/texexpand.py).
- QRD (risk modelling / model validation): benchmark comparison in the abstract and intro; "Implications for monitoring design and model
  validation"; present tense; 6 of 85 own sentences over 20 words after the pass. Abstract 245 words.
- FIRN (household credit fragility in FinTech lending): leads with repayment worsening in every risk group; ECL back-test moved to
  Appendix C ("operational detail"); discussion "What the timing means for borrowers and lenders"; no claims about why repayment
  worsened (LendingClub's own attribution quoted). Abstract 249 words.
- Bocconi (non-bank intermediation): opens with how late a non-bank lender can know and how much it lends meanwhile; results ordered lag
  → stability → ranking → ECL; implications for intermediaries and their funders. Abstract 239 words.
- Wording tightened in all versions: "credit priced for a risk that no longer held" → "approved and priced on evidence that had not caught
  up" (LendingClub also changed rates in 2016 — the stronger claim was not supported); FIRN "the lender's monitoring stayed quiet" →
  "an input-stability monitor stayed quiet" (the lender itself noticed in Oct 2016).
- Gates on all four: numbers PASS; check_tex 0 failures (8 WARN = the two verbatim SEC quotations × 4); aspell clean; tectonic 0 warnings;
  each 21 pages (main text ≈ 11).

# Alarm lag under two truth windows — descriptive, added for the paper (PREREG amendment A1, notes/12)

As-of model alarms (asof_model.json): yellow = first A/E12 > 1.10 (2015Q4, knowable 2017-06); red = first A/E12 > 1.25 (2016Q1, knowable 2017-09). Deteriorated vintage = MOB-12 default rate ≥ 1.2 × the window rate. 36-month individual loans. Truth knowable = issue-quarter end + 18 months. Loans = Σ n from the first worse vintage through the quarter the alarm became knowable.

## (i) reference 2012-09..2013-12

- window MOB-12 rate 3.859% → threshold 4.631%
- first worse vintage **2015Q2** (MOB-12 4.696%), starts 2015-04, truth knowable 2016-12
- deteriorated quarters: 2015Q2, 2015Q4, 2016Q1, 2016Q2, 2016Q3, 2016Q4, 2017Q1, 2017Q2, 2017Q3
- yellow alarm (2017-06): **26 months** after the first worse vintage started; +6 months vs its truth-knowable date; loans 2015Q2_to_2017Q2: **687,800**
- red alarm (2017-09): **29 months** after the first worse vintage started; +9 months vs its truth-knowable date; loans 2015Q2_to_2017Q3: **768,328**

## (ii) as-of development 2012-09..2013-06 (train + validation, n-weighted)

- window MOB-12 rate 4.087% → threshold 4.905%
- first worse vintage **2016Q1** (MOB-12 5.364%), starts 2016-01, truth knowable 2017-09
- deteriorated quarters: 2016Q1, 2016Q2, 2016Q3, 2016Q4, 2017Q1, 2017Q2, 2017Q3
- yellow alarm (2017-06): **17 months** after the first worse vintage started; -3 months vs its truth-knowable date; loans 2016Q1_to_2017Q2: **461,435**
- red alarm (2017-09): **20 months** after the first worse vintage started; +0 months vs its truth-knowable date; loans 2016Q1_to_2017Q3: **541,963**

## (ii-t) as-of train only 2012-09..2013-03

- window MOB-12 rate 4.144% → threshold 4.973%
- first worse vintage **2016Q1** (MOB-12 5.364%), starts 2016-01, truth knowable 2017-09
- deteriorated quarters: 2016Q1, 2016Q2, 2016Q3, 2016Q4, 2017Q1, 2017Q2, 2017Q3
- yellow alarm (2017-06): **17 months** after the first worse vintage started; -3 months vs its truth-knowable date; loans 2016Q1_to_2017Q2: **461,435**
- red alarm (2017-09): **20 months** after the first worse vintage started; +0 months vs its truth-knowable date; loans 2016Q1_to_2017Q3: **541,963**

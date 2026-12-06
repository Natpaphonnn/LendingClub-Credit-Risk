# Alarm lag under small threshold changes — descriptive, added for the paper (amendment A2, notes/13)

As-of model; amber = first quarter with A/E12 > a (strict); deterioration = month-12 default ≥ k × window rate. Lags in months from the first day of the first deteriorated vintage; 'vs knowable' = months after that vintage's month-12 outcome became knowable.

| window | k | a | first worse | its outcome knowable | first alarm vintage | alarm knowable | lag | vs knowable | loans to alarm |
|---|---|---|---|---|---|---|---|---|---|
| (i) | 1.15 | 1.05 | 2014Q4 | 2016-06 | 2015Q2 | 2016-12 | 26 | 6 | 651231 |
| (i) | 1.15 | 1.10 | 2014Q4 | 2016-06 | 2015Q4 | 2017-06 | 32 | 12 | 794389 |
| (i) | 1.15 | 1.15 | 2014Q4 | 2016-06 | 2015Q4 | 2017-06 | 32 | 12 | 794389 |
| (i) | 1.20 | 1.05 | 2015Q2 | 2016-12 | 2015Q2 | 2016-12 | 20 | 0 | 544642 |
| (i) | 1.20 | 1.10 | 2015Q2 | 2016-12 | 2015Q4 | 2017-06 | 26 | 6 | 687800 |
| (i) | 1.20 | 1.15 | 2015Q2 | 2016-12 | 2015Q4 | 2017-06 | 26 | 6 | 687800 |
| (i) | 1.25 | 1.05 | 2015Q4 | 2017-06 | 2015Q2 | 2016-12 | 14 | -6 | 406848 |
| (i) | 1.25 | 1.10 | 2015Q4 | 2017-06 | 2015Q4 | 2017-06 | 20 | 0 | 550006 |
| (i) | 1.25 | 1.15 | 2015Q4 | 2017-06 | 2015Q4 | 2017-06 | 20 | 0 | 550006 |
| (ii) | 1.15 | 1.05 | 2015Q4 | 2017-06 | 2015Q2 | 2016-12 | 14 | -6 | 406848 |
| (ii) | 1.15 | 1.10 | 2015Q4 | 2017-06 | 2015Q4 | 2017-06 | 20 | 0 | 550006 |
| (ii) | 1.15 | 1.15 | 2015Q4 | 2017-06 | 2015Q4 | 2017-06 | 20 | 0 | 550006 |
| (ii) | 1.20 | 1.05 | 2016Q1 | 2017-09 | 2015Q2 | 2016-12 | 11 | -9 | 318277 |
| (ii) | 1.20 | 1.10 | 2016Q1 | 2017-09 | 2015Q4 | 2017-06 | 17 | -3 | 461435 |
| (ii) | 1.20 | 1.15 | 2016Q1 | 2017-09 | 2015Q4 | 2017-06 | 17 | -3 | 461435 |
| (ii) | 1.25 | 1.05 | 2016Q1 | 2017-09 | 2015Q2 | 2016-12 | 11 | -9 | 318277 |
| (ii) | 1.25 | 1.10 | 2016Q1 | 2017-09 | 2015Q4 | 2017-06 | 17 | -3 | 461435 |
| (ii) | 1.25 | 1.15 | 2016Q1 | 2017-09 | 2015Q4 | 2017-06 | 17 | -3 | 461435 |

First red (A/E12 > 1.25, unchanged): 2016Q1 loans, knowable 2017-09.

## Knife-edges

- window (i), k = 1.15: 2014Q4 month-12 default 4.500% vs line 4.438% (ratio 1.166)
- window (i), k = 1.20: 2014Q4 month-12 default 4.500% vs line 4.631% (ratio 1.166)
- window (i), k = 1.15: 2015Q1 month-12 default 4.396% vs line 4.438% (ratio 1.139)
- window (i), k = 1.20: 2015Q2 month-12 default 4.696% vs line 4.631% (ratio 1.217)
- window (i), k = 1.25: 2015Q2 month-12 default 4.696% vs line 4.824% (ratio 1.217)
- window (i), k = 1.15: 2015Q3 month-12 default 4.562% vs line 4.438% (ratio 1.182)
- window (i), k = 1.20: 2015Q3 month-12 default 4.562% vs line 4.631% (ratio 1.182)
- window (i), k = 1.25: 2015Q4 month-12 default 4.899% vs line 4.824% (ratio 1.270)
- window (i), k = 1.25: 2017Q1 month-12 default 4.979% vs line 4.824% (ratio 1.290)
- window (ii), k = 1.15: 2014Q4 month-12 default 4.500% vs line 4.700% (ratio 1.101)
- window (ii), k = 1.15: 2015Q2 month-12 default 4.696% vs line 4.700% (ratio 1.149)
- window (ii), k = 1.15: 2015Q3 month-12 default 4.562% vs line 4.700% (ratio 1.116)
- window (ii), k = 1.15: 2015Q4 month-12 default 4.899% vs line 4.700% (ratio 1.199)
- window (ii), k = 1.20: 2015Q4 month-12 default 4.899% vs line 4.905% (ratio 1.199)
- window (ii), k = 1.20: 2017Q1 month-12 default 4.979% vs line 4.905% (ratio 1.218)
- window (ii), k = 1.25: 2017Q1 month-12 default 4.979% vs line 5.109% (ratio 1.218)
- window (ii), k = 1.25: 2017Q3 month-12 default 5.274% vs line 5.109% (ratio 1.290)
- A/E line a = 1.05: 2015Q1 A/E12 1.021 (knowable 2016-09)
- A/E line a = 1.10: 2015Q2 A/E12 1.093 (knowable 2016-12)
- A/E line a = 1.10: 2015Q3 A/E12 1.093 (knowable 2017-03)
- A/E line a = 1.15: 2015Q4 A/E12 1.160 (knowable 2017-06)

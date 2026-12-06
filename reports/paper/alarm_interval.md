# Sampling interval for the alarm date — descriptive, added for the paper (amendment A3, notes/14)

Parametric bootstrap, B = 10000, seed 20261206. Month-12 default counts ~ Binomial(n, observed rate) per quarter; the as-of expected count is held fixed; window rates resampled the same way. Quarters and loans independent: default correlation is ignored, so the intervals are too narrow (sampling noise only). Lines: deterioration k = 1.2, amber A/E > 1.10, red A/E > 1.25.

## Window (i)
- first deteriorated vintage: {'2014Q4': 0.1262, '2015Q1': 0.0089, '2015Q2': 0.6064, '2015Q3': 0.0234, '2015Q4': 0.2318, '2016Q1': 0.0033}
- amber alarm vintage: {'2015Q2': 0.3615, '2015Q3': 0.2222, '2015Q4': 0.4163}
- red alarm vintage: {'2016Q1': 0.9984, '2016Q2': 0.0016}
- lag (months, first day of first deteriorated vintage → amber knowable): median 20, 95% interval [17, 32] (n = 10000)
- point result reproduced (same first worse vintage and amber on 2015Q4): 19.6% of replicates

## Window (ii)
- first deteriorated vintage: {'2014Q4': 0.0013, '2015Q2': 0.0485, '2015Q3': 0.0009, '2015Q4': 0.437, '2016Q1': 0.5123}
- amber alarm vintage: {'2015Q2': 0.3615, '2015Q3': 0.2222, '2015Q4': 0.4163}
- red alarm vintage: {'2016Q1': 0.9984, '2016Q2': 0.0016}
- lag (months, first day of first deteriorated vintage → amber knowable): median 17, 95% interval [11, 20] (n = 10000)
- point result reproduced (same first worse vintage and amber on 2015Q4): 21.6% of replicates

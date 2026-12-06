"""Amendment A3 (notes/14_prereg_amendment_alarm_interval.md) — descriptive, added for the paper.

Binomial sampling interval for the alarm date and lag, from committed quarterly aggregates only (no row-level data).
Usage: .venv/bin/python -I src/paper/alarm_interval.py → reports/paper/alarm_interval.{json,md}
"""
import json
import re
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "reports" / "paper"
B, SEED, K, A_AMBER, A_RED = 10_000, 20261206, 1.2, 1.10, 1.25
mon = json.loads((ROOT / "reports" / "phase1" / "monitoring.json").read_text())
asof = json.loads((ROOT / "reports" / "phase4" / "asof_model.json").read_text())
lag = json.loads((ROOT / "reports" / "paper" / "alarm_lag_truth_windows.json").read_text())["results"]
sel = (ROOT / "reports" / "phase1" / "scorecard_selection.md").read_text()
n_i = int(re.search(r"train n=([\d,]+)", sel).group(1).replace(",", ""))
r_i, r_ii = lag[0]["window_MOB12_rate"], lag[1]["window_MOB12_rate"]
assert lag[0]["window"].startswith("(i)") and lag[1]["window"].startswith("(ii)")

q = [r for r in mon if r["issue_q"] >= "2014Q1" and r["def12_rate"] is not None]
Q = [r["issue_q"] for r in q]
n = np.array([r["n"] for r in q])
p = np.array([r["def12_rate"] for r in q])
known = {r["issue_q"]: r["known_MOB12"] for r in q}
cols = asof["monitoring"]
am = {cols["issue_q"][i]: {"n": cols["n"][i], "pd": cols["mean PD12 %"][i] / 100, "knowable": cols["knowable"][i]}
      for i in range(len(cols["issue_q"])) if isinstance(cols["A/E12"][i], float) and cols["A/E12"][i] == cols["A/E12"][i]}
assert all(am[x]["n"] == n[Q.index(x)] for x in am)               # same loans in both files
E = np.array([am[x]["n"] * am[x]["pd"] if x in am else np.nan for x in Q])   # as-of expected count, held fixed

# point check: reproduce the committed results before resampling
ae_pt = n * p / E
assert abs(ae_pt[Q.index("2015Q4")] - 1.160) < 1e-3 and abs(ae_pt[Q.index("2015Q2")] - 1.093) < 1e-3

rng = np.random.default_rng(SEED)
D = rng.binomial(n, p, size=(B, len(Q)))
ri = rng.binomial(n_i, r_i, size=B) / n_i
rii = (rng.binomial(asof["n_train"], asof["train_bad12"], size=B) + rng.binomial(asof["n_valid"], asof["valid_bad12"], size=B)) \
    / (asof["n_train"] + asof["n_valid"])
rate, ae = D / n, D / E


def months(a, b):
    ya, ma = map(int, a.split("-")); yb, mb = map(int, b.split("-"))
    return (yb - ya) * 12 + mb - ma


def qstart(x):
    return f"{x[:4]}-{3 * (int(x[-1]) - 1) + 1:02d}"


res = {"B": B, "seed": SEED, "status": "descriptive, added for the paper (amendment A3); binomial noise only, ignores default correlation",
       "n_window_i": n_i}
for name, rw in (("(i)", ri), ("(ii)", rii)):
    first_worse, amber_q, red_q, lags = [], [], [], []
    for b in range(B):
        worse = np.where(rate[b] >= K * rw[b])[0]
        fw = Q[worse[0]] if len(worse) else None
        amb = next((Q[j] for j in range(len(Q)) if Q[j] in am and ae[b, j] > A_AMBER), None)
        red = next((Q[j] for j in range(len(Q)) if Q[j] in am and ae[b, j] > A_RED), None)
        first_worse.append(fw); amber_q.append(amb); red_q.append(red)
        if fw and amb:
            lags.append(months(qstart(fw), am[amb]["knowable"]))
    lags = np.array(lags)
    point_fw = lag[0 if name == "(i)" else 1]["first_worse_vintage"]
    res[name] = {
        "first_worse_share": {k: v / B for k, v in sorted(Counter(first_worse).items(), key=lambda t: str(t[0]))},
        "amber_vintage_share": {k: v / B for k, v in sorted(Counter(amber_q).items(), key=lambda t: str(t[0]))},
        "red_vintage_share": {k: v / B for k, v in sorted(Counter(red_q).items(), key=lambda t: str(t[0]))},
        "lag_months_median": float(np.median(lags)), "lag_months_p2_5": float(np.percentile(lags, 2.5)),
        "lag_months_p97_5": float(np.percentile(lags, 97.5)), "n_with_lag": int(len(lags)),
        "point_reproduced_share": float(np.mean([(fw == point_fw and amb == "2015Q4") for fw, amb in zip(first_worse, amber_q)])),
    }

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "alarm_interval.json").write_text(json.dumps(res, indent=1))
md = ["# Sampling interval for the alarm date — descriptive, added for the paper (amendment A3, notes/14)\n",
      f"Parametric bootstrap, B = {B}, seed {SEED}. Month-12 default counts ~ Binomial(n, observed rate) per quarter; the as-of expected "
      "count is held fixed; window rates resampled the same way. Quarters and loans independent: default correlation is ignored, so the "
      "intervals are too narrow (sampling noise only). Lines: deterioration k = 1.2, amber A/E > 1.10, red A/E > 1.25.\n"]
for w in ("(i)", "(ii)"):
    r = res[w]
    md += [f"## Window {w}", f"- first deteriorated vintage: {r['first_worse_share']}",
           f"- amber alarm vintage: {r['amber_vintage_share']}", f"- red alarm vintage: {r['red_vintage_share']}",
           f"- lag (months, first day of first deteriorated vintage → amber knowable): median {r['lag_months_median']:.0f}, "
           f"95% interval [{r['lag_months_p2_5']:.0f}, {r['lag_months_p97_5']:.0f}] (n = {r['n_with_lag']})",
           f"- point result reproduced (same first worse vintage and amber on 2015Q4): {100 * r['point_reproduced_share']:.1f}% of replicates", ""]
(OUT / "alarm_interval.md").write_text("\n".join(md))
print("\n".join(md))

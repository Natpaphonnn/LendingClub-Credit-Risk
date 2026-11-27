"""PREREG amendment A1 (notes/12_prereg_amendment_paper.md) — descriptive, added for the paper.

Alarm lag of the as-of model under two truth windows. Committed aggregates only (no row-level data).
Usage: .venv/bin/python -I src/paper/alarm_lag.py
Output: reports/paper/alarm_lag_truth_windows.{json,md}
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "reports" / "paper"
mon = pd.DataFrame(json.loads((ROOT / "reports" / "phase1" / "monitoring.json").read_text()))
asof = json.loads((ROOT / "reports" / "phase4" / "asof_model.json").read_text())

# one MOB-12 definition across both files (checked before the amendment was written)
am = pd.DataFrame(asof["monitoring"]).dropna(subset=["bad12 %"]).merge(mon[["issue_q", "def12_rate"]], on="issue_q")
assert (am["bad12 %"] - 100 * am.def12_rate).abs().max() < 1e-6

r_i = (mon.def12_rate / mon.def12_vs_train).dropna()
assert r_i.max() - r_i.min() < 1e-9
windows = {
    "(i) reference 2012-09..2013-12": float(r_i.iloc[0]),
    "(ii) as-of development 2012-09..2013-06 (train + validation, n-weighted)":
        (asof["n_train"] * asof["train_bad12"] + asof["n_valid"] * asof["valid_bad12"]) / (asof["n_train"] + asof["n_valid"]),
    "(ii-t) as-of train only 2012-09..2013-03": asof["train_bad12"],
}
alarms = {"yellow": asof["first_amber"], "red": asof["first_red"]}
assert alarms["yellow"] == {"issue_q": "2015Q4", "knowable": "2017-06"} and alarms["red"] == {"issue_q": "2016Q1", "knowable": "2017-09"}


def months(a, b):
    return (b.year - a.year) * 12 + b.month - a.month


q = mon[(mon.issue_q >= "2014Q1") & mon.def12_rate.notna()].reset_index(drop=True)
res = []
for name, r in windows.items():
    worse = q[q.def12_rate >= 1.2 * r]
    F = worse.iloc[0]
    start = pd.Period(F.issue_q, "Q").start_time
    truth_known = pd.Timestamp(F.known_MOB12)
    row = {"window": name, "window_MOB12_rate": r, "threshold_1.2x": 1.2 * r, "first_worse_vintage": F.issue_q,
           "first_worse_rate": float(F.def12_rate), "first_worse_start": start.strftime("%Y-%m"),
           "first_worse_truth_knowable": truth_known.strftime("%Y-%m"),
           "deteriorated_quarters": list(worse.issue_q)}
    for a, al in alarms.items():
        k = pd.Timestamp(al["knowable"])
        alarm_q = str(pd.Period(k, "Q"))
        row[f"{a}_alarm_knowable"] = al["knowable"]
        row[f"lag_months_start_to_{a}"] = months(start, k)
        row[f"lag_months_truth_to_{a}"] = months(truth_known, k)
        row[f"loans_issued_{F.issue_q}_to_{alarm_q}_({a})"] = int(mon[(mon.issue_q >= F.issue_q) & (mon.issue_q <= alarm_q)].n.sum())
    res.append(row)

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "alarm_lag_truth_windows.json").write_text(json.dumps({"amendment": "notes/12_prereg_amendment_paper.md (A1)",
                                                             "status": "descriptive, added for the paper", "results": res}, indent=1))
md = ["# Alarm lag under two truth windows — descriptive, added for the paper (PREREG amendment A1, notes/12)\n",
      "As-of model alarms (asof_model.json): yellow = first A/E12 > 1.10 (2015Q4, knowable 2017-06); red = first A/E12 > 1.25 (2016Q1, "
      "knowable 2017-09). Deteriorated vintage = MOB-12 default rate ≥ 1.2 × the window rate. 36-month individual loans. "
      "Truth knowable = issue-quarter end + 18 months. Loans = Σ n from the first worse vintage through the quarter the alarm became knowable.\n"]
for r in res:
    md.append(f"## {r['window']}\n")
    md += [f"- window MOB-12 rate {100*r['window_MOB12_rate']:.3f}% → threshold {100*r['threshold_1.2x']:.3f}%",
           f"- first worse vintage **{r['first_worse_vintage']}** (MOB-12 {100*r['first_worse_rate']:.3f}%), starts {r['first_worse_start']}, "
           f"truth knowable {r['first_worse_truth_knowable']}",
           f"- deteriorated quarters: {', '.join(r['deteriorated_quarters'])}"]
    for a in alarms:
        lk = [k for k in r if k.startswith("loans_issued") and k.endswith(f"({a})")][0]
        md.append(f"- {a} alarm ({r[f'{a}_alarm_knowable']}): **{r[f'lag_months_start_to_{a}']} months** after the first worse vintage started; "
                  f"{r[f'lag_months_truth_to_{a}']:+d} months vs its truth-knowable date; loans {lk[len('loans_issued_'):-len(f'_({a})')]}: "
                  f"**{r[lk]:,}**")
    md.append("")
(OUT / "alarm_lag_truth_windows.md").write_text("\n".join(md))
print("\n".join(md))

"""Amendment A2 (notes/13_prereg_amendment_threshold_sensitivity.md) — descriptive, added for the paper.

Alarm lag of the as-of model under small changes of the deterioration line (k) and the A/E amber line (a). Committed aggregates only.
Usage: python3 src/paper/threshold_sensitivity.py  → reports/paper/threshold_sensitivity.{json,md}
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "reports" / "paper"
mon = json.loads((ROOT / "reports" / "phase1" / "monitoring.json").read_text())
lag = json.loads((ROOT / "reports" / "paper" / "alarm_lag_truth_windows.json").read_text())["results"]
cols = json.loads((ROOT / "reports" / "phase4" / "asof_model.json").read_text())["monitoring"]
asof = [{k: cols[k][i] for k in cols} for i in range(len(cols["issue_q"]))]
asof = [r for r in asof if isinstance(r["A/E12"], float) and r["A/E12"] == r["A/E12"]]       # drop NaN (immature quarters)
RATES = {"(i)": lag[0]["window_MOB12_rate"], "(ii)": lag[1]["window_MOB12_rate"]}
assert lag[0]["window"].startswith("(i)") and lag[1]["window"].startswith("(ii)")
K, A = (1.15, 1.20, 1.25), (1.05, 1.10, 1.15)


def ym(s):
    y, m = map(int, s.split("-"))
    return y, m


def months(a, b):
    (ya, ma), (yb, mb) = ym(a), ym(b)
    return (yb - ya) * 12 + mb - ma


def qstart(q):
    return f"{q[:4]}-{3 * (int(q[-1]) - 1) + 1:02d}"


def alarm_q(knowable):
    y, m = ym(knowable)
    return f"{y}Q{(m - 1) // 3 + 1}"


q14 = [r for r in mon if r["issue_q"] >= "2014Q1" and r["def12_rate"] is not None]
rows = []
for w, r_w in RATES.items():
    for k in K:
        worse = [r for r in q14 if r["def12_rate"] >= k * r_w - 1e-15]
        F = worse[0] if worse else None
        for a in A:
            al = next((r for r in asof if r["A/E12"] > a), None)
            row = {"window": w, "k": k, "a": a, "first_worse": F["issue_q"] if F else None,
                   "first_worse_truth_knowable": F["known_MOB12"] if F else None,
                   "alarm_vintage": al["issue_q"] if al else None, "alarm_knowable": al["knowable"] if al else None}
            if F and al:
                row["lag_months_start_to_alarm"] = months(qstart(F["issue_q"]), al["knowable"])
                row["lag_months_truth_to_alarm"] = months(F["known_MOB12"], al["knowable"])
                aq = alarm_q(al["knowable"])
                row["loans_first_worse_to_alarm_quarter"] = sum(r["n"] for r in mon if F["issue_q"] <= r["issue_q"] <= aq)
            rows.append(row)

red = next(r for r in asof if r["A/E12"] > 1.25)
edges = []
for w, r_w in RATES.items():
    for r in q14:
        x = r["def12_rate"] / r_w
        for k in K:
            if abs(x - k) <= 0.05:
                edges.append({"type": "deterioration", "window": w, "k": k, "issue_q": r["issue_q"], "def12_pct": 100 * r["def12_rate"],
                              "line_pct": 100 * k * r_w, "ratio": x})
for r in asof:
    for a in A:
        if abs(r["A/E12"] - a) <= 0.03:
            edges.append({"type": "A/E", "a": a, "issue_q": r["issue_q"], "ae12": r["A/E12"], "knowable": r["knowable"]})

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "threshold_sensitivity.json").write_text(json.dumps({"amendment": "notes/13_prereg_amendment_threshold_sensitivity.md (A2)",
    "status": "descriptive, added for the paper", "window_rates": RATES, "grid": rows,
    "first_red": {"issue_q": red["issue_q"], "knowable": red["knowable"], "a": 1.25}, "knife_edges": edges}, indent=1))
md = ["# Alarm lag under small threshold changes — descriptive, added for the paper (amendment A2, notes/13)\n",
      "As-of model; amber = first quarter with A/E12 > a (strict); deterioration = month-12 default ≥ k × window rate. Lags in months "
      "from the first day of the first deteriorated vintage; 'vs knowable' = months after that vintage's month-12 outcome became knowable.\n",
      "| window | k | a | first worse | its outcome knowable | first alarm vintage | alarm knowable | lag | vs knowable | loans to alarm |",
      "|---|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    md.append(f"| {r['window']} | {r['k']:.2f} | {r['a']:.2f} | {r['first_worse'] or 'none'} | {r['first_worse_truth_knowable'] or '–'} | "
              f"{r['alarm_vintage'] or 'none'} | {r['alarm_knowable'] or '–'} | {r.get('lag_months_start_to_alarm', '–')} | "
              f"{r.get('lag_months_truth_to_alarm', '–')} | {r.get('loans_first_worse_to_alarm_quarter', '–')} |")
md += ["", f"First red (A/E12 > 1.25, unchanged): {red['issue_q']} loans, knowable {red['knowable']}.", "", "## Knife-edges", ""]
for e in edges:
    if e["type"] == "deterioration":
        md.append(f"- window {e['window']}, k = {e['k']:.2f}: {e['issue_q']} month-12 default {e['def12_pct']:.3f}% vs line {e['line_pct']:.3f}% "
                  f"(ratio {e['ratio']:.3f})")
    else:
        md.append(f"- A/E line a = {e['a']:.2f}: {e['issue_q']} A/E12 {e['ae12']:.3f} (knowable {e['knowable']})")
(OUT / "threshold_sensitivity.md").write_text("\n".join(md) + "\n")
print("\n".join(md))

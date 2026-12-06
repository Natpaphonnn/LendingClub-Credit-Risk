"""Paper figures (vector PDF), generated from committed results files only (aggregates; no row-level data).

Usage: .venv/bin/python -I paper/figures/make_figures.py           → writes paper/figures/fig_*.pdf
       .venv/bin/python -I paper/figures/make_figures.py --check   → regenerates in memory; exit 1 if a written figure differs
                                                                     or a source has uncommitted changes
Style: one y-axis per panel; categorical colours = validated slots (dataviz reference palette, light):
blue #2a78d6, orange #eb6834, aqua #1baf7a (aqua < 3:1 contrast → always paired with a direct label and its own line style);
ordinal bands = one-hue blue ramp (validated --ordinal). Every series also differs by line style / marker, so the figures read in greyscale.
"""
import io
import json
import re
import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "paper" / "figures"
SOURCES = {
    "monitoring": "reports/phase1/monitoring.json",
    "metrics": "reports/phase1/metrics.json",
    "asof": "reports/phase4/asof_model.json",
    "lag": "reports/paper/alarm_lag_truth_windows.json",
    "vintage": "reports/phase1/vintage.md",
    "ecl_md": "reports/phase2/ecl.md",
}
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
RAMP = ["#0d366b", "#1c5cab", "#2a78d6", "#5598e7", "#86b6ef"]           # band 1 (riskiest, darkest) … band 5 (safest)
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#898781", "#e1e0d9"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 8.5, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7, "legend.frameon": False,
    "axes.edgecolor": MUTED, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5,
    "lines.linewidth": 1.6, "lines.markersize": 4, "pdf.fonttype": 42, "figure.dpi": 100,
})


def load_md_table(path, heading):
    lines = (ROOT / path).read_text().splitlines()
    i = next(k for k, line in enumerate(lines) if line.startswith("#") and heading in line)
    tab = []
    for line in lines[i + 1:]:
        if line.startswith("|"):
            tab.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif tab:
            break
    return pd.DataFrame(tab[2:], columns=tab[0])


def asof_df():
    cols = json.loads((ROOT / SOURCES["asof"]).read_text())["monitoring"]
    return pd.DataFrame(cols)


def mon_df():
    return pd.DataFrame(json.loads((ROOT / SOURCES["monitoring"]).read_text()))


def mapped(value):
    """A number printed inside a figure must also be a 'value in paper' row of paper/numbers_map.csv."""
    import csv
    vals = {r["value in paper"] for r in csv.DictReader((ROOT / "paper" / "numbers_map.csv").open())}
    assert value in vals, f"figure number {value!r} is not in numbers_map.csv"
    return value


BAND_LABEL = {1: "1 riskiest fifth", 2: "2", 3: "3", 4: "4", 5: "5 safest fifth"}   # one convention everywhere: 1 = riskiest


def qpos(qs, ref):
    return [ref.index(q) for q in qs]


ALARM_STYLE = {"amber": {"linewidth": 0.8, "linestyle": (0, (2, 2))},   # one style in every figure: red heavier than amber
               "red": {"linewidth": 1.4, "linestyle": (0, (6, 2))}}


def hline(ax, y, label, x=None, va="bottom", dy=0.0):
    level = "red" if label.startswith("red") else "amber"
    ax.axhline(y, color=INK2, zorder=2, **ALARM_STYLE[level])
    if label:
        ax.text(ax.get_xlim()[0] if x is None else x, y + dy, " " + label, color=INK2, fontsize=6.5, va=va, ha="left")


def fig_rank_level():
    mon, am = mon_df(), asof_df()
    val_ks = json.loads((ROOT / SOURCES["metrics"]).read_text())["validation_2014"]["M2_lgbm"]["ks"]
    qs = list(mon.issue_q)
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 2.5))
    k = mon[mon.KS_M2.notna()]
    x = qpos(k.issue_q, qs)
    a.fill_between(x, 100 * k.KS_M2_lo, 100 * k.KS_M2_hi, color=BLUE, alpha=0.15, linewidth=0)
    a.plot(x, 100 * k.KS_M2, color=BLUE, marker="o", label="champion")
    a.set_xlim(-0.5, 15.5)
    a.set_ylim(15, 32)
    a.axvspan(max(x) + 0.5, 15.5, color=GRID, alpha=0.6, linewidth=0, zorder=0)
    a.text((max(x) + 0.5 + 15.5) / 2, 30.5, "outcomes not yet complete", ha="center", va="top", fontsize=6.5, color=INK2)
    hline(a, 0.9 * 100 * val_ks, "amber line: 0.9 × validation KS", x=3.6, va="top", dy=-0.4)
    a.set_title("(a) Ranking: KS, complete outcomes only")
    a.set_ylabel("KS × 100")
    e = mon[mon.AE12_M2.notna()]
    b.plot(qpos(e.issue_q, qs), e.AE12_M2, color=BLUE, marker="o", label="champion (look-ahead)")
    ea = am[am["A/E12"].notna()]
    b.plot(qpos(ea.issue_q, qs), ea["A/E12"], color=ORANGE, marker="s", linestyle=(0, (5, 2)), label="as-of model")
    b.axhline(1.0, color=MUTED, linewidth=0.8)
    b.set_xlim(-0.5, 15.5)
    b.set_ylim(0.85, 1.7)
    hline(b, 1.10, "amber 1.10")
    hline(b, 1.25, "red 1.25")
    b.set_title("(b) Level: month-12 actual / expected")
    b.set_ylabel("actual / expected")
    b.legend(loc="upper left")
    for ax in (a, b):
        ax.set_xticks(range(0, 16, 2), qs[0:16:2], rotation=45, ha="right")
        ax.set_xlabel("issue quarter")
    fig.tight_layout()
    return fig


def fig_psi_bands():
    mon, am = mon_df(), asof_df()
    qs = list(mon.issue_q)
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 2.6))
    a.plot(range(len(qs)), mon.PSI_M2, color=BLUE, marker="o", label="champion")
    a.plot(qpos(am.issue_q, qs), am.PSI, color=ORANGE, marker="s", linestyle=(0, (5, 2)), label="as-of model")
    a.plot(range(len(qs)), mon.PSI_M1, color=AQUA, marker="^", linestyle=(0, (1, 1.5)), label="scorecard")
    a.set_xlim(-0.5, len(qs) - 0.5)
    a.set_ylim(0, 0.30)
    hline(a, 0.10, "amber 0.10")
    hline(a, 0.25, "red 0.25", va="top")
    a.set_xticks(range(0, len(qs), 2), qs[0::2], rotation=45, ha="right")
    a.set_title("(a) PSI of each score")
    a.set_ylabel("PSI")
    a.set_xlabel("issue quarter")
    a.legend(loc="center left", bbox_to_anchor=(0.0, 0.62))
    v = load_md_table(SOURCES["vintage"], "Cumulative default at MOB 12")
    v = v[v.issue_q >= "2012Q4"]
    v = v[v["B1@12"] != "nan"]
    vq = list(v.issue_q)
    styles = ["-", (0, (5, 2)), (0, (3, 1.5, 1, 1.5)), (0, (1, 1.5)), "-"]
    marks = ["o", "s", "^", "D", "v"]
    for i, bnd in enumerate([1, 2, 3, 4, 5]):
        lab = "band " + BAND_LABEL[bnd]
        b.plot(range(len(vq)), v[f"B{bnd}@12"].astype(float), color=RAMP[i], linestyle=styles[i], marker=marks[i], markersize=3, label=lab)
    b.set_xticks(range(0, len(vq), 2), vq[0::2], rotation=45, ha="right")
    b.set_title("(b) Month-12 default by fixed score band")
    b.set_ylabel("defaulted by month 12 (%)")
    b.set_xlabel("issue quarter")
    b.legend(loc="upper left", ncol=2, fontsize=6.3)
    b.set_ylim(0, 15.5)
    fig.tight_layout()
    return fig


def fig_timeline():
    am = asof_df()
    lag = json.loads((ROOT / SOURCES["lag"]).read_text())["results"]
    am = am[am["A/E12"].notna()].copy()
    am["k"] = pd.to_datetime(am.knowable)
    fig, ax = plt.subplots(figsize=(6.5, 2.9))
    ax.plot(am.k, am["A/E12"], color=BLUE, marker="o")
    ax.set_title("As-of model: month-12 actual / expected, at the date each value is knowable")
    ax.axhline(1.0, color=MUTED, linewidth=0.8)
    ax.set_xlim(pd.Timestamp("2015-01-01"), pd.Timestamp("2019-06-01"))
    ax.set_ylim(0.8, 1.62)
    hline(ax, 1.10, "amber 1.10", x=pd.Timestamp("2018-09-01"))
    hline(ax, 1.25, "red 1.25", x=pd.Timestamp("2018-09-01"))
    starts = {r["window"][:4].strip(): pd.Timestamp(r["first_worse_start"]) for r in lag}
    first_alarm = pd.Timestamp(lag[0]["yellow_alarm_knowable"])
    for w, lab in (("(i)", "window (i)"), ("(ii)", "window (ii)")):
        t = starts[w]
        ax.axvline(t, color=INK2, linewidth=0.8, linestyle=(0, (2, 2)))
        ax.text(t, 0.82, f" first deteriorated\n vintage {w}, {t:%b %Y}", fontsize=6.3, color=INK2, va="bottom")
    ax.axvline(first_alarm, color=INK2, linewidth=0.6, linestyle=(0, (1, 2)))
    for r_, y in ((lag[0], 1.55), (lag[1], 1.45)):                     # brackets: first deteriorated vintage → first alarm
        t0 = pd.Timestamp(r_["first_worse_start"])
        loans = [v for k_, v in r_.items() if k_.startswith("loans_issued") and k_.endswith("(yellow)")][0]
        ax.annotate("", xy=(first_alarm, y), xytext=(t0, y), arrowprops={"arrowstyle": "<->", "color": INK, "linewidth": 0.8, "shrinkA": 0, "shrinkB": 0})
        ax.text(t0 + (first_alarm - t0) / 2, y + 0.012, f"{mapped(str(r_['lag_months_start_to_yellow']))} months · {mapped(f'{loans:,}')} loans",
                ha="center", va="bottom", fontsize=6.5, color=INK)
    tight = pd.Timestamp("2016-04-01")                                      # credit tightening reported in the same letter
    ax.plot([tight, tight], [1.12, 1.23], color=INK2, linewidth=0.9, linestyle=(0, (1, 1.5)))      # short marker, not a full line
    ax.plot([tight], [1.23], marker="v", color=INK2, markersize=3.5)
    ax.text(tight, 1.175, " LendingClub tightens\n credit, Apr 2016", fontsize=6.3, color=INK2, va="center", ha="left")
    lc = pd.Timestamp("2016-10-01")                                         # SEC 8-K investor letter, 14 Oct 2016
    ax.axvline(lc, color=ORANGE, linewidth=0.9, linestyle=(0, (1, 1.5)))
    ax.text(lc, 0.82, " LendingClub letter\n Oct 2016", fontsize=6.3, color=INK2, va="bottom", ha="left")
    a = am[am["A/E flag"] == "AMBER"].iloc[0]
    r = am[am["A/E flag"] == "RED"].iloc[0]
    ax.annotate(f"first amber: {a.issue_q} loans,\nknowable {a.k:%b %Y}", (a.k, a["A/E12"]), xytext=(16, -36), textcoords="offset points",
                fontsize=6.3, arrowprops={"arrowstyle": "-", "color": INK2, "linewidth": 0.6})
    ax.annotate(f"first red: {r.issue_q} loans,\nknowable {r.k:%b %Y}", (r.k, r["A/E12"]), xytext=(-84, 2), textcoords="offset points",
                fontsize=6.3, arrowprops={"arrowstyle": "-", "color": INK2, "linewidth": 0.6})
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.set_xlabel("calendar date (signal plotted when it could first be known)")
    ax.set_ylabel("actual / expected")
    fig.tight_layout()
    return fig


def fig_ecl():
    q = load_md_table(SOURCES["ecl_md"], "Backtest by issue quarter")
    bnd = load_md_table(SOURCES["ecl_md"], "Backtest by risk band")
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 2.4))
    x = range(len(q))
    w = 0.36
    a.bar([i - w / 2 - 0.01 for i in x], q["pred EL (undisc) $m"].astype(float), width=w, color=BLUE, label="expected loss at origination")
    a.bar([i + w / 2 + 0.01 for i in x], q["realised loss $m"].astype(float), width=w, color=ORANGE, hatch="////", edgecolor="white",
          linewidth=0, label="realised loss")
    a.set_xticks(list(x), list(q.issue_q))
    a.set_ylabel("$ million (undiscounted)")
    a.set_title("(a) 2015 vintage by issue quarter")
    a.legend(loc="upper left")
    a.grid(axis="x", visible=False)
    a.set_ylim(0, float(q["realised loss $m"].astype(float).max()) * 1.3)
    bnd = bnd.assign(paper_band=[6 - int(k) for k in bnd.band]).sort_values("paper_band")   # ecl.md: 1 = safest; paper: 1 = riskiest
    r = bnd["realised / predicted"].astype(float).tolist()
    b.bar(range(len(bnd)), r, width=0.6, color=BLUE)
    b.axhline(1.0, color=INK2, linewidth=0.8)
    for i, v in enumerate(r):
        b.text(i, v + 0.02, f"{v:.2f}", ha="center", fontsize=6.5, color=INK2)
    b.set_xticks(range(len(bnd)), [BAND_LABEL[k].replace(" ", "\n", 1) for k in bnd.paper_band])
    b.set_ylim(0, 1.7)
    b.set_ylabel("realised / expected")
    b.set_xlabel("risk band (champion PD fifths)")
    b.set_title("(b) Shortfall by risk band")
    b.grid(axis="x", visible=False)
    fig.tight_layout()
    return fig


FIGS = {"fig_rank_level.pdf": fig_rank_level, "fig_psi_bands.pdf": fig_psi_bands, "fig_timeline.pdf": fig_timeline, "fig_ecl.pdf": fig_ecl}


def render(fn):
    fig = fn()
    buf = io.BytesIO()
    fig.savefig(buf, format="pdf", metadata={"CreationDate": None, "ModDate": None, "Producer": None, "Creator": None})
    plt.close(fig)
    return buf.getvalue()


if __name__ == "__main__":
    check = "--check" in sys.argv
    bad = []
    for src in SOURCES.values():
        if subprocess.run(["git", "diff", "--quiet", "HEAD", "--", src], cwd=ROOT).returncode != 0:
            bad.append(f"source has uncommitted changes: {src}")
    for name, fn in FIGS.items():
        pdf = render(fn)
        if check:
            p = OUT / name
            if not p.exists() or p.read_bytes() != pdf:
                bad.append(f"figure differs from its sources: {name}")
        else:
            (OUT / name).write_bytes(pdf)
            print("wrote", OUT / name)
    for b in bad:
        print("FAIL", b)
    sys.exit(1 if bad else 0)

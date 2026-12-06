"""Gate a: every number in the paper comes from a committed results file — and still equals it.

paper/numbers_map.csv columns: claim | value in paper | source file | line/key | commit
- "line/key" is a Python expression evaluated with:
    d        = the parsed source (JSON → object; any other file → its text)
    month(s) = "2017-06" → "June 2017";  months_between("2016-10", "2017-06") → 8
    has(t,v) = v if text t occurs in the source, else error (for definitions quoted from a report or prereg)
    md(heading, row, col) = a cell from the first markdown table after a heading that contains `heading`
  and must return exactly the "value in paper" string.
- "source file" is a repo path, or https://raw.githubusercontent.com/<owner>/<repo>/<sha>/<path> for an external README
  (pinned to a commit; fetched at check time).
- "commit": for a repo file, the commit the value was taken from; the check fails if the file changed since then
  (git diff <commit> -- file). For an external source, the pinned SHA in its URL.

Then every numeric token in the paper's .tex files must appear among the tokens of some "value in paper"
(stand-alone years 1990–2030 and the standard names IFRS 9 / TFRS 9 / SR 11-7 / SR 26-2 excepted).
Usage: python3 scripts/check_paper_numbers.py [tex files…]   (default: every paper/**/main.tex)
Exit 1 on any failure.
"""
import csv
import datetime as dt
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from texexpand import active_mains, expand  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "paper" / "numbers_map.csv"
fails, warns = [], []


def load(src):
    if src.startswith("https://"):
        with urllib.request.urlopen(urllib.request.Request(src, headers={"User-Agent": "paper-number-check admin@example.com"}), timeout=30) as r:
            body = r.read()
        if body.startswith(b"%PDF"):                                   # e.g. BCBS d350: text via pdftotext, whitespace collapsed
            txt = subprocess.run(["pdftotext", "-", "-"], input=body, capture_output=True, check=True).stdout.decode("utf-8")
            return re.sub(r"\s+", " ", txt)
        return body.decode("utf-8")
    text = (ROOT / src).read_text()
    return json.loads(text) if src.endswith(".json") else text


def helpers(d):
    raw = d if isinstance(d, str) else json.dumps(d)

    def has(t, v):
        if t not in raw:
            raise ValueError(f"text not found: {t!r}")
        return v

    def md(heading, row, col):
        lines = raw.splitlines()
        i = next(k for k, line in enumerate(lines) if line.startswith("#") and heading in line)
        tab = []
        for line in lines[i + 1:]:
            if line.startswith("|"):
                tab.append([c.strip() for c in line.strip().strip("|").split("|")])
            elif tab:
                break
        head = tab[0]
        r = next(t for t in tab[2:] if t[0] == row)
        return r[head.index(col)]

    def month(s):
        return dt.datetime.strptime(s, "%Y-%m").strftime("%B %Y")

    def months_between(a, b):
        ya, ma = map(int, a.split("-")); yb, mb = map(int, b.split("-"))
        return (yb - ya) * 12 + mb - ma

    return {"d": d, "has": has, "md": md, "month": month, "months_between": months_between}


SIGN = r"(?:(?<![\w.])-)?(?<![A-Za-z0-9.])"   # a minus sign only when not glued to a word (month-12 is "12")
TOKEN = re.compile(r"\d{4}Q[1-4]|\d{4}-\d{2}(?!\d)|\d{4}--\d{2,4}(?!\d)|" + SIGN + r"\d{1,3}(?:,\d{3})+|" + SIGN + r"\d+(?:\.\d+)?")


def tokens(s):
    s = s.replace("−", "-").replace("$", "")
    return TOKEN.findall(s)


rows = list(csv.DictReader(MAP.open()))
allowed = set()
for r in rows:
    claim, val, src, key, commit = r["claim"], r["value in paper"], r["source file"], r["line/key"], r["commit"]
    try:
        if not src.startswith("https://"):
            if subprocess.run(["git", "diff", "--quiet", commit, "--", src], cwd=ROOT).returncode != 0:
                raise ValueError(f"{src} changed since {commit}")
        env = {"__builtins__": {"str": str, "int": int, "float": float, "abs": abs, "round": round, "min": min, "max": max,
                                "sum": sum, "len": len, "next": next, "range": range, "isinstance": isinstance, "sorted": sorted}}
        env.update(helpers(load(src)))                       # globals, so lambdas inside an expression can see d
        got = eval(key, env)  # noqa: S307 — expressions are repo-authored (numbers_map.csv)
        if str(got) != val:
            raise ValueError(f"source gives {got!r}, paper says {val!r}")
    except Exception as e:  # noqa: BLE001
        fails.append(f"MAP  {claim}: {e}")
    allowed.update(tokens(val))

texs = [Path(a).resolve() for a in sys.argv[1:]] or active_mains(ROOT)
for tex in texs:
    body = expand(tex)                                                         # venue main.tex + shared sections
    body = re.sub(r"(?<!\\)%.*", "", body)                                     # comments
    body = body.split("\\begin{document}", 1)[-1]                               # preamble options
    body = re.sub(r"\\(cite[tp]?|ref|label|eqref|url|href|bibliography|bibliographystyle|includegraphics|input)\*?(\[[^\]]*\])*\{[^}]*\}", "", body)
    body = re.sub(r"\\(begin|end)\{[^}]*\}", "", body)
    body = re.sub(r"\\[A-Za-z@]+\s*=\s*-?\d+(\.\d+)?(pt|em|ex|cm|mm|in)?", "", body)   # TeX parameter assignments, e.g. \interlinepenalty=10000
    body = re.sub(r"\b(IFRS|TFRS)~?\s?9\b|SR\s?(11-7|26-2)|\\texttt\{[^}]*\}", "", body)
    for t in tokens(body):
        if re.fullmatch(r"(199\d|20[0-2]\d|2030)(--(\d{2}|20[0-2]\d))?", t):
            continue
        if t not in allowed:
            fails.append(f"TEX  {tex.relative_to(ROOT)}: number {t!r} has no row in numbers_map.csv")
    texts = body
    for r in rows:
        if r["value in paper"] not in texts.replace("$", "").replace("--", "–").replace("–", "--"):
            warns.append(f"unused in {tex.relative_to(ROOT)}: {r['claim']} ({r['value in paper']})")

tab = subprocess.run([sys.executable, str(ROOT / "paper" / "tables" / "make_tables.py"), "--check"], cwd=ROOT, capture_output=True, text=True)
VENV = ROOT / ".venv" / "bin" / "python"
figs = subprocess.run([str(VENV), "-I", str(ROOT / "paper" / "figures" / "make_figures.py"), "--check"], cwd=ROOT, capture_output=True, text=True)
if figs.returncode != 0:
    fails.append("FIGURES generated figures differ from their sources: " + (figs.stdout + figs.stderr).strip().replace("\n", "; "))
if tab.returncode != 0:
    fails.append("TABLES generated tables differ from their sources: " + tab.stdout.strip().replace("\n", "; "))
print(f"numbers_map rows: {len(rows)}; tables regenerated and identical: {tab.returncode == 0}; figures regenerated and identical: {figs.returncode == 0}; tex files: {', '.join(str(t.relative_to(ROOT)) for t in texs)}")
for w in warns:
    print("WARN", w)
for f in fails:
    print("FAIL", f)
print("PASS" if not fails else f"{len(fails)} failure(s)")
sys.exit(1 if fails else 0)

"""Gate d (lint part; replaces chktex, which is not on Homebrew — see notes/paper_status.md).

For every venue main.tex together with the shared sections it \\input{}s (paper/sections/*.tex), flags:
  straight-quote   a straight double quote " in text (use ``…'')
  dash             " -- " between words with spaces (use --- for a dash; -- only for ranges such as 2012--13)
  nbsp             a plain space or line break before \\ref, \\eqref, \\cite, \\citep (use ~)
  doubled-word     the same word twice in a row ("the the")
  braces           unbalanced { } per file (escaped \\{ \\} ignored)
  undefined-ref    \\ref/\\eqref to a label defined nowhere (main, sections or \\input tables)
  unreferenced     a figure or table label that the text never \\ref's
  long-sentence    a sentence over 30 words — WARN only (QRD: keep sentences short); verbatim quotations may exceed it
Usage: python3 scripts/check_tex.py [main.tex files…]   (default: paper/*/main.tex). Exit 1 on any FAIL.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from texexpand import expand, included_files  # noqa: E402

mains = [Path(a).resolve() for a in sys.argv[1:]] or sorted((ROOT / "paper").glob("*/main.tex"))
fails = warns = 0


def strip_comments(line):
    return re.sub(r"(?<!\\)%.*", "", line)


def flag(kind, where, msg, fail=True):
    global fails, warns
    print(f"{'FAIL' if fail else 'WARN'} {where} {kind}: {msg}")
    if fail:
        fails += 1
    else:
        warns += 1


for main in mains:
    files = included_files(main)
    full = "\n".join(strip_comments(x) for x in expand(main).splitlines())
    labels = set(re.findall(r"\\label\{([^}]*)\}", full))
    for inc in re.findall(r"\\input\{([^}]*)\}", full):                  # labels in \input tables
        for base in {f.parent for f in files}:
            f = base / (inc if inc.endswith(".tex") else inc + ".tex")
            if f.exists():
                labels |= set(re.findall(r"\\label\{([^}]*)\}", f.read_text()))
    refs = set(re.findall(r"\\(?:eq)?ref\{([^}]*)\}", full))
    for f in files:
        lines = [strip_comments(x) for x in f.read_text().splitlines()]
        start = next((i for i, x in enumerate(lines) if "\\begin{document}" in x), 0) if f == main else 0
        rel = f.relative_to(ROOT)
        depth = 0
        for i, line in enumerate(lines):
            if i < start:
                continue
            s = re.sub(r"\\url\{[^}]*\}|\\href\{[^}]*\}|\\path\{[^}]*\}", "", line)
            where = f"{rel}:{i + 1}"
            if '"' in s:
                flag("straight-quote", where, s.strip()[:80])
            if re.search(r"\S -- \S", s):
                flag("dash", where, s.strip()[:80])
            if re.search(r"(?<!~)(?<![\\(])\s\\(ref|eqref|cite|citep)\{", s) or (
                    re.match(r"\s*\\(ref|eqref|cite|citep)\{", s) and i > 0 and lines[i - 1].strip()):
                flag("nbsp", where, s.strip()[:80])
            for m in re.finditer(r"\b([A-Za-z]+)\s+\1\b", s, flags=re.I):
                flag("doubled-word", where, m.group(0))
            depth += len(re.findall(r"(?<!\\)\{", s)) - len(re.findall(r"(?<!\\)\}", s))
            for ref in re.findall(r"\\(?:eq)?ref\{([^}]*)\}", s):
                if ref not in labels:
                    flag("undefined-ref", where, ref)
        if depth != 0:
            flag("braces", str(rel), f"net brace depth {depth:+d}")
    for lab in sorted(l for l in labels if l.startswith(("fig:", "tab:"))):
        if lab not in refs:
            flag("unreferenced", str(main.relative_to(ROOT)), f"{lab} is never referenced in the text")
    body = full.split("\\begin{document}", 1)[-1]
    prose = re.sub(r"\\(section|subsection|label|title|author|bibliography\w*|footnote|url|path)\*?\{[^}]*\}", "", body)
    prose = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", prose).replace("{", " ").replace("}", " ").replace("~", " ")
    for sent in re.split(r"(?<=[.?!])\s+", prose):
        n = len(sent.split())
        if n > 30:
            flag("long-sentence", str(main.relative_to(ROOT)), f"{n} words: {' '.join(sent.split()[:12])}…", fail=False)

print(f"check_tex: {len(mains)} main file(s), {fails} failure(s), {warns} warning(s)")
sys.exit(1 if fails else 0)

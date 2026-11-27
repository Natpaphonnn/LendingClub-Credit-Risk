"""Gate d (lint part; replaces chktex, which is not on Homebrew — see notes/paper_status.md).

Flags, per .tex file (comments ignored):
  straight-quote   a straight double quote " in text (use ``…'')
  dash             " -- " between words with spaces (use --- for a dash; -- only for ranges such as 2012--13)
  nbsp             a plain space or line break before \\ref, \\eqref, \\cite, \\citep (use ~)
  doubled-word     the same word twice in a row ("the the")
  braces           unbalanced { } (escaped \\{ \\} ignored)
  undefined-ref    \\ref/\\eqref to a label that is not defined in the file
  unreferenced     a figure or table label that the text never \\ref's
  long-sentence    a sentence over 30 words (QRD: keep sentences short) — reported as WARN, not a failure
Usage: python3 scripts/check_tex.py [tex files…]   (default: every paper/**/main.tex). Exit 1 on any FAIL.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
texs = [Path(a).resolve() for a in sys.argv[1:]] or sorted((ROOT / "paper").glob("**/main.tex"))
fails = warns = 0


def strip_comments(line):
    return re.sub(r"(?<!\\)%.*", "", line)


for tex in texs:
    raw = tex.read_text().splitlines()
    lines = [strip_comments(x) for x in raw]
    body_start = next((i for i, x in enumerate(lines) if "\\begin{document}" in x), 0)
    text = "\n".join(lines)
    labels = set(re.findall(r"\\label\{([^}]*)\}", text))
    for inc in re.findall(r"\\input\{([^}]*)\}", text):                # labels defined in \input files (generated tables)
        f = (tex.parent / inc).with_suffix(".tex") if not inc.endswith(".tex") else tex.parent / inc
        if f.exists():
            labels |= set(re.findall(r"\\label\{([^}]*)\}", f.read_text()))
    rel = tex.relative_to(ROOT)

    def flag(kind, i, msg, fail=True):
        global fails, warns
        print(f"{'FAIL' if fail else 'WARN'} {rel}:{i + 1} {kind}: {msg}")
        if fail:
            fails += 1
        else:
            warns += 1

    depth = 0
    for i, line in enumerate(lines):
        if i < body_start:
            continue
        s = re.sub(r"\\url\{[^}]*\}|\\href\{[^}]*\}", "", line)
        if '"' in s:
            flag("straight-quote", i, s.strip()[:80])
        if re.search(r"\S -- \S", s):
            flag("dash", i, s.strip()[:80])
        if re.search(r"(?<!~)(?<![\\(])\s\\(ref|eqref|cite|citep)\{", s) or (
                re.match(r"\s*\\(ref|eqref|cite|citep)\{", s) and i > 0 and lines[i - 1].strip()):
            flag("nbsp", i, s.strip()[:80])
        for m in re.finditer(r"\b([A-Za-z]+)\s+\1\b", s, flags=re.I):
            flag("doubled-word", i, m.group(0))
        depth += len(re.findall(r"(?<!\\)\{", s)) - len(re.findall(r"(?<!\\)\}", s))
        for ref in re.findall(r"\\(?:eq)?ref\{([^}]*)\}", s):
            if ref not in labels:
                flag("undefined-ref", i, ref)
    refs = set(re.findall(r"\\(?:eq)?ref\{([^}]*)\}", text))
    for lab in sorted(l for l in labels if l.startswith(("fig:", "tab:"))):   # gate d: every figure and table is discussed
        if lab not in refs:
            flag("unreferenced", body_start, f"{lab} is never referenced in the text")
    if depth != 0:
        flag("braces", len(lines) - 1, f"net brace depth {depth:+d}")

    body = "\n".join(lines[body_start:])
    prose = re.sub(r"\\(section|subsection|label|title|author|bibliography\w*|footnote|url)\*?\{[^}]*\}", "", body)
    prose = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", prose).replace("{", " ").replace("}", " ").replace("~", " ")
    for k, sent in enumerate(re.split(r"(?<=[.?!])\s+", prose)):
        n = len(sent.split())
        if n > 30:
            flag("long-sentence", body_start, f"{n} words: {' '.join(sent.split()[:12])}…", fail=False)

print(f"check_tex: {len(texs)} file(s), {fails} failure(s), {warns} warning(s)")
sys.exit(1 if fails else 0)

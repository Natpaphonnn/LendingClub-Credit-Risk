"""Inline shared section files (\\input{../sections/...}) into a venue main.tex, recursively; table inputs are left alone.
Used by check_paper_numbers.py, check_tex.py, make_bib.py and the aspell gate. CLI: python3 scripts/texexpand.py paper/qrd/main.tex
"""
import re
import sys
from pathlib import Path

SECTION = re.compile(r"\\input\{(\.\./sections/[^}]+)\}")


def expand(path, with_files=False):
    path = Path(path).resolve()
    parts = []

    def walk(p):
        text = p.read_text()
        pos = 0
        for m in SECTION.finditer(text):
            parts.append((p, text[pos:m.start()]))
            inc = (p.parent / m.group(1)).resolve()
            inc = inc if inc.suffix == ".tex" else inc.with_suffix(".tex")
            walk(inc)
            pos = m.end()
        parts.append((p, text[pos:]))

    walk(path)
    return parts if with_files else "".join(t for _, t in parts)


def included_files(path):
    return sorted({p for p, _ in expand(path, with_files=True)})


if __name__ == "__main__":
    sys.stdout.write(expand(sys.argv[1]))

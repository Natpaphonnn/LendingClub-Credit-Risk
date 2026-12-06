#!/bin/sh
# Gate f build: clean, deterministic build of each active venue PDF (paper/active_venues.txt).
# SOURCE_DATE_EPOCH = time of the last commit, so two builds of the same commit are byte-identical (no wall-clock CreationDate).
# Usage: sh scripts/build_paper.sh            → builds; exits 1 on any LaTeX/driver warning
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
export SOURCE_DATE_EPOCH=$(git -C "$ROOT" log -1 --format=%ct)
status=0
for v in $(cat "$ROOT/paper/active_venues.txt"); do
  d="$ROOT/paper/$v"
  rm -f "$d/main.pdf" "$d/main.log" "$d/main.blg" "$d/main.bbl" "$d/main.aux"
  out=$(cd "$d" && tectonic -X compile main.tex --keep-logs 2>&1)
  cw=$(printf '%s\n' "$out" | grep -c -i -E "warning|error" || true)
  lw=$(grep -i -E 'warning|underfull|overfull|undefined' "$d/main.log" | grep -v infwarerr | wc -l | tr -d ' ')
  echo "$v: $(shasum -a 256 "$d/main.pdf" | cut -c1-16) console-warnings=$cw log-warnings=$lw $(pdfinfo "$d/main.pdf" | grep Pages | tr -s ' ')"
  [ "$cw" -eq 0 ] && [ "$lw" -eq 0 ] || status=1
done
exit $status

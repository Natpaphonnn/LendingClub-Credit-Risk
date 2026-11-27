"""Verify every paper reference against an external record (gate b).

Input : paper/references_input.csv  — key, doi, url, title, year, first_author
Output: paper/references_verified.csv — adds crossref_title, crossref_year, crossref_first_author, title_match, year_match,
        author_match, resolves (doi.org or URL final status/target), checked_utc, status (VERIFIED / CHECK / FAIL)

A DOI is VERIFIED when Crossref returns a record whose title, year and first-author surname match ours and doi.org redirects.
A URL-only reference (book page, regulator page) is VERIFIED when the URL answers with HTTP < 400 and the page contains the title
(case-insensitive, first 40 chars), else CHECK (manual look; reason recorded). Anything else is FAIL → drop the reference.
Usage: python3 scripts/verify_references.py
"""
import csv
import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INP, OUT = ROOT / "paper" / "references_input.csv", ROOT / "paper" / "references_verified.csv"
MAN = ROOT / "paper" / "references_manual.csv"   # key, reason — a documented manual check for an automatic CHECK (never for FAIL)
UA = {"User-Agent": "reference-checker/1.0 (academic paper; mailto not provided)"}


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", re.sub(r"\s+", " ", (s or "").lower())).strip()


def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read(400_000)
    except urllib.error.HTTPError as e:          # many publishers return 403 to scripts after a valid redirect
        return e.code, e.geturl() if hasattr(e, "geturl") else url, b""
    except Exception as e:                       # noqa: BLE001
        return None, str(e), b""


def resolves_doi(doi):
    st, final, _ = get("https://doi.org/" + urllib.parse.quote(doi, safe="/"))
    # a DOI resolves when doi.org redirects away from itself (publisher may still refuse the script: 403 is fine)
    return (final is not None and "doi.org" not in str(final)), f"{st} {final}"


rows = list(csv.DictReader(INP.open()))
out = []
for r in rows:
    rec = dict(r)
    rec["checked_utc"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    if r["doi"].strip():
        st, _, body = get("https://api.crossref.org/works/" + urllib.parse.quote(r["doi"].strip(), safe="/"))
        if st == 200:
            m = json.loads(body)["message"]
            ct = (m.get("title") or [""])[0]
            yr = str(((m.get("issued") or {}).get("date-parts") or [[None]])[0][0])
            au = ((m.get("author") or [{}])[0].get("family") or (m.get("author") or [{}])[0].get("name") or "")
            rec.update(crossref_title=ct, crossref_year=yr, crossref_first_author=au)
            rec["title_match"] = f"{SequenceMatcher(None, norm(ct), norm(r['title'])).ratio():.2f}"
            rec["year_match"] = str(yr == r["year"].strip())
            rec["author_match"] = str(norm(au) == norm(r["first_author"]) or not r["first_author"].strip())
            ok, how = resolves_doi(r["doi"].strip())
            rec["resolves"] = how
            good = float(rec["title_match"]) >= 0.90 and rec["year_match"] == "True" and rec["author_match"] == "True" and ok
            rec["status"] = "VERIFIED" if good else "CHECK"
        else:
            rec.update(resolves=f"crossref {st}", status="FAIL")
    elif r["url"].strip():
        st, final, body = get(r["url"].strip())
        text = norm(body.decode("utf-8", "ignore"))
        hit = norm(r["title"])[:40] in text
        rec["resolves"] = f"{st} {final}"
        rec["title_match"] = str(hit)
        rec["status"] = "VERIFIED" if (st is not None and st < 400 and hit) else "CHECK"
    else:
        rec.update(resolves="no DOI or URL", status="FAIL")
    manual = {m["key"]: m["reason"] for m in csv.DictReader(MAN.open())} if MAN.exists() else {}
    if rec["status"] == "CHECK" and r["key"] in manual:
        rec["status"], rec["manual_note"] = "VERIFIED-MANUAL", manual[r["key"]]
    out.append(rec)
    print(f"{rec['status']:8s} {r['key']:28s} {rec.get('resolves', '')[:70]}")
    time.sleep(0.5)

fields = list(rows[0].keys()) + ["crossref_title", "crossref_year", "crossref_first_author", "title_match", "year_match",
                                 "author_match", "resolves", "checked_utc", "status", "manual_note"]
with OUT.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
    w.writeheader()
    w.writerows(out)
bad = [o["key"] for o in out if not o["status"].startswith("VERIFIED")]
print(f"{len(out) - len(bad)}/{len(out)} VERIFIED (incl. manual); not verified: {bad}")
sys.exit(1 if bad else 0)

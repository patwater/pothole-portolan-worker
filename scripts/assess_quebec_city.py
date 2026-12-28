#!/usr/bin/env python3
"""Assess behavior for Quebec City: re-derive every claim from its archive by a second path.

Extract read the asset portrait and the detailed budget as flattened layout text and the 311 page through a
regex HTML stripper. This script reads both PDFs as `pdftotext -raw` lines, where each table row is one line
(the roadway row of Table 1, and of Tables 2 and 6, which must agree), and the 311 page through html.parser.
The portrait's roadway length must also equal the budget's figure for the 2025 inventory, which in raw lines
is the line before 'de routes'.

Usage: python3 -I scripts/assess_quebec_city.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "quebec-city"
PORT = "quebec-city-budget-2027-portrait"
DET = "quebec-city-budget-2027-detaille"
REQ = "quebec-city-demandes-citoyens-saison"
JUDGMENT = {}
WORDS = {"trois": 3, "cinq": 5}


def fr(s):
    s = re.sub(r"\s", "", s).replace(",", ".")
    return int(s) if s.isdigit() else float(s)


def rows(t, src, start):
    return [re.sub(r"[\s\u00a0\u202f]+", " ", ln) for ln in t.lines(src) if ln.startswith(start)]


def derive(t, cid):
    if cid == "quebec-city-roadway-length-2026":
        r = rows(t, PORT, "Chaussée")
        m = re.fullmatch(r"Chaussée ([\d ]+,\d) km", r[0])
        ls = t.lines(DET)
        budget = fr(ls[ls.index("de routes") - 1].lstrip("› ").rstrip(" km"))
        if not m or fr(m.group(1)) != budget:
            return None, f"portrait row {r[0]!r} against budget {budget}"
        return fr(m.group(1)), f"raw line '{r[0]}' of Table 1, equal to the budget's 2025 inventory line"
    if cid in ("quebec-city-roadway-replacement-value-2026", "quebec-city-roadway-investment-needs-10y"):
        vals = {tuple(fr(x) for x in re.fullmatch(r"Chaussée ([\d ]+,\d) ([\d ]+,\d)", r).groups())
                for r in rows(t, PORT, "Chaussée")[1:]}
        if len(vals) != 1 or len(rows(t, PORT, "Chaussée")) != 3:
            return None, f"Tables 2 and 6 rows disagree or are missing: {vals}"
        rv, need = vals.pop()
        if cid.endswith("replacement-value-2026"):
            return rv, "raw Chaussée rows of Tables 2 and 6, first column"
        return need, "raw Chaussée rows of Tables 2 and 6, second column"
    if cid == "quebec-city-roadway-inspection-interval":
        m = re.search(r"inspections périodiques réalisées tous les (\w+) à (\w+) ans", t.joined(PORT))
        if not m:
            return None, "not found"
        return f"{WORDS[m.group(1)]} to {WORDS[m.group(2)]}", f"raw text 'tous les {m.group(1)} à {m.group(2)} ans'"
    if cid == "quebec-city-paving-budget-increase-2027":
        r = rows(t, DET, "Hausse des travaux de pavage des chaussées et de réfection des trottoirs")
        vals = {fr(re.search(r"trottoirs ((?:\d{1,3})(?: \d{3})*)$", x).group(1)) for x in r}
        if len(r) < 1 or len(vals) != 1:
            return None, f"rows disagree: {r}"
        return vals.pop(), f"raw line(s) of the table of increases ({len(r)} occurrences agree)"
    if cid == "quebec-city-311-phone-requests-daily":
        m = re.search(r"plus de ([\d\s\u00a0\u202f]+) demandes téléphoniques", t.joined(REQ))
        return (fr(m.group(1)), "html.parser text of the 311 statistics page") if m else (None, "not found")
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

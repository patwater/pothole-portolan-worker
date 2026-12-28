#!/usr/bin/env python3
"""Assess behavior for Perth: re-derive every claim from its archive by a second path.

Extract read the archives as flattened layout text and matched each WALGA row by its neighbour. This script
reads them as `pdftotext -raw` lines (and the street maintenance page through html.parser), finds each PERTH
row by its shape rather than its neighbours, and checks the WALGA figures against each other in a way Extract
did not: actual preservation spending over required spending must reproduce the row's preservation
performance in Table 1, and the pavement age row's length must match the road data table's total length.

Kept provisional: every WALGA figure, which is the City's answer to the association's survey as compiled by the
association, not a City publication.

Usage: python3 -I scripts/assess_perth.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "perth"
WALGA = {"2024-25": "perth-walga-road-assets-2024-25", "2023-24": "perth-walga-road-assets-2023-24"}
SECONDHAND = "the City's answers to WALGA's survey as compiled by the association, not a City publication"
JUDGMENT = {f"perth-walga-{m}-{y}": SECONDHAND for y in WALGA for m in
            ("state-of-road-asset", "sealed-road-sustainability", "road-maintenance", "road-renewal",
             "required-preservation", "pavement-age")}


def n(s):
    s = s.strip("()%").replace(",", "")
    return float(s) if "." in s else int(s)


def walga_rows(t, sid):
    rows = [ln.split()[1:] for ln in t.lines(sid) if ln.startswith("PERTH ")]
    t1 = next(r for r in rows if len(r) == 4 and r[1].endswith("%") and r[2].endswith("%"))
    t5 = next(r for r in rows if len(r) == 11 and sum(x.endswith("%") for x in r) == 4)
    t3 = next(r for r in rows if len(r) == 10 and "." in r[7])
    t8 = next(r for r in rows if len(r) == 7 and r[-3:] == ["0", "0", "0"] and r[0] == t3[6])
    return t1, t5, t8


def derive(t, cid):
    if cid == "perth-road-inspection-cycle":
        ln = t.line_with("perth-street-maintenance", "condition inspections of roads")
        m = re.search(r"condition inspections of roads every (\w+) years", ln)
        return ({"three": 3}.get(m.group(1)) if m else None), "html.parser paragraph on roads"
    if cid.startswith("perth-roads-renewal-budget"):
        sid = "perth-budget-2025-26" if cid.endswith("2025-26") else "perth-scm-minutes-2026-07-22"
        ln = t.line_with(sid, "Asset Renewal - Roads Network Renewal")
        return n(ln.split()[-1]), "raw line 'Asset Renewal - Roads Network Renewal', last token"
    if cid.startswith("perth-road-capital"):
        sid = "perth-budget-2025-26" if cid.endswith("2024-25-est") else "perth-scm-minutes-2026-07-22"
        lines = [ln for ln in t.lines(sid) if ln.startswith("Infrastructure - Roads (") and ln.count("(") == 3]
        acq = lines[1].split()[-3:]  # the first such line is depreciation, the second acquisitions
        col = 2 if cid.endswith("budget-2026-27") else 1
        return n(acq[col]), f"raw lines: second 'Infrastructure - Roads' line with three bracketed values, column {col + 1}"
    if cid.startswith("perth-asset-"):
        key = "Asset Consumption Ratio " if "consumption" in cid else "Asset Sustainability Ratio "
        ln = next(x for x in t.lines("perth-annual-report-2024-25") if x.startswith(key) and x.count("%") == 5)
        return n(ln.split()[-1]), "raw line of Table 2 with five yearly values, last (2024/25)"
    for yr, sid in WALGA.items():
        if cid.endswith(yr):
            t1, t5, t8 = walga_rows(t, sid)
            actual, required = n(t5[10]), n(t5[9])
            if abs(actual / required - n(t1[3])) > 0.011:  # the figures are in rounded thousands
                return None, f"{actual}/{required} does not give the preservation performance {t1[3]}"
            if "state-of-road-asset" in cid:
                return n(t1[0]), "raw PERTH line of four values, first"
            if "sealed-road-sustainability" in cid:
                return n(t1[2]), "raw PERTH line of four values, third"
            if "road-maintenance" in cid:
                return n(t5[0]), f"raw PERTH line of eleven values, first; actual/required = {t1[3]}"
            if "road-renewal" in cid:
                return n(t5[1]), "raw PERTH line of eleven values, second"
            if "required-preservation" in cid:
                return required, f"raw PERTH line of eleven values, tenth; {actual}/{required} = {t1[3]}"
            if "pavement-age" in cid:
                return n(t8[1]), f"raw PERTH age line whose length {t8[0]} km equals the road data total"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

#!/usr/bin/env python3
"""Assess behavior for Cork: re-derive every claim from its archive by a second path.

Extract read the budget books as flattened layout text and the two newspaper pages through a regex HTML
stripper. This script reads the budgets as `pdftotext -raw` lines, where each maintenance line's heading is
followed by its payroll, overheads and non-pay lines and then the length to be maintained, and checks the 2025
book line for line. The newspaper pages are read through html.parser and their text joined.

The three newspaper figures stay provisional: they are a newspaper's account of council records or of a
council tender, not the council's own publication.

Usage: python3 -I scripts/assess_cork.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "cork"
B26 = "cork-adopted-budget-2026"
B25 = "cork-adopted-budget-2025"
ECHO = "cork-echo-pothole-claims"
EXAM = "cork-examiner-resurfacing-2026"
PRESS = "a newspaper's report of council records or of a council tender; the council's own document was not archived"
JUDGMENT = {"cork-pothole-complaints-2019-to-mid-2020": PRESS, "cork-pothole-liability-claims-2019-to-mid-2020": PRESS,
            "cork-resurfacing-planned-area-2026": PRESS + "; planned work, not work done"}
HEADINGS = {"cork-national-primary-road-length-2026": "B01 NP ROAD - MAINTENANCE & IMPROVEMENT",
            "cork-regional-road-length-2026": "B03 REGIONAL ROAD - MAINTENANCE & IMPROVEMENT",
            "cork-local-road-length-2026": "B04 LOCAL ROAD - MAINTENANCE & IMPROVEMENT"}


def length(t, source, heading):
    ls = t.lines(source)
    i = ls.index(heading)
    if not (ls[i + 1].startswith("Payroll") and ls[i + 2].startswith("Overheads") and ls[i + 3].startswith("Non Pay")):
        raise ValueError("block not as expected")
    m = re.fullmatch(r"(\d+)km of Road to be maintained", ls[i + 4])
    return int(m.group(1)) if m else None


def derive(t, cid):
    if cid in HEADINGS:
        km, km25 = length(t, B26, HEADINGS[cid]), length(t, B25, HEADINGS[cid])
        if km is None or km != km25:
            return None, f"2026 {km} against 2025 {km25}"
        return km, f"raw lines, fourth line after '{HEADINGS[cid]}' in both budgets ({km} km)"
    if cid.startswith("cork-pothole-"):
        j = t.joined(ECHO)
        if cid == "cork-pothole-complaints-2019-to-mid-2020":
            m = re.search(r"between January 2019 and June 2020, ([\d,]+) complaints were made about potholes", j)
        else:
            m = re.search(r"on (\d+) public liability claims made against the local authority", j)
        return (int(m.group(1).replace(",", "")), "html.parser text of the Echo article") if m else (None, "not found")
    if cid == "cork-resurfacing-planned-area-2026":
        m = re.search(r"resurfacing of more than ([\d,]+) sq m of roads", t.joined(EXAM))
        return (int(m.group(1).replace(",", "")), "html.parser text of the Examiner article") if m else (None, "not found")
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

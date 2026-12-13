#!/usr/bin/env python3
"""Assess behavior for Singapore: re-derive every claim from its archive by a second path.

Extract read the ministry's HTML pages as one collapsed line. This script reads them through
assess_common's HTML parser, joins the text lines, and matches patterns written independently.
Figures the ministry itself rounds ("about", "almost") stay provisional.

Usage: python3 -I scripts/assess_singapore.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "singapore"
ORAL = "mot-oral-weather-induced"
WR = "mot-pq-inspection-frequency"
JUDGMENT = {
    "sg-potholes-repaired-share-jan-2021": "the ministry gives a rounded figure (\"about\")",
    "sg-potholes-detected-fall-2021-2024": "the ministry gives a rounded figure (\"almost\") and no yearly totals",
}


def find(text, pattern):
    m = re.search(pattern, text)
    return m.group(1) if m else None


def derive(t, cid):
    oral = t.joined(ORAL)
    if cid == "sg-road-inspection-intervals":
        ok = re.search(r"Expressways are inspected (weekly), major roads fortnightly", oral)
        return (ok.group(1) if ok else None), "joined reply text, paragraph 1"
    if cid == "sg-potholes-identified-jan-2021":
        v = find(oral, r"LTA identified ([\d,]+) potholes on our roads")
        return (int(v.replace(",", "")) if v else None), "joined reply text, paragraph 2"
    if cid == "sg-pothole-repair-practice":
        v = find(oral, r"typically tries to repair it within (\d+) hours")
        return (int(v) if v else None), "joined reply text, paragraph 3"
    if cid == "sg-potholes-repaired-share-jan-2021":
        v = find(oral, r"about (\d+)% of the potholes have been repaired")
        return (int(v) if v else None), "joined reply text, paragraph 3"
    wr = t.joined(WR)
    if cid == "sg-potholes-detected-by-inspection-2024":
        pub = find(wr, r"detect around (\d+)% of potholes")
        insp = find(wr, r"The remaining (\d+)% were detected via LTA's inspections")
        if not (pub and insp) or int(pub) + int(insp) != 100:
            return None, f"split not found or does not sum to 100 ({pub}, {insp})"
        return int(insp), f"joined reply text; {insp} + {pub} = 100"
    if cid == "sg-potholes-detected-fall-2021-2024":
        v = find(wr, r"dropped by almost (\d+)% from 2021 to 2024")
        return (int(v) if v else None), "joined reply text, paragraph 3"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

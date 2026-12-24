#!/usr/bin/env python3
"""Assess behavior for Melbourne: re-derive every claim from its archive by a second path.

Extract read the 2017 state roadways audit through a regex-stripped, whitespace-collapsed text and
matched whole table rows as one pattern. This script reads the page through html.parser, where each
table cell is its own line, finds the row label and reads the cells after it. The 2021 local roads
report is read with `pdftotext -raw` lines rather than Extract's layout text. Thousands of dollars are
scaled to millions here independently.

Usage: python3 -I scripts/assess_melbourne.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "melbourne"
S = "vago-state-roadways"
L = "vago-local-roads-2021"
REGION = ("describes a VicRoads metropolitan region whose council areas the audit does not list, not the City of "
          "Melbourne")
JUDGMENT = {
    "vic-metro-nw-cracking-change-2006-2016": REGION + ", and the audit does not state the base measure",
    "vic-metro-nw-roughness-change-2006-2016": REGION + ", and the audit does not state the base measure",
    "vic-metro-se-cracking-change-2006-2016": REGION + ", and the audit does not state the base measure",
    "vic-metro-se-roughness-change-2006-2016": REGION + ", and the audit does not state the base measure",
    "vic-metro-nw-pavement-funding-2015-16": REGION,
    "vic-metro-se-pavement-funding-2015-16": REGION,
    "vicroads-pothole-hazard-size-2017": "VicRoads' 2017 standard for arterial roads, which may since have been revised",
    "vic-councils-sealed-above-intervention-2015-2020": "a statewide average across councils that each set their own "
                                                         "intervention level, not the City of Melbourne's figure",
}


def cell(s):
    return int(s.replace("–", "-").replace(" ", ""))


def after(t, label, start_after=None):
    """Cells following the line `label`; with start_after, the first such row after that line."""
    ls = t.lines(S)
    begin = ls.index(start_after) if start_after else 0
    k = ls.index(label, begin)
    return ls[k + 1:k + 8]


def derive(t, cid):
    if cid.endswith("-change-2006-2016"):
        region = "Metropolitan North West" if "-nw-" in cid else "Metropolitan South East"
        ls = t.lines(S)
        se = next(j for j, ln in enumerate(ls) if ln == "Metropolitan South East" and ls[j + 4] == "Statewide"
                  and ls[j + 5:j + 8] == ["86", "43", "25"])
        k = se if "-se-" in cid else se - 4
        if ls[k] != region:
            return None, f"expected {region} four cells before the South East row, found {ls[k]!r}"
        cracking, roughness = cell(ls[k + 1]), cell(ls[k + 2])
        return (cracking if "cracking" in cid else roughness), \
            "html.parser cells: the region row of the condition change table, located by the Statewide row 86 43 25"
    if cid == "vicroads-pothole-hazard-size-2017":
        ln = t.line_with(S, "Potholes in traffic lane of a sealed pavement")
        return int(re.search(r"sealed pavement greater than (\d+) mm in diameter", ln).group(1)), \
            "html.parser line: sealed pavement greater than N mm in diameter"
    if cid == "vicroads-pavement-maintenance-2015-16":
        cells = after(t, "Pavements")
        if cells[1] != "56":
            return None, "pavement share is not 56 per cent"
        return cell(cells[0]) / 1000, "html.parser cells: Pavements row, $'000 scaled to millions, share 56"
    if cid.endswith("-pavement-funding-2015-16"):
        region = "Metropolitan North West" if "-nw-" in cid else "Metropolitan South East"
        cells = after(t, region, start_after="Funding ($'000s)")
        return cell(cells[0]) / 1000, "html.parser cells: first cell after the region in the funding table, scaled to millions"
    if cid == "vic-councils-sealed-above-intervention-2015-2020":
        ln = t.line_with(L, "on average, councils had")
        nxt = t.line_after(L, ln)
        if not nxt.startswith("of their sealed roads above intervention level"):
            return None, f"next raw line is {nxt!r}"
        return int(re.search(r"councils had (\d+) per cent", ln).group(1)), \
            "pdftotext -raw lines: on average, councils had N per cent / of their sealed roads above intervention level"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

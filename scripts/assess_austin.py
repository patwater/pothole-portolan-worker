#!/usr/bin/env python3
"""Assess behavior for Austin: re-derive every claim from its archive by a second path.

Extract read the RAMP presentation as one flattened text. This script reads it as `pdftotext -raw` lines,
where each grade's lane miles sit on their own line and each functional class sits beside its share, and
recomputes the satisfactory share from the lane miles. The program page is read through the HTML parser.
The functional class shares stay provisional because the slide does not say what they are shares of.

Usage: python3 -I scripts/assess_austin.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "austin"
RAMP = "austin-council-doc-465119"
PAGE = "austin-preventative-maintenance"
JUDGMENT = {
    "austin-arterials-satisfactory-share-fy25": "the slide does not say whether the shares are of lane miles or segments",
}


def grades(t):
    out = {}
    for ln in t.lines(RAMP):
        m = re.fullmatch(r"([ABCDF]) - (?:Excellent|Good|Fair|Poor|Failed) ([\d,]+)", ln)
        if m:
            out[m.group(1)] = int(m.group(2).replace(",", ""))
    return out


def derive(t, cid):
    ls = t.lines(RAMP)
    g = grades(t)
    if cid == "austin-streets-satisfactory-share-fy25":
        if set(g) != set("ABCDF"):
            return None, f"grade lines not found: {g}"
        share = round(100 * (g["A"] + g["B"] + g["C"]) / sum(g.values()), 1)
        stated = next((ln for ln in ls if re.fullmatch(r"[\d.]+% [\d.]+%", ln)), None)
        if not stated or float(stated.split()[1].rstrip("%")) != share:
            return None, f"computed {share} does not match the goal and FY25 line {stated}"
        return share, f"(A + B + C) / all graded lane miles = {share}; matches the slide's FY25 figure"
    if cid == "austin-streets-failed-lane-miles-fy25":
        return g.get("F"), "raw line 'F - Failed'"
    if cid == "austin-arterials-satisfactory-share-fy25":
        i = ls.index("Arterial")
        v = re.fullmatch(r"(\d+)%", ls[i + 1])
        return (int(v.group(1)) if v else None), "raw line after 'Arterial'"
    if cid == "austin-pavement-condition-goal":
        v = re.search(r"maintain at least (\d+) percent of Austin's streets", t.joined(PAGE))
        return (int(v.group(1)) if v else None), "program page text"
    if cid == "austin-street-maintenance-planned-fy26":
        parts = [int(m.group(1)) for ln in ls if (m := re.fullmatch(
            r"• (?:Crack Seal|Fog Seal|Seal Coat|Overlay) (\d+) miles", ln))]
        total = next((int(m.group(1)) for ln in ls if (m := re.fullmatch(r"Total (\d+) miles", ln))), None)
        if len(parts) != 4 or sum(parts) != total:
            return None, f"treatments {parts} do not sum to {total}"
        return total, f"raw 'Total' line; treatments {parts} sum to it"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

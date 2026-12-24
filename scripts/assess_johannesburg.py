#!/usr/bin/env python3
"""Assess behavior for Johannesburg: re-derive every claim from its archive by a second path.

Extract read the Daily Maverick article through a regex-stripped, whitespace-collapsed text. This
script reads it through html.parser, one text node per line, finds the line that carries each
figure and reads the number from it with a simpler pattern. The network lengths are checked again
as surfaced plus gravel equal to the total.

Every claim reaches us through the press quoting the JRA, with no JRA document archived, so every
claim that re-derives is kept provisional.

Usage: python3 -I scripts/assess_johannesburg.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "johannesburg"
DM = "dm-hole-story-2026"
PRESS = "a figure reported by the press from the JRA, with no JRA document archived"
IDS = ["jhb-pothole-reports-per-week-2026", "jhb-potholes-reported-jul-dec-2025", "jhb-potholes-fixed-jul-dec-2025",
       "jhb-road-network-total-km", "jhb-road-network-surfaced-km", "jhb-road-network-gravel-km", "jhb-vci-interval-years",
       "jhb-road-lifespan-years"]
JUDGMENT = {cid: PRESS for cid in IDS}
JUDGMENT["jhb-pothole-reports-per-week-2026"] = PRESS + ", with no period stated for the weekly average"


def i(s):
    return int(s.replace(",", ""))


def derive(t, cid):
    if cid == "jhb-pothole-reports-per-week-2026":
        ln = t.line_with(DM, "potholes are reported per week")
        return i(re.search(r"more than ([\d,]+) potholes are reported per week", ln).group(1)), "html.parser line: more than N ... per week"
    if cid in ("jhb-potholes-reported-jul-dec-2025", "jhb-potholes-fixed-jul-dec-2025"):
        ln = t.line_with(DM, "Figures from July to December")
        m = re.search(r"([\d,]+) potholes were reported to the JRA, with ([\d,]+) fixed", ln)
        return i(m.group(1 if "reported" in cid else 2)), "html.parser line: N potholes were reported ..., with M fixed"
    if cid.startswith("jhb-road-network-"):
        ln = t.line_with(DM, "road network, of which")
        total, surf, grav = (i(x) for x in re.findall(r"([\d,]+)km", ln)[:3])
        if surf + grav != total:
            return None, "surfaced plus gravel does not equal the total"
        got = {"total": total, "surfaced": surf, "gravel": grav}[cid.split("-")[3]]
        return got, "html.parser line: the three km figures in order, checked as surfaced plus gravel equal to total"
    if cid == "jhb-vci-interval-years":
        ln = t.line_with(DM, "Visual Road Condition Index")
        word = re.search(r"every (\w+) years", ln).group(1)
        return {"three": 3}.get(word), f"html.parser line: every {word} years"
    if cid == "jhb-road-lifespan-years":
        ln = t.line_with(DM, "lifespan")
        return int(re.search(r"(\d+)-year lifespan", ln).group(1)), "html.parser line: N-year lifespan"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

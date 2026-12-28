#!/usr/bin/env python3
"""Assess behavior for Indianapolis: re-derive every claim from its archive by a second path.

Extract read the three press pages as flattened text with regular expressions. This script reads them through
the HTML parser and takes figures, where it can, from a different place on the page: the pavement need from the
article's itemised list (thoroughfare plus residential target costs), the thoroughfare goal from the same list's
order, and the WRTV pothole count from its headline.

Every claim stays provisional: no city publication was archived, so all of them are secondhand press figures.

Usage: python3 -I scripts/assess_indianapolis.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "indianapolis"
IBJ = "indianapolis-ibj-funding-gap-report"
WRTV = "indianapolis-wrtv-157000-potholes"
MIRROR = "indianapolis-mirror-dpw-road-funding-budget"

PRESS = "a press report of a city or consultant figure; the underlying document was not fetched"
IDS = ["indianapolis-pci-thoroughfares-hntb", "indianapolis-pci-residential-hntb", "indianapolis-pci-goal-thoroughfares",
       "indianapolis-pavement-need-annual-hntb", "indianapolis-transportation-funding-gap-hntb",
       "indianapolis-capital-transportation-2021", "indianapolis-potholes-filled-2025-ytd",
       "indianapolis-pothole-reports-increase-2025", "indianapolis-dpw-budget-2026",
       "indianapolis-state-road-funding-match"]
JUDGMENT = {cid: PRESS for cid in IDS}


def line(t, sid, start):
    return next(x for x in t.lines(sid) if x.startswith(start))


def after(t, sid, heading, k):
    ls = t.lines(sid)
    return ls[ls.index(heading) + k]


def derive(t, cid):
    if cid in ("indianapolis-pci-thoroughfares-hntb", "indianapolis-pci-residential-hntb"):
        ln = line(t, IBJ, "And because some assets, like pavement, are so degraded")
        nums = re.findall(r"an average of (\d+) \((?:fair|poor)\)", ln)
        if len(nums) != 2:
            return None, "averages not found"
        return int(nums[0] if "thoroughfares" in cid else nums[1]), "parsed paragraph on the pavement condition index"
    if cid == "indianapolis-pci-goal-thoroughfares":
        ln = line(t, IBJ, "The report sets scoring goals of")
        return int(re.match(r"The report sets scoring goals of (\d+) and", ln).group(1)), "parsed sentence on goals"
    if cid == "indianapolis-pavement-need-annual-hntb":
        thor = after(t, IBJ, "Thoroughfare pavement:", 2)
        res = after(t, IBJ, "Residential pavement:", 2)
        got = [int(re.match(r"\$(\d+) million yearly to achieve target condition$", x).group(1)) for x in (thor, res)]
        return sum(got), f"itemised list: {got[0]} + {got[1]} million yearly to achieve target condition"
    if cid == "indianapolis-transportation-funding-gap-hntb":
        ln = line(t, IBJ, "The city of Indianapolis faces a $")
        return float(re.match(r"The city of Indianapolis faces a \$(\d+\.\d+) billion", ln).group(1)), "parsed opening sentence"
    if cid == "indianapolis-capital-transportation-2021":
        ln = line(t, IBJ, "Indianapolis spent $")
        return int(re.match(r"Indianapolis spent \$(\d+) million", ln).group(1)), "parsed paragraph on the capital plan"
    if cid == "indianapolis-potholes-filled-2025-ytd":
        ln = line(t, WRTV, "Indy DPW:")
        return int(re.match(r"Indy DPW: ([\d,]+) potholes filled", ln).group(1).replace(",", "")), "the report's headline"
    if cid == "indianapolis-pothole-reports-increase-2025":
        ln = line(t, WRTV, "Bloyd said DPW has received about")
        return int(re.search(r"about ([\d,]+) more reports", ln).group(1).replace(",", "")), "parsed paragraph"
    if cid == "indianapolis-dpw-budget-2026":
        ln = line(t, MIRROR, "Next to police and fire services")
        return int(re.search(r"budget is \$(\d+) million in 2026", ln).group(1)), "parsed paragraph on the budget"
    if cid == "indianapolis-state-road-funding-match":
        m = re.search(r"He stepped into the role .{0,150}?additional \$(\d+) million per year in state road funding "
                      r"\S? so long as the city matches", t.joined(MIRROR))
        return (int(m.group(1)), "parsed paragraph on state funding, joined across its link") if m else (None, "not found")
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

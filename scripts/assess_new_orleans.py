#!/usr/bin/env python3
"""Assess behavior for New Orleans: re-derive every claim from its archive by a second path.

Extract read both pages as tag-stripped, whitespace-collapsed text with regexes over the whole page. This
script reads them through html.parser, where each yearly figure on the potholes page is its own text line,
and re-sums the six years against the running total. The 2016 share of streets in poor or very poor
condition is re-read from the Inspector General's summary paragraph and stays provisional: it is the
Inspector General's account of a city analysis that was not fetched. The running total stays provisional
because the page does not say when it was counted.

Usage: python3 -I scripts/assess_new_orleans.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "new-orleans"
DPW = "nola-potholes"
OIG = "nola-oig-311-potholes"
JUDGMENT = {
    "nola-streets-poor-or-very-poor-2016": "secondhand, the Inspector General's account of a 2016 city analysis "
                                           "that was not fetched, with no index, bands or method stated",
    "nola-potholes-filled-since-may-2010": "a lower bound ('over') whose counting date the page does not state",
}


def yearly(t):
    out = {}
    for ln in t.lines(DPW):
        m = re.fullmatch(r"In (20\d\d)[.,] DPW filled ([\d,]+) potholes\s*\.?", ln)
        if m:
            out[int(m.group(1))] = int(m.group(2).replace(",", ""))
    if sorted(out) != list(range(2011, 2017)):
        raise ValueError(f"years found: {sorted(out)}")
    return out


def derive(t, cid):
    m = re.fullmatch(r"nola-potholes-filled-(\d{4})", cid)
    if m:
        return yearly(t)[int(m.group(1))], "html.parser line for the year on the potholes page"
    if cid == "nola-potholes-filled-since-may-2010":
        ln = t.line_with(DPW, "Since May 2010")
        total = int(re.search(r"filled over ([\d,]+) potholes", ln).group(1).replace(",", ""))
        s = sum(yearly(t).values())
        if s < total:
            return None, f"yearly figures sum to {s}, below a total of over {total}"
        return total, f"html.parser line; yearly 2011 to 2016 sum {s:,} is not below it"
    if cid == "nola-streets-poor-or-very-poor-2016":
        ln = t.line_with(OIG, "pavement analysis")
        return int(re.search(r"showed (\d+) percent of the city's streets were in poor or very poor condition",
                             ln).group(1)), "html.parser summary paragraph of the inspection page"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

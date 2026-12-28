#!/usr/bin/env python3
"""Assess behavior for San Jose: re-derive every claim from its archive by a second path.

Extract read the archives as flattened text and matched whole sentences. This script reads them through the HTML
parser, line by line: the county report's San Jose row is the three lines after "San Jose", the 311 row count is
the line before "rows" in the block that starts "2025 Service Requests", and press figures are taken from the one
line that holds each sentence, with sums and differences recomputed here.

The county report's annual scores and the regional figures are supported: a public agency's statistical report
read from its own table. Everything restated by San Jose Spotlight stays provisional, and so does the 311 row
count, whose relation to requests the page leaves open.

Usage: python3 -I scripts/assess_san_jose.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "san-jose"
VTA = "sj-vta-tsmp-pavement"
VS = "sj-vitalsigns-pavement"
OD311 = "sj-opendata-311"
WORST = "sj-spotlight-worst-roads"
BACKLOG = "sj-spotlight-backlog"
PRESS = "a local newsroom's restatement of city figures; the city document behind it was not fetched"
JUDGMENT = {
    "sj-311-requests-all-types-2025": "rows of every request type; the page does not say whether a row is one request",
    "sj-pci-average-2021-spotlight": PRESS + ", and the survey year and averaging are not stated",
    "sj-pci-goal-2021-spotlight": PRESS,
    "sj-pavement-backlog-2021-spotlight": PRESS,
    "sj-pavement-budget-fy2021-spotlight": PRESS,
    "sj-pavement-budget-fy2012-spotlight": PRESS,
    "sj-potholes-filled-2020-spotlight": PRESS + ", and the figure is a spokesperson's rounded estimate",
    "sj-paving-plan-three-year-miles-spotlight": PRESS + ", and the June 2021 article gives a different three-year figure",
    "sj-paving-plan-2021-miles-spotlight": PRESS,
}


def sj_row(t):
    ls = t.lines(VTA)
    i = ls.index("San Jose")
    a, b, c = ls[i + 1:i + 4]
    if int(b) - int(a) != int(c):
        raise ValueError("row does not difference out")
    return int(a), int(b)


def press_num(t, sid, needle, pattern):
    m = re.search(pattern, t.line_with(sid, needle))
    return m.group(1) if m else None


def derive(t, cid):
    if cid in ("sj-pci-2023-vta", "sj-pci-2024-vta"):
        p23, p24 = sj_row(t)
        return (p23 if cid.endswith("2023-vta") else p24), f"parsed table: lines after 'San Jose' are {p23}, {p24} and their difference"
    if cid == "bay-area-pci-goal-vta":
        ln = t.line_with(VTA, "PCI Goal established")
        return int(re.search(r"is (\d+)\.", ln).group(1)), "parsed line holding 'PCI Goal established'"
    if cid == "bay-area-pci-2024-mtc":
        ln = t.line_with(VS, "In 2024 Bay Area streets had an average PCI of")
        return int(re.search(r"PCI of (\d+)", ln).group(1)), "parsed headline line for the region"
    if cid == "sj-311-requests-all-types-2025":
        ls = t.lines(OD311)
        i = ls.index("2025 Service Requests")
        j = ls.index("rows", i)
        return int(ls[j - 1].replace(",", "")), "parsed block after '2025 Service Requests': the line before 'rows'"
    if cid == "sj-pci-average-2021-spotlight":
        return int(press_num(t, WORST, "According to data from the city", r"condition index of (\d+)")), "article line on city data"
    if cid == "sj-pci-goal-2021-spotlight":
        return int(press_num(t, WORST, "goal of lifting", r"up to (\d+)")), "article line on the goal"
    if cid == "sj-pavement-backlog-2021-spotlight":
        return int(press_num(t, WORST, "attributed to pavement maintenance", r"About \$(\d+) million")), "article backlog line"
    if cid.startswith("sj-pavement-budget-fy"):
        fy = cid[len("sj-pavement-budget-fy"):len("sj-pavement-budget-fy") + 4]
        v = press_num(t, WORST, "budget for pavement maintenance", rf"\$([\d.]+) million in the {fy} financial year")
        return float(v), f"article budget line, the figure before 'in the {fy} financial year'"
    if cid == "sj-potholes-filled-2020-spotlight":
        return int(press_num(t, WORST, "filled around", r"around ([\d,]+) potholes").replace(",", "")), "article line on pothole filling"
    if cid in ("sj-paving-plan-three-year-miles-spotlight", "sj-paving-plan-2021-miles-spotlight"):
        ln = t.line_with(BACKLOG, "three-year maintenance program")
        plan = int(re.search(r"repave (\d+) miles", ln).group(1))
        y = int(re.search(r"plan covers (\d+) miles", ln).group(1))
        major = int(re.search(r"major streets making up (\d+) miles", ln).group(1))
        if not (major < y < plan):
            return None, f"parts out of order: {major}, {y}, {plan}"
        return (plan if "three-year" in cid else y), f"article plan line; major streets {major} < year {y} < plan {plan}"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

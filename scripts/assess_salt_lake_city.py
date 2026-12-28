#!/usr/bin/env python3
"""Assess behavior for Salt Lake City: re-derive every claim from its archive by a second path.

Extract read the archives as flattened layout or reading-order text with regular expressions. This script
reads PDFs as `pdftotext -raw` lines and HTML through html.parser and takes each figure from its own line. It
repeats the internal checks on that reading: the condition bands summing to 100, the coverage share against the
miles, the surface-type averages against the budgeting figure, the scenario's five yearly budgets, and the street
reconstruction total against the funding sources in the Capital Improvement Program book.

Kept provisional: press figures, the pothole share of asphalt distress (its base is not stated), and the
modelled scenario budget (a software scenario, not a need estimate the city adopted).

Usage: python3 -I scripts/assess_salt_lake_city.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "salt-lake-city"
PCR = "salt-lake-city-pavement-condition-report-2017"
CIP = "salt-lake-city-cip-book-fy26"
STAFF = "salt-lake-city-council-staff-report-fy26-budget"
KUTV = "salt-lake-city-kutv-pothole-patrol"
DES = "salt-lake-city-deseret-palooza-2025"

PRESS = "a press report, last resort; the city's own pages for this were refused at fetch"
JUDGMENT = {
    "slc-asphalt-pothole-distress-2017": "the distress table does not say what its percentages are shares of",
    "slc-five-year-scenario-budget-2018-2022": "a software scenario with an unlimited budget, not an adopted need "
                                               "estimate",
    "slc-palooza-potholes-2024": PRESS,
    "slc-repairs-2024": PRESS,
    "slc-pothole-repair-goal-hours": PRESS + "; a 2023 report quotes a different figure",
    "slc-potholes-five-days-2023": PRESS + "; the figure is not reconciled with the 2024 week's count",
}


def num(s):
    s = s.replace(",", "").replace("$", "").rstrip("%")
    return int(s) if s.isdigit() else float(s)


def coverage(t):
    ls = t.lines(PCR)
    i = ls.index(next(x for x in ls if x.startswith("TOTAL WITH OCI ")))
    with_oci, share = (num(x) for x in ls[i].split()[3:5])
    total = num(ls[i + 2].split()[1])
    return abs(with_oci / total * 100 - share) <= 0.01, share


def derive(t, cid):
    if cid.startswith("slc-") and cid.endswith("-2017") and cid != "slc-asphalt-pothole-distress-2017":
        ok, share = coverage(t)
        if not ok:
            return None, "coverage share does not match the miles"
    if cid == "slc-oci-network-2017":
        ln = t.line_with(PCR, "calculated to be 48.62 at the time of collection")
        return num(re.search(r"calculated to be ([\d.]+) at the time", ln).group(1)), f"raw line '{ln[:60]}'; coverage {share}%"
    if cid in ("slc-oci-asphalt-2017", "slc-oci-concrete-2017"):
        ln = t.line_with(PCR, "for the City's network was ")
        a, c = (num(x) for x in re.search(r"was ([\d.]+) and ([\d.]+) for asphalt", ln).groups())
        nxt = t.lines(PCR)[t.lines(PCR).index(ln) + 1]
        both = num(re.search(r"an overall of ([\d.]+)", nxt).group(1))
        if abs((a + c) / 2 - both) > 0.01:
            return None, f"({a} + {c}) / 2 != {both}"
        return (a if "asphalt" in cid else c), f"raw line pair; ({a} + {c}) / 2 = {both}"
    if cid == "slc-oci-arterial-collector-2017":
        ln = t.line_with(PCR, "index for both Arterial and Collector roads was calculated to be")
        return num(re.search(r"calculated to be ([\d.]+)", ln).group(1)), f"raw line '{ln}'"
    if cid == "slc-poor-or-worse-share-2017":
        ln = next(x for x in t.lines(PCR) if x.startswith("All ") and x.count("%") == 7)
        b = [num(x) for x in ln.split()[1:]]
        if abs(sum(b) - 100) > 0.02:
            return None, f"bands sum to {sum(b)}"
        return round(sum(b[3:]), 2), f"raw line '{ln}', last four bands; all seven sum to {sum(b):.2f}"
    if cid == "slc-asphalt-pothole-distress-2017":
        ln = t.line_with(PCR, "AC Potholes 0")
        return round(sum(num(x) for x in ln.split()[2:5]), 3), f"raw line '{ln}'"
    if cid == "slc-five-year-scenario-budget-2018-2022":
        ls = t.lines(PCR)
        i = ls.index("Year Avg. OCI Budget Required")
        rows = ls[i + 1:i + 6]
        if [r.split()[0] for r in rows] != ["2018", "2019", "2020", "2021", "2022"]:
            return None, f"rows not as expected: {rows}"
        return round(sum(num(r.split()[2]) for r in rows)), "sum of the five raw table rows after the first header"
    if cid == "slc-street-reconstruction-fy26":
        ls = t.lines(CIP)
        i = ls.index("Class C Funds $2,790,676 $2,790,676")
        if not any("Street Reconstruction 2026" in x for x in ls[i - 30:i]):
            return None, "funding table not under the reconstruction project"
        parts = [ls[i], ls[i + 2], ls[i + 3]]
        mayor = sum(num(p.split("$")[-1]) for p in parts)
        staff = num(t.line_with(STAFF, "Street Reconstruction 2026 $").split("$")[1])
        if mayor != staff:
            return None, f"CIP sources sum {mayor} != staff {staff}"
        return staff, f"staff line, equal to the CIP Mayor column sum {mayor:,}"
    if cid == "slc-street-overlays-fy26":
        staff = num(t.line_with(STAFF, "Street Overlays 2026 $").split("$")[1])
        ls = t.lines(CIP)
        j = ls.index("1/4 Cent $3,500,000 $3,500,000")
        if not any("Street Overlays 2026" in x for x in ls[j - 30:j]):
            return None, "quarter-cent line not under the overlay project"
        return staff, "staff line, matched by the CIP book's quarter-cent line under the project"
    if cid == "slc-pothole-maintenance-addition-fy26":
        ln = t.line_with(STAFF, "Additional Street maintenance (potholes)")
        return num(ln.split("$")[1]), f"raw line '{ln}'"
    if cid == "slc-streets-reconstruction-bond":
        ln = t.line_with(STAFF, "million Streets Reconstruction Bond")
        return num(re.search(r"\$(\d+) million", ln).group(1)), f"raw line '{ln}'"
    if cid == "slc-palooza-potholes-2024":
        j = t.joined(DES)
        return num(re.search(r"last year's mark of ([\d,]+)", j).group(1)), "parsed article text"
    if cid == "slc-repairs-2024":
        ln = t.line_with(DES, "problem areas in 2024")
        return num(re.search(r"more than ([\d,]+) problem areas", ln).group(1)), "parsed article line"
    if cid == "slc-pothole-repair-goal-hours":
        ln = t.line_with(DES, "We have a goal that between")
        m = re.search(r"between (\d+) and (\d+) hours", ln)
        return f"{m.group(1)}-{m.group(2)}", "parsed article quotation"
    if cid == "slc-potholes-five-days-2023":
        ln = t.line_with(KUTV, "Within five days, we filled over")
        return num(re.search(r"over ([\d,]+) potholes", ln).group(1)), "parsed article quotation"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

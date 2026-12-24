#!/usr/bin/env python3
"""Assess behavior for Cincinnati: re-derive every claim from its archive by a second path.

Extract read the pavement report in pdftotext layout mode and the city pages as regex-flattened
text. This script reads the report's `pdftotext -raw` lines, where each row of a table prints as
one line, and cross-checks the band table by summing its miles against the rated total. The city
pages are read through html.parser, where each table cell of the street rehab table is its own
text node, so the fiscal-year row is read cell by cell after its label.

Usage: python3 -I scripts/assess_cincinnati.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "cincinnati"
P = "cin-pci-survey-2025"
R = "cin-street-rehab"
BANDS = {"excellent": "92 - 100 Excellent", "very-good": "82 - 91 Very Good", "good": "68 - 81 Good",
         "fair": "50 - 67 Fair", "poor": "35 - 49 Poor", "very-poor": "20 - 34 Very Poor", "failed": "0 - 19 Failed"}
ROWS = {"cip-budget": "Street Rehab CIP Budget", "cap-budget": "Street Rehab CAP Budget",
        "rehab-cost-per-lane-mile": "Rehab Cost Per LM", "lane-miles-rehabbed": "Total LM Rehab, excluding grants",
        "preventive-cost-per-lane-mile": "Preventive Maintenance Cost Per LM",
        "lane-miles-preventive": "Total LM Preventive Maintenance"}
YEARS = [f"fy{y}" for y in range(2018, 2026)]

JUDGMENT = {
    "cin-network-pci-2025": "the same report starts its budget scenarios from 60.3, and the city page gives 67",
    "cin-pci-backlog-share-2025": "the report's backlog cut at PCI 40 does not match its own band table",
    "cin-page-overall-pci": "the page does not date the figure, and it differs from the 2025 survey's 61",
    "cin-steady-state-budget-need-2025": "an approximate model estimate of need",
    "cin-fix-all-need-2025": "a model estimate under the consultant's unit costs",
    "cin-scenario-annual-budget-2026": "the budget the consultant was given, not read from a city budget",
    "cin-street-rehab-budget-annual": "an approximate figure that the page's own table does not match",
    "cin-lane-miles-rehabbed-per-year-stated": "a stated range that the page's own table falls below",
    "cin-audit-repair-logs-incomplete-2023": "a two-week sample from two yards",
    "cin-audit-requests-per-crew-2023": "an upper bound, not an average",
    "cin-pothole-requests-2023-jan-feb": "a six-week winter window, not a year",
    "cin-potholes-repaired-2023-jan-feb": "a six-week winter window, not a year",
    "cin-pothole-requests-closed-2023-jan-feb": "a six-week window that closes requests opened earlier",
}
for _k in ("cip-budget", "rehab-cost-per-lane-mile", "lane-miles-rehabbed", "preventive-cost-per-lane-mile",
           "lane-miles-preventive"):
    for _y in ("fy2024", "fy2025"):
        JUDGMENT[f"cin-{_k}-{_y}"] = "the page marks fiscal 2024 and 2025 figures as estimates"


def money(cell):
    c = cell.replace("(est.)", "").replace("$", "").replace(" m", "").replace(" ", "").replace(",", "").strip()
    return int(c) if re.fullmatch(r"\d+", c) else float(c)


def pct_last(line):
    return float(re.findall(r"([\d.]+)%", line)[-1])


def derive(t, cid):
    ls = t.lines(P)
    if cid.startswith("cin-pci-band-"):
        key = cid[len("cin-pci-band-"):-len("-share-2025")]
        start = ls.index("Table 1.1: City of Cincinnati, OH PCI Ranges by Percent")
        block = ls[start:start + 30]
        rows = {k: next(ln for ln in block if ln.startswith(v + " ")) for k, v in BANDS.items()}
        miles = sum(float(r.split()[-2]) for r in rows.values())
        total = float(next(ln for ln in block if ln.startswith("Total of Rated Segments")).split()[-2])
        if abs(miles - total) > 0.05:
            return None, f"band miles sum to {miles}, not the rated total {total}"
        return pct_last(rows[key]), "raw line of Table 1.1, last column; band miles sum to the rated total"
    if cid == "cin-network-pci-2025":
        a = int(re.search(r"weighted arithmetic average PCI for all roads was (\d+)", t.joined(P)).group(1))
        b = int(re.search(r"Fair condition, with a network average PCI of (\d+)", t.joined(P)).group(1))
        return (a if a == b else None), "raw lines: executive summary and closing summary agree"
    if cid == "cin-pci-backlog-share-2025":
        a = float(re.search(r"Currently approximately ([\d.]+)% of", t.joined(P)).group(1))
        b = float(re.search(r"The current backlog sits at ([\d.]+)%", t.joined(P)).group(1))
        return (a if a == b else None), "raw lines: results section and summary agree"
    if cid == "cin-pci-centerline-miles-rated-2025":
        ln = t.line_with(P, "Total With PCI")
        return float(ln.split()[3]), "raw line: Total With PCI"
    if cid.startswith("cin-asphalt-segments-"):
        ln = ls[ls.index("Table 6.7: Cincinnati, OH Asphalt Distress Breakdown by Percentage of Segments"):][:12]
        row = next(x for x in ln if x.startswith("Potholes "))
        vals = [float(v) for v in re.findall(r"([\d.]+)%", row)]
        return vals[0 if "-low-" in cid else 1], "raw line: Potholes row of Table 6.7"
    if cid == "cin-fix-all-need-2025":
        return int(re.search(r"needs a total budget of \$([\d,]+)", t.joined(P)).group(1).replace(",", "")), "raw line"
    if cid == "cin-steady-state-budget-need-2025":
        return int(t.line_with(P, "per year is needed to maintain").split()[1].replace("$", "").replace(",", "")), "raw line"
    if cid == "cin-scenario-annual-budget-2026":
        return int(re.search(r"Cincinnati has a budget of \$([\d,]+)", t.joined(P)).group(1).replace(",", "")), "raw line"

    rj = t.joined(R)
    if "Cincinnati" not in rj:
        return None, "street rehab page no longer names Cincinnati"
    if cid == "cin-lane-miles-managed":
        return int(re.search(r"manages ([\d,]+) lane miles", rj).group(1).replace(",", "")), "html.parser text"
    if cid == "cin-street-rehab-budget-annual":
        return int(re.search(r"budgeted at approximately \$(\d+) million annually", rj).group(1)), "html.parser text"
    if cid == "cin-lane-miles-rehabbed-per-year-stated":
        return re.search(r"rehabilitate approximately (\d+ to \d+) lane miles per year", rj).group(1), "html.parser text"
    if cid == "cin-page-overall-pci":
        return int(re.search(r"overall PCI rating is (\d+)", rj).group(1)), "html.parser text"
    for key, label in ROWS.items():
        if cid.startswith(f"cin-{key}-fy"):
            rl = t.lines(R)
            heads = rl[rl.index("FY 2018"):][:8]
            if heads != [f"FY {y}" for y in range(2018, 2026)]:
                return None, f"table heads are {heads}"
            i = rl.index(label)
            cells = []
            for cell in rl[i + 1:i + 9]:
                if cell in ROWS.values() or cell.startswith("Notes"):
                    break
                cells.append(cell)
            cell = dict(zip(YEARS, cells))[cid.rsplit("-", 1)[1]]
            return money(cell), f"html.parser table cell after {label!r}"

    if cid == "cin-pothole-response-window-weeks":
        ln = t.line_with("cin-311-pothole", "crews respond within")
        return {"two": 2}.get(re.search(r"within (\w+) weeks", ln).group(1)), "html.parser text"
    if cid.endswith("2023-jan-feb"):
        u = t.lines("cin-pothole-update-2023")
        if "Pothole Service Requests (SR) 01/01/2023 to 02/09/2023:" not in u:
            return None, "period heading not found"
        label = {"cin-pothole-requests-2023-jan-feb": "Pothole SR's Received (excludes duplicates)",
                 "cin-pothole-requests-closed-2023-jan-feb": "Closed Pothole SR's",
                 "cin-potholes-repaired-2023-jan-feb": "Total Potholes Repaired (multiple pothole repairs per SR)"}[cid]
        i = u.index(label)
        return int(u[i - 1].replace(",", "")), "html.parser: the figure node before its label"
    if cid == "cin-audit-repair-logs-incomplete-2023":
        m = re.search(r"found (\d+) of (\d+) \(100%\) were incomplete", t.joined("cin-pothole-audit-2023"))
        return (int(m.group(2)) if m.group(1) == m.group(2) else None), "raw lines"
    if cid == "cin-audit-requests-per-crew-2023":
        return int(re.search(r"may receive up to (\d+) SRs", t.joined("cin-pothole-audit-2023")).group(1)), "raw lines"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

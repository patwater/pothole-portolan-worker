#!/usr/bin/env python3
"""Assess behavior for Columbus (Ohio): re-derive every claim from its archive by a second path.

Extract read the archives as flattened layout text with regular expressions. This script reads the PDFs as
`pdftotext -raw` lines and the HTML pages through the HTML parser, and where it can, takes the figure from a
different place in the document:

- the 2025 resurfacing capital category from the sum of its funding-source lines (carryover and new bonds), not
  its project totals;
- the Infrastructure Management figures from the all-funds summary table near the front of the operating budget
  (columns 2023 actual, 2024 actual, 2025 projected, 2026 proposed), not the department's own summary by fund;
- the 2014 pothole count from the article's headline.

Two claims are supported: the 2024 actual expenditure, the city's own record of spending read in two tables,
and the 2025 resurfacing capital budget, the city's own revised budget read two ways (its caveat says it mixes
carryover with new funding). The rest stay provisional: the fill rate is an undated self-description with no
data; the 2026 figures are from a proposed budget; the 2014 figure is a press report.

Usage: python3 -I scripts/assess_columbus.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "columbus"
POT = "cbus-report-pothole"
CAP = "cbus-capital-budget-2025"
OP = "cbus-operating-budget-2026-proposed"
WOSU = "cbus-wosu-87000-potholes-2014"

JUDGMENT = {
    "cbus-potholes-filled-within-3-days": "the city's own description of its performance, undated and with no data, "
                                          "counts or method behind it",
    "cbus-infrastructure-management-proposed-2026": "a proposed budget, not the adopted one",
    "cbus-resurfacing-estimated-2026": "an estimated cost in a proposed budget",
    "cbus-potholes-fixed-2014-ytd": "a press report of a city statement, approximate (nearly)",
}


def n(s):
    return int(s.replace(",", "").replace("$", ""))


def all_funds_row(t):
    ls = t.lines(OP)
    for i, ln in enumerate(ls):
        if ln != "All Funds Summary" or ls[i + 1:i + 3] != ["2023 2024 2025 2026", "Actual Actual Projected Proposed"]:
            continue
        for j in range(i, i + 40):
            if ls[j] == "Street Construction, Main. & Repair":
                m = re.fullmatch(r"Infrastructure Management ([\d,]+) ([\d,]+) ([\d,]+) ([\d,]+)", ls[j + 3])
                if m:
                    return m.groups()
    return None


def derive(t, cid):
    if cid == "cbus-potholes-filled-within-3-days":
        ln = next(x for x in t.lines(POT) if x.startswith("The Street Maintenance Section prides itself"))
        m = re.search(r"over (\d+)% being filled within 3 days", ln)
        return (int(m.group(1)), "parsed page, the Street Maintenance Section paragraph") if m else (None, "not found")
    if cid == "cbus-resurfacing-capital-budget-2025":
        ls = t.lines(CAP)
        i = ls.index("Resurfacing Projects")
        funding = []
        for ln in ls[i + 1:]:
            if ln == "category total:":
                break
            m = re.fullmatch(r"(?:Voted|Street|General)[A-Za-z0-9 ()&]* ([\d,]+) 0 ([\d,]+)", ln)
            if m:
                funding.append(n(m.group(2)))
        return sum(funding), f"sum of {len(funding)} funding-source lines in the Resurfacing Projects category"
    if cid in ("cbus-infrastructure-management-actual-2024", "cbus-infrastructure-management-proposed-2026"):
        g = all_funds_row(t)
        if not g:
            return None, "all-funds summary row not found"
        col = 1 if cid.endswith("2024") else 3
        return n(g[col]), f"all-funds summary table, street construction fund, {'2024 actual' if col == 1 else '2026 proposed'} column"
    if cid == "cbus-resurfacing-estimated-2026":
        ls = t.lines(OP)
        i = ls.index("Project Name: Resurfacing")
        if ls[i + 1] != "Type: Recurring":
            return None, "entry not recurring"
        return n(ls[i + 2].split("$")[1]), "raw lines of the Resurfacing project entry"
    if cid == "cbus-potholes-fixed-2014-ytd":
        ln = next(x for x in t.lines(WOSU) if x.startswith("Columbus Road Crews Fix"))
        return n(re.search(r"Fix ([\d,]+) Potholes", ln).group(1)), "the article's headline"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

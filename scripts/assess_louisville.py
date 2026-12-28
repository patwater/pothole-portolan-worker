#!/usr/bin/env python3
"""Assess behavior for Louisville (Louisville Metro, Kentucky): re-derive every claim by a second path.

Extract read the archives as flattened layout text with regular expressions. This script reads the PDFs as
`pdftotext -raw` lines and the HTML pages through the HTML parser. Several figures are re-derived from a
different place in the same document:

- the 2020 PCI by class from the raw rows of the trend table (Local 65 N/A 64 and so on);
- the consultant's unfunded need from the sum of the 2021 rows of its three unfunded-projects tables (arterial,
  collector and local), which agrees with the stated total to within a few cents;
- the FY22 lane miles from the raw total row of Appendix A, checked against the sum of its 26 district rows
  (which differs from the stated total by about two tenths of a lane mile, so the claim stays provisional);
- the state potholes score from the District Five block read value by value, ninth row, fourth county.

Confidence: the 2020 survey figures and the plan's own budget and goal statements are supported, since the plan
is Public Works' own publication and states its method. The 2013 figure stays provisional because its method is
not given. Estimates of need, the press figures and the state score (scale not stated, state roads only) stay
provisional.

Usage: python3 -I scripts/assess_louisville.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "louisville"
PLAN = "lou-paving-plan-fy22"
COUNCIL = "lou-council-budget-fy2026-27"
SPEC = "lou-spectrum-pothole-repairs-2026"
LPM = "lou-lpm-repaving-suburbs-2016"
KYTC = "lou-kytc-county-supplement-fy23"

CLASSES = {"local": "Local", "secondary-collector": "Secondary Collector", "primary-collector": "Primary Collector",
           "minor-arterial": "Minor Arterial", "major-arterial": "Major Arterial"}
NEED = "an estimate of need whose method the plan does not give"
PRESS = "a press report, not a city publication"
JUDGMENT = {
    "lou-fy22-planned-lane-miles": "planned work, and the 26 district rows of Appendix A add to 202.3, not the "
                                   "stated total of 202.13",
    "lou-local-share-above-55-2020": "for local roads the table's three bands above 55 add to 65 percent, not the 64 "
                                     "in its above-55 row, and it does not say whether shares are of length or segments",
    "lou-pci-local-2013": "the method and coverage of the 2013 survey are not given",
    "lou-unmet-need-public-works-2021": NEED + ", and Public Works and its consultant disagree by an order of magnitude",
    "lou-unmet-need-paver-2021": "a consultant's model output that Public Works says it does not agree with",
    "lou-annual-maintenance-need-2022": NEED,
    "lou-recommended-paving-budget": "a recommendation, and the sources do not show whether it was adopted",
    "lou-potholes-filled-2026-ytd": PRESS + "; the Mayor's Office release it cites was not fetched",
    "lou-roads-resurfaced-2015": PRESS + " (a press analysis of city data), approximate",
    "lou-kytc-jefferson-pothole-score-fy23": "the supplement does not state the score's scale, and it covers state "
                                             "roads, not Metro streets",
}


def money(s):
    return float(s.replace("$", "").replace(",", ""))


def trend_row(t, name):
    for ln in t.lines(PLAN):
        m = re.fullmatch(re.escape(name) + r" (\d+|N/A) (\d+|N/A) (\d+)", ln)
        if m:
            return m.groups()
    return None


def derive(t, cid):
    m = re.fullmatch(r"lou-pci-(.+)-2020", cid)
    if m:
        g = trend_row(t, CLASSES[m.group(1)])
        return (int(g[2]), f"raw trend row for {CLASSES[m.group(1)]}, 2020 column") if g else (None, "row not found")
    if cid == "lou-pci-local-2013":
        g = trend_row(t, "Local")
        return (int(g[0]), "raw trend row for Local, 2013 column") if g else (None, "row not found")
    if cid == "lou-local-share-above-55-2020":
        ln = next(x for x in t.lines(PLAN) if x.startswith(">55 "))
        return int(ln.split()[1].rstrip("%")), f"raw row '{ln}', first column (Local)"
    if cid == "lou-pci-goal-arterial-collector":
        m = re.search(r"average PCI greater than 55 on (\d+)% of the arterial and collector roads", t.joined(PLAN))
        return (int(m.group(1)), "joined raw text of the Purpose section") if m else (None, "not found")
    if cid == "lou-paving-budget-fy22-24":
        totals = re.findall(r"Total Budget \$([\d,]+)", t.joined(PLAN))
        if len(totals) != 3 or len(set(totals)) != 1:
            return None, f"fiscal year table totals {totals}"
        return int(money(totals[0])), "the three fiscal year tables' Total Budget lines, all equal"
    if cid == "lou-fy22-planned-lane-miles":
        ls = t.lines(PLAN)
        i = ls.index("Proposed spending by Council District and Road Classification for FY 22")
        rows = []
        for ln in ls[i:]:
            if ln.startswith("Total $"):
                break
            r = re.fullmatch(r"(\d{1,2}) (?:\$[\d,]+ ){6}(\d+\.\d+)", ln)
            if r:
                rows.append(float(r.group(2)))
        total = re.fullmatch(r"Total \$10,730,452 (?:\$[\d,]+ ){5}(\d+\.\d+)", ln)
        if len(rows) != 26 or not total or abs(sum(rows) - float(total.group(1))) > 0.2:
            return None, f"{len(rows)} district rows, total row {ln!r}"
        return float(total.group(1)), f"raw total row of Appendix A; the 26 district rows sum to {sum(rows):.2f}"
    if cid == "lou-unmet-need-public-works-2021":
        m = re.search(r"suggests there is \$([\d,]+)\.00 in unmet need", t.joined(PLAN))
        return (int(money(m.group(1))), "joined raw text") if m else (None, "not found")
    if cid == "lou-unmet-need-paver-2021":
        ls = t.lines(PLAN)
        parts = []
        for table in ("Arterial", "Collector", "Local"):
            i = ls.index(f"Table 3.{['Arterial', 'Collector', 'Local'].index(table) + 1}.4 Unfunded Projects Table "
                         f"for All {table} Roads")
            r = re.fullmatch(r"2021 \$[\d,.]+ \$[\d,.]+ \$([\d,.]+)", ls[i + 2])
            if not r:
                return None, f"2021 row of the {table} unfunded table not found"
            parts.append(money(r.group(1)))
        total = sum(parts)
        stated = re.search(r"Metro has \$([\d,]+\.\d\d) of unfunded need", t.joined(PLAN)).group(1)
        if abs(total - money(stated)) > 1:
            return None, f"2021 unfunded rows sum to {total:,.2f}, not {stated}"
        return stated, f"2021 rows of the three unfunded-projects tables sum to {total:,.2f}, within a dollar"
    if cid == "lou-annual-maintenance-need-2022":
        ln = next(x for x in t.lines(PLAN) if x.startswith("2022 $ "))
        return int(money(ln.split()[2])), f"raw row of the maintenance table '{ln}'"
    if cid == "lou-recommended-paving-budget":
        m = re.search(r"should be expanded to \$([\d,]+) for the next fiscal year", t.joined(PLAN))
        return (int(money(m.group(1))), "joined raw text of the conclusion") if m else (None, "not found")
    if cid == "lou-paving-allocation-fy27":
        ln = next(x for x in t.lines(COUNCIL) if "paving needs of the community" in x)
        return int(re.match(r"\$(\d+) million", ln).group(1)), "parsed bulletin, paving line"
    if cid == "lou-potholes-filled-2026-ytd":
        ln = next(x for x in t.lines(SPEC) if x.startswith("Louisville crews have filled more than"))
        return int(re.search(r"more than ([\d,]+) potholes", ln).group(1).replace(",", "")), "parsed page, summary bullet"
    if cid == "lou-roads-resurfaced-2015":
        ln = next(x for x in t.lines(LPM) if "Metro-maintained roads were resurfaced during 2015" in x)
        return int(re.search(r"Nearly (\d+)", ln).group(1)), "parsed page"
    if cid == "lou-kytc-jefferson-pothole-score-fy23":
        ls = t.lines(KYTC)
        i = ls.index("JEFFERSON")
        counties = ls[i - 3:i + 5]
        if counties != ["BULLITT", "FRANKLIN", "HENRY", "JEFFERSON", "OLDHAM", "SHELBY", "SPENCER", "TRIMBLE"]:
            return None, f"county header not as expected: {counties}"
        vals = ls[i + 5:i + 5 + 72]
        return float(vals[8 * 8 + 3]), "District Five block read value by value: ninth row, fourth county"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

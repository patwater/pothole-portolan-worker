#!/usr/bin/env python3
"""Assess behavior for Sydney: re-derive every claim from its archive by a second path.

Extract read the two Resourcing Strategy PDFs as layout or reading-order text and matched whole table rows
as one pattern. This script reads them as `pdftotext -raw` lines, where the asset condition tables come out
column by column (five row labels, then five averages, five years, five next years and five shares), the
cost tables as one line of four figures under a two-line label, and the levels of service tables cell by
cell. Thousands of dollars are scaled to millions here independently.

Every figure from the draft 2026 strategy stays provisional because the document is a draft. From the 2024
strategy, the road surface overall condition and its share in condition 4 or 5 stay provisional because the
strategy gives two different latest assessments (2019 and 2022), and the defect counts because the plan
does not say how defects are identified.

Usage: python3 -I scripts/assess_sydney.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "sydney"
A = "syd-resourcing-2024"
B = "syd-resourcing-2026-draft"
DRAFT = "from the draft 2026 Resourcing Strategy, which may change before council adopts it"
JUDGMENT = {
    "syd-road-surface-overall-condition-2023": "the strategy gives two latest assessments for roads (2019 in its "
                                               "condition table, 2022 in the road section) and this figure's "
                                               "survey year is not stated",
    "syd-road-surface-poor-share-2023": "an approximate share whose survey year and basis (cost or length) are "
                                        "not stated",
    "syd-road-defects-identified-2017-18": "the plan does not say how defects are identified or what they include",
    "syd-road-defects-identified-2022-23": "the plan does not say how defects are identified or what they include",
}
for _cid in ("syd-road-pavement-avg-condition-2022", "syd-road-pavement-satisfactory-2022",
             "syd-roads-condition-4-share-2025", "syd-roads-condition-5-share-2025", "syd-roads-condition-4-target",
             "syd-road-customer-requests-fy2024", "syd-streets-opex-2024-25", "syd-streets-renewal-2024-25",
             "syd-sealed-surface-cost-to-satisfactory-2025", "syd-sealed-surface-maintenance-actual-2024-25"):
    JUDGMENT[_cid] = DRAFT


def condition_table(t, sid, label):
    """(average, latest year, share satisfactory) for road pavements, read column by column."""
    ls = t.lines(sid)
    i = ls.index(label)
    if not ls[i + 4].lower().startswith("steps and ramps"):
        raise ValueError(f"unexpected row labels: {ls[i:i + 5]}")
    return float(ls[i + 5]), ls[i + 10], int(ls[i + 20])


def cost_row(t, sid, label):
    """The four figures on the line after the label's second line ('surface course')."""
    ls = t.lines(sid)
    i = ls.index(label)
    if ls[i + 1] != "surface course":
        raise ValueError(f"line after {label!r} is {ls[i + 1]!r}")
    return [float(x.replace(",", "")) for x in ls[i + 2].split()]


HEADS = {A: "Year Operating/Maintenance Renewal Upgrade Expansion",
         B: "trend in asset expenditure for streets and structures"}


def year_row(t, sid, year):
    """The row for `year` in the road (2024) or streets and structures (2026) expenditure table."""
    ls = t.lines(sid)
    start = next(i for i, x in enumerate(ls) if HEADS[sid] in x)
    ln = next(x for x in ls[start:start + 45] if x.startswith(year + " "))
    return [float(x.replace(",", "")) for x in ln.split()[1:]]


def after(t, sid, label):
    ls = t.lines(sid)
    return ls[ls.index(label) + 1]


def derive(t, cid):
    if cid in ("syd-road-pavement-avg-condition-2019", "syd-road-pavement-satisfactory-2019"):
        avg, year, sat = condition_table(t, A, "Roads Road Pavements")
        if year != "2019":
            return None, f"latest year read as {year}"
        return (avg if "avg" in cid else sat), "pdftotext -raw condition table, Road Pavements column-major cells"
    if cid in ("syd-road-pavement-avg-condition-2022", "syd-road-pavement-satisfactory-2022"):
        avg, year, sat = condition_table(t, B, "Roads Road pavements")
        if year != "2022":
            return None, f"latest year read as {year}"
        return (avg if "avg" in cid else sat), "pdftotext -raw condition table, Road pavements column-major cells"
    if cid in ("syd-road-surface-overall-condition-2023", "syd-road-surface-poor-share-2023"):
        ln = t.line_with(A, "The overall condition of the road surface as identified in previous assessment is")
        nxt = t.line_after(A, ln)
        ov = float(re.search(r"previous assessment is ([\d.]+) and", ln).group(1))
        share = int(re.match(r"approximately (\d+)% of the road network falls within categories 4 or 5", nxt).group(1))
        return (ov if "overall" in cid else share), "pdftotext -raw lines: overall condition ... is N and / " \
                                                    "approximately M% ... categories 4 or 5"
    if cid.startswith("syd-road-defects-identified-"):
        fy = cid.rsplit("-", 2)[-2] + "/" + cid.rsplit("-", 1)[-1]
        ls = t.lines(A)
        k = ls.index("Road defects:")
        ln = next(x for x in ls[k + 1:k + 7] if x.endswith(" in " + fy))
        return int(re.match(r"• (\d+) in ", ln).group(1)), f"pdftotext -raw bullet under 'Road defects:' for {fy}"
    if cid == "syd-road-renewal-intervention-level":
        ln = t.line_with(A, "Road Condition ")
        return int(re.fullmatch(r"Road Condition (\d) Renewal", ln).group(1)), "pdftotext -raw line: Road Condition N Renewal"
    if cid in ("syd-road-opex-2022-23", "syd-road-renewal-2022-23"):
        row = year_row(t, A, "2022/23")
        v = row[0] if "opex" in cid else row[1]
        check = year_row(t, B, "2022/23")[0]
        if "opex" in cid and round(v / 1000, 1) != check:
            return None, f"2024 plan {v} thousand against 2026 draft {check} million"
        return v / 1000, "pdftotext -raw line '2022/23 ...' of the road network expenditure table, $'000 to millions"
    if cid in ("syd-sealed-surface-cost-to-satisfactory-2023", "syd-sealed-surface-maintenance-actual-2022-23"):
        row = cost_row(t, A, "Roads Sealed Roads –")
        return (row[0] if "cost" in cid else row[3]) / 1000, \
            "pdftotext -raw figures line under 'Roads Sealed Roads – / surface course', $'000 to millions"
    if cid in ("syd-sealed-surface-cost-to-satisfactory-2025", "syd-sealed-surface-maintenance-actual-2024-25"):
        row = cost_row(t, B, "Roads Sealed roads –")
        return (row[0] if "cost" in cid else row[3]), \
            "pdftotext -raw figures line under 'Roads Sealed roads – / surface course' ($m)"
    if cid == "syd-road-surface-km":
        a = re.fullmatch(r"Roads Road Surface (\d+) km [\d.]+", t.line_with(A, "Roads Road Surface "))
        b = re.match(r"(?:Roads )?Road surface (\d+) ?km ", t.line_with(B, "Road surface 330"))
        if a.group(1) != b.group(1):
            return None, "lengths differ between the two plans"
        return int(a.group(1)), "pdftotext -raw inventory lines in both plans"
    if cid in ("syd-roads-condition-4-share-2025", "syd-roads-condition-5-share-2025"):
        ls = t.lines(B)
        k = ls.index("condition 4 & 5")
        grade = "Condition 4 –" if "-4-" in cid else "Condition 5 –"
        j = ls.index(grade, k)
        if ls[k + 5:k + 7] != ["(2025 condition", "assessment)"]:
            return None, f"assessment label not where expected: {ls[k + 5:k + 7]}"
        return float(ls[j + 1].rstrip("%")), f"pdftotext -raw cells after '{grade}' in the Renewal row"
    if cid == "syd-roads-condition-4-target":
        nxt = after(t, B, "Condition 4 – less")
        return int(re.fullmatch(r"than (\d+)%", nxt).group(1)), "pdftotext -raw cells 'Condition 4 – less' / 'than N%'"
    if cid == "syd-road-customer-requests-fy2024":
        ln = t.line_with(B, "road-related")
        if after(t, B, ln) != "customer requests" or t.line_after(B, "customer requests") != "in FY2024":
            return None, "cells after the count are not 'customer requests' / 'in FY2024'"
        return int(re.fullmatch(r"([\d,]+) road-related", ln).group(1).replace(",", "")), \
            "pdftotext -raw cells: N road-related / customer requests / in FY2024"
    if cid in ("syd-streets-opex-2024-25", "syd-streets-renewal-2024-25"):
        row = year_row(t, B, "2024/25")
        return (row[0] if "opex" in cid else row[1]), "pdftotext -raw line '2024/25 ...' of the expenditure table"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

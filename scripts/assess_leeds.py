#!/usr/bin/env python3
"""Assess behavior for Leeds: re-derive every claim from its archive by a second path.

Extract read the transparency report, the news release and DfT's release as regex-stripped, flattened
text and matched rows with patterns. This script reads them through html.parser, where each table cell is
its own line, and takes each figure by its position after the table's heading line (row year, then the
red, amber and green cells). Shares are summed again here, and the pothole count is read from the annex
table cell rather than the core report's sentence.

Supported: the council's own condition shares for A, B and C roads, the potholes repaired count (core
report and annex agree), the intervention threshold, the Category 2 target (both parts of the report agree),
and the lengths and areas treated. Provisional: the unclassified road shares (mixed survey methods, which
the report says fluctuate most), the Category 3 target (the report gives two different figures), the news
release counts (no method and an undefined end date), the 2026-27 plan, and the England-wide context.

Usage: python3 -I scripts/assess_leeds.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "leeds"
TR = "leeds-transparency-report"
NEWS = "leeds-pothole-repair-speed-news"
DFT = "leeds-dft-road-conditions-2026"

U = "unclassified roads are surveyed by a mix of methods and the report says their figures fluctuate most"
RELEASE = "a council news release with no stated method; 'so far' and the weeks are not dated exactly"
ENGLAND = "England as a whole, not Leeds; context only"
JUDGMENT = {
    "leeds-u-road-red-2023": U, "leeds-u-road-red-2024": U, "leeds-u-road-red-2025": U,
    "leeds-category-3-repair-days": "the report's section A3.1 gives 28 days and its table B3.1 gives 30",
    "leeds-structural-maintenance-planned-km-2026-27": "a plan, not work done",
    "leeds-pothole-repairs-week-early-january-2026": RELEASE,
    "leeds-pothole-repairs-week-early-march-2026": RELEASE,
    "leeds-potholes-filled-2026-to-march": RELEASE,
    "leeds-england-a-road-red-2026": ENGLAND, "leeds-england-bc-road-red-2026": ENGLAND,
    "leeds-england-u-road-red-2026": ENGLAND,
}


def pct(cell):
    if not re.fullmatch(r"\d+%", cell):
        raise ValueError(cell)
    return int(cell[:-1])


def table_row(t, heading, year, width):
    """The cells after `year` in the table that follows `heading`: `width` percentages."""
    ls = t.lines(TR)
    i = ls.index(heading)
    j = ls.index(year, i)
    return [pct(c) for c in ls[j + 1:j + 1 + width]]


def after(t, heading, n):
    ls = t.lines(TR)
    i = ls.index(heading)
    return ls[i + 1:i + 1 + n]


def derive(t, cid):
    m = re.fullmatch(r"leeds-(a|bc)-road-(red|green)-(20\d\d)", cid)
    if m:
        heading = {"a": "A2.1 A roads", "bc": "A2.2 B and C roads"}[m.group(1)]
        red, amber, green = table_row(t, heading, m.group(3), 3)
        if red + amber + green != 100:
            return None, f"cells {red}, {amber}, {green} do not sum to 100"
        return (red if m.group(2) == "red" else green), f"table cells after '{heading}' and '{m.group(3)}': {red}/{amber}/{green}"
    m = re.fullmatch(r"leeds-u-road-red-(20\d\d)", cid)
    if m:
        return table_row(t, "A2.3 U roads", m.group(1), 1)[0], f"cell after '{m.group(1)}' under 'A2.3 U roads'"
    if cid == "leeds-potholes-repaired-2025-26":
        cell = after(t, "B3.2.1 - Number of potholes filled in 2025-26", 1)[0]
        temp = after(t, "Reactive repair using permanent repair methods", 3)[2]
        v = int(cell.rstrip(".").replace(",", ""))
        if int(temp.replace(",", "")) != v:
            return None, f"B3.2.2 temporary repairs cell {temp} differs from B3.2.1 {cell}"
        return v, "annex cell B3.2.1, equal to the temporary repairs cell in B3.2.2"
    if cid in ("leeds-pothole-intervention-depth", "leeds-category-2-repair-days", "leeds-category-3-repair-days"):
        cells = after(t, "Pothole (Carriageway)", 5)
        if cid.endswith("depth"):
            return int(cells[0].split()[-1].removesuffix("mm")), f"threshold cell '{cells[0]}'"
        cell = cells[3] if "category-2" in cid else cells[4]
        return int(re.search(r"(\d+) [Cc]alendar [Dd]ays", cell).group(1)), f"target cell '{cell}' in the pothole row of B3.1"
    if cid.endswith("-2025-26") and cid.startswith(("leeds-preventative", "leeds-structural-maintenance-km", "leeds-patching")):
        ls = t.lines(TR)
        i = ls.index("B2.1 Road resurfacing and surface treatments")
        j = ls.index("2025-26", i)
        prev, struct, patch = ls[j + 1:j + 4]
        v = {"leeds-preventative-treatment-km-2025-26": float(prev.removesuffix("km")),
             "leeds-structural-maintenance-km-2025-26": float(struct.removesuffix("km")),
             "leeds-patching-area-2025-26": int(patch.removesuffix("m2"))}[cid]
        return v, f"B2.1 cells after '2025-26': {prev}, {struct}, {patch}"
    if cid == "leeds-structural-maintenance-planned-km-2026-27":
        ls = t.lines(TR)
        i = ls.index("B2.1 Road resurfacing and surface treatments")
        j = ls.index("2026-27 projected", i)
        return float(ls[j + 2].removesuffix("km")), f"B2.1 projected row, second cell '{ls[j + 2]}'"
    if cid.startswith("leeds-pothole-repairs-week-"):
        ln = t.line_with(NEWS, "repairs in the first full week of January")
        nums = [int(x.replace(",", "")) for x in re.findall(r"\b\d[\d,]*\b", ln)]
        return (nums[0] if "january" in cid else nums[1]), f"release line, numbers in order {nums}"
    if cid == "leeds-potholes-filled-2026-to-march":
        ln = t.line_with(NEWS, "filled so far in 2026")
        return int(ln.split("with ")[1].split()[0]), "release line, word after 'with'"
    if cid.startswith("leeds-england-"):
        needle = {"a": "local ‘A' road that", "bc": "‘B' and ‘C' road that", "u": "unclassified road that"}[cid.split("-")[2]]
        ln = next(x for x in t.lines(DFT) if x.startswith(needle) and "to be" in x)
        return int(ln.split("to be ")[1].split("%")[0]), f"headline line beginning {needle!r}"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

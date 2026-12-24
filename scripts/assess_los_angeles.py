#!/usr/bin/env python3
"""Assess behavior for Los Angeles: re-derive every claim from its archive by a second path.

Extract read both pages through extract_common's regex HTML stripper as one collapsed string. This
script reads them through html.parser, where each cell of StreetsLA's storm table is a text node of
its own: the three lines that follow the first 'Potholes' cell are the pothole row. The resurfacing
cycles and the mayor's figures are taken from the joined html.parser text by short phrases.

Usage: python3 -I scripts/assess_los_angeles.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "los-angeles"
STATS = "streetsla-current-statistics"
MAYOR = "la-mayor-pothole-surge"
JUDGMENT = {
    "la-potholes-repaired-since-dec-storm-2026": "a rounded lower bound in a press release",
    "la-repaving-goal-2026": "a stated plan written as 'at least 120+'",
    "la-resurfacing-cycle-select": "an average cycle with no period stated",
    "la-resurfacing-cycle-local": "an average cycle with no period stated",
}
ROW = {"la-storm-pothole-requests-closed-2024": (0, "service requests closed"),
       "la-storm-pothole-repairs-2024": (1, "individual repairs"),
       "la-storm-pothole-area-2024": (2, "square feet")}


def derive(t, cid):
    if cid in ROW:
        ls = t.lines(STATS)
        i = ls.index("Potholes")
        if "Winter Storm Emergency Response Statistics (2/4/24 through 3/12/24)" not in ls[i - 3:i]:
            return None, "first Potholes cell is not under the storm table heading"
        k, label = ROW[cid]
        cell = ls[i + 1 + k]
        m = re.fullmatch(rf"([\d,]+) {label}", cell)
        if not m:
            return None, f"cell {k} of the pothole row reads {cell!r}"
        j = ls.index("Potholes", i + 1)
        if ls[i + 1:i + 4] != ls[j + 5:j + 8]:
            return None, "mobile view of the table disagrees"
        return int(m.group(1).replace(",", "")), f"html.parser cells after 'Potholes': cell {k}; the mobile view agrees"
    if cid.startswith("la-resurfacing-cycle-"):
        j = t.joined(STATS)
        m = re.search(r"every (\d+) to (\d+) years for \"select streets\".*?and (\d+) to (\d+) years for \"local streets\"", j)
        a, b = (m.group(1), m.group(2)) if cid.endswith("select") else (m.group(3), m.group(4))
        return f"{a} to {b}", "joined html.parser text of the Pavement Preservation section"
    if cid == "la-potholes-repaired-since-dec-storm-2026":
        j = t.joined(MAYOR)
        return int(re.search(r"repaired more than ([\d,]+)", j).group(1).replace(",", "")), "joined html.parser text"
    if cid == "la-repaving-goal-2026":
        j = t.joined(MAYOR)
        if "by the end of 2026" not in j:
            return None, "goal year not found"
        return int(re.search(r"repave at least (\d+)", j).group(1)), "joined html.parser text"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

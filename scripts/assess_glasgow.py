#!/usr/bin/env python3
"""Assess behavior for Glasgow: re-derive every claim from its archive by a second path.

Extract read the STV News pages and the Transport Scotland chapter as regex-stripped, flattened text
and matched whole sentences. This script reads them through html.parser, finds the one paragraph line
that holds each figure, and takes the figure by splitting that line on fixed words rather than by the
extract pattern. Shares and orderings are recomputed here from the line's own parts.

Every Glasgow claim stays provisional. The press figures are a reporter's account of council documents
that were not archived, and the two Road Condition Indicator shares are for Scotland's local authority
roads as a whole, not for Glasgow.

Usage: python3 -I scripts/assess_glasgow.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "glasgow"
SHORT = "gla-stv-investment-shortfall"
COMPL = "gla-stv-17000-complaints"
INV = "gla-stv-119m-investment"
STS = "gla-scottish-transport-statistics-2023-ch4"

PRESS = "a press report of a council document that was not archived"
FOI = "freedom of information counts as reported by the press; the council's own release was not archived"
SCOT = "a figure for all of Scotland's local authority roads, not for Glasgow"
JUDGMENT = {
    "gla-carriageway-steady-state-need-2023": PRESS,
    "gla-footway-major-deterioration-2023": PRESS + ", with no survey method or coverage stated",
    "gla-footway-minor-deterioration-2023": PRESS + ", with no survey method or coverage stated",
    "gla-pothole-reports-2023-24-to-feb": FOI + "; eleven months only",
    "gla-pothole-reports-2022-23": FOI + "; the article does not define the year",
    "gla-pothole-reports-2021-22": FOI + "; the article does not define the year",
    "gla-resurfacing-projects-2023-24": PRESS + " (a spokesman's quotation)",
    "gla-carriageways-resurfaced-2025-26-to-feb": PRESS + "; part of a year",
    "gla-planned-resurfacing-km-to-march-2027": PRESS + "; a plan, not work done",
    "gla-scotland-la-a-road-rci-2022-23": SCOT,
    "gla-scotland-la-network-rci-2022-23": SCOT,
}


def money(word):
    """'£12.85m' -> 12.85"""
    w = word.strip(".,;:'\"").lstrip("£")
    return float(w[:-1]) if w.endswith("m") else None


def derive(t, cid):
    if cid == "gla-carriageway-steady-state-need-2023":
        ln = next(x for x in t.lines(SHORT) if x.startswith("Officials recommend an annual investment"))
        words = ln.split()
        figures = [money(w) for w in words if w.startswith("£")]
        rec, now, steady = figures
        if not now < steady < rec:
            return None, f"figures out of order in line: {figures}"
        return steady, "html.parser line beginning 'Officials recommend', third pound figure (after recommended and current)"
    if cid in ("gla-footway-major-deterioration-2023", "gla-footway-minor-deterioration-2023"):
        ln = t.line_with(SHORT, "of footways are in")
        pcts = [float(x) for x in re.findall(r"(\d+(?:\.\d+)?)%", ln.split(". It showed")[0])]
        if len(pcts) != 3 or not 99 <= sum(pcts) <= 100.5:
            return None, f"footway shares {pcts} do not come to about 100"
        val = pcts[1] if cid.endswith("major-deterioration-2023") else pcts[2]
        return val, f"footway line's percentages {pcts} sum to {sum(pcts):.1f}; " + ("second" if "major" in cid else "third")
    if cid.startswith("gla-pothole-reports-"):
        ln = t.line_with(COMPL, "between 2021 and 2022")
        counts = [int(x.replace(",", "")) for x in re.findall(r"\b\d{1,3},\d{3}\b", ln)]
        if len(counts) != 3:
            return None, f"expected three counts in line, found {counts}"
        pick = {"gla-pothole-reports-2023-24-to-feb": 0, "gla-pothole-reports-2022-23": 1, "gla-pothole-reports-2021-22": 2}[cid]
        if pick == 1:
            other = t.line_with(SHORT, "potholes reports were over")
            floor = int(other.split("over ")[1].split()[0].rstrip(".,").replace(",", ""))
            if counts[1] < floor:
                return None, f"2022-23 count {counts[1]} below the other article's 'over {floor}'"
        return counts[pick], f"comma-grouped counts in the html.parser line, in order {counts}, item {pick + 1}"
    if cid == "gla-resurfacing-projects-2023-24":
        ln = t.line_with(COMPL, "roads resurfacing projects")
        return int(ln.split("A total of ")[1].split()[0]), "quotation line, word after 'A total of'"
    if cid == "gla-carriageways-resurfaced-2025-26-to-feb":
        ln = t.line_with(INV, "so far this financial year")
        return int(ln.split("resurfacing work on ")[1].split()[0]), "html.parser line, word after 'resurfacing work on'"
    if cid == "gla-planned-resurfacing-km-to-march-2027":
        ln = t.line_with(INV, "by March 2027")
        w = ln.split("around ")[1].split()[0]
        return int(w.removesuffix("km")), f"html.parser line, word after 'around' ({w})"
    if cid in ("gla-scotland-la-a-road-rci-2022-23", "gla-scotland-la-network-rci-2022-23"):
        ln = t.line_with(STS, "National Road Condition Indicator (RCI) showed")
        pcts = [int(x) for x in re.findall(r"(\d+)%", ln)]
        if len(pcts) != 2 or not ln.startswith("In 2022-23"):
            return None, f"RCI line not as expected: {pcts}"
        return pcts[0] if "a-road" in cid else pcts[1], f"Road Maintenance line beginning 'In 2022-23', percentages {pcts}"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

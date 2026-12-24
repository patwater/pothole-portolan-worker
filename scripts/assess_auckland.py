#!/usr/bin/env python3
"""Assess behavior for Auckland: re-derive every claim from its archive by a second path.

Extract read the PDFs in layout mode (or reading order) as whitespace-collapsed text and the
releases through a regex HTML stripper. This script reads the `pdftotext -raw` lines, where the
monthly report's commentary boxes print one phrase a line and the asset management plan's Table 7-7
prints each measure's two figures on one line after its label, and reads the releases through
html.parser.

The one figure that rests on layout alone is the rural ride-quality result for October to December
2022, printed only in the summary table: the raw lines list five quarter results without labels, so
this script takes the one that no commentary box assigns to another measure, and keeps the claim
provisional.

Usage: python3 -I scripts/assess_auckland.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "auckland"
MI = "at-monthly-indicators"
AMP = "at-asset-management-plan"
PROMISE = "at-pothole-promise-kept"
RENO = "at-road-reno-record"

JUDGMENT = {
    "akl-ste-rural-2022-q4": "printed only in the summary table, read by elimination from the unlabelled raw lines",
    "akl-ste-urban-2022-q4": "the report marks the quarter as a non-reporting period for this measure",
    "akl-road-assets-acceptable-2022-q4": "the report marks the quarter as a non-reporting period, and acceptable is not "
                                          "defined",
    "akl-road-assets-acceptable-2021-22": "acceptable condition is not defined in the source",
    "akl-pavement-moderate-or-better-2020": "the basis of the share (value or length) is not stated",
    "akl-pavement-surface-very-poor-2020": "the basis of the share (value, length or area) is not stated",
    "akl-pavement-base-very-poor-2020": "the basis of the share (value, length or area) is not stated",
    "akl-pavement-base-very-poor-value-2020": "a value of assets in very poor condition, not a costed backlog",
    "akl-requests-answered-in-time-2019-20": "converted from a proportion printed as 0.823",
    "akl-sealed-network-renewed-2023-24": "the year is inferred from a quote that says last year",
    "akl-resurfaced-km-2024-25": "an approximate figure in a quote; the year is inferred",
    "akl-potholes-filled-first-five-weeks": "a five-week count from a media release",
    "akl-potholes-within-target-first-five-weeks": "a self-reported five-week result from a media release",
    "akl-resurfaced-km-2025-26-to-june": "a count to 11 June 2026, before the financial year closed",
    "akl-asphalt-km-2025-26-to-june": "a count to 11 June 2026, before the financial year closed",
    "akl-chip-seal-km-2025-26-to-june": "a count to 11 June 2026, before the financial year closed",
    "akl-rehabilitation-km-2025-26-to-june": "a count to 11 June 2026, before the financial year closed",
    "akl-resurfaced-km-2022-23-to-january": "a part-year count seven months into the financial year",
    "akl-resurfaced-share-2022-23-to-january": "a part-year share; whether by length or area is not stated",
}


def f(s):
    x = float(s)
    return int(x) if re.fullmatch(r"\d+", s) else x


def after(lines, i, pattern):
    """Search the joined text of the few lines from i on."""
    return re.search(pattern, " ".join(lines[i:i + 4]))


def derive(t, cid):
    if cid == "akl-ste-urban-2022-q4":
        ls = t.lines(MI)
        hits = [re.match(r"([\d.]+)% of urban roads met", ls[i + 1]).group(1)
                for i, ln in enumerate(ls) if ln == "December 2022 Quarter," and ls[i + 1].endswith(("met", "met road"))]
        if len(set(hits)) != 1:
            return None, f"urban commentary boxes disagree: {hits}"
        return f(hits[0]), "raw lines: two commentary boxes, 'N% of urban roads met'"
    if cid == "akl-ste-rural-2022-q4":
        ls = t.lines(MI)
        # The summary table runs over two pages; the second, which holds the road measures, starts at the last heading.
        start = max(i for i, ln in enumerate(ls) if ln == "1.1 SOI performance measures" and ls[i + 1].startswith("Jul Aug"))
        quarter = [re.match(r"2022 Quarter: ([\d.]+)%$", ln).group(1) for ln in ls[start:start + 120]
                   if re.match(r"2022 Quarter: [\d.]+%$", ln)]
        j = t.joined(MI)
        assigned = {re.search(r"([\d.]+)% of urban roads met", j).group(1),
                    re.search(r"assets in acceptable condition is ([\d.]+)%", j).group(1),
                    re.search(r"footpaths in acceptable condition was ([\d.]+)%", j).group(1),
                    "91.6"}
        rest = [q for q in quarter if q not in assigned]
        if len(rest) != 1 or "Rural: 88%" not in ls[start:start + 120]:
            return None, f"summary quarter values {quarter} leave {rest} after elimination"
        return f(rest[0]), "raw summary lines: the one quarter result not assigned to urban STE, road assets, footpaths or PT"
    if cid in ("akl-ste-urban-2021-22", "akl-ste-rural-2021-22"):
        j = t.joined(MI)
        which = "urban" if "urban" in cid else "rural"
        m = re.search(rf"\(STE\) for all {which} roads was (\d+)%", j)
        return int(m.group(1)), "raw lines: 'FY 21/22 result ... (STE) for all X roads was N%'"
    if cid.startswith("akl-ste-target-"):
        which = "Urban" if "urban" in cid else "Rural"
        ls = t.lines(MI)
        return int(re.fullmatch(rf"{which}: (\d+)%", next(ln for ln in ls if ln.startswith(f"{which}: "))).group(1)), \
            "raw summary line 'Rural: N%' / 'Urban: N%' under the SOI 2022/23 target column"
    if cid == "akl-road-assets-acceptable-2022-q4":
        return f(re.search(r"road assets in acceptable condition is ([\d.]+)%", t.joined(MI)).group(1)), "raw commentary box"
    if cid == "akl-road-assets-acceptable-2021-22":
        return f(re.search(r"road assets in acceptable conditions was ([\d.]+)%", t.joined(MI)).group(1)), "raw commentary box"
    if cid in ("akl-resurfaced-km-2022-23-to-january", "akl-resurfaced-share-2022-23-to-january"):
        ln = t.line_after(MI, "This financial year-to-date,")
        m = re.match(r"([\d.]+) km, or ([\d.]+) %", ln)
        if t.line_with(MI, "(148.3 km)") != "2.15% (148.3 km)":
            return None, "summary line differs from the commentary"
        return f(m.group(1) if "km" in cid else m.group(2)), "raw lines: 'N km, or P %, of local'"
    if cid == "akl-resurfacing-target-2022-23":
        return f(re.search(r"SOI target \(([\d.]+)%\)", t.line_with(MI, "SOI target (5")).group(1)), "raw line 'SOI target (N%)'"
    if cid in ("akl-requests-answered-in-time-12m-to-january-2023", "akl-requests-answered-in-time-target-2022-23"):
        ls = t.lines(MI)
        i = ls.index("12 month to the end of")
        got = re.fullmatch(r"January 2023: ([\d.]+)%", ls[i + 1]).group(1)
        tgt = re.fullmatch(r"\(SOI target (\d+)%\)", ls[i + 2]).group(1)
        return f(got if "12m" in cid else tgt), "raw lines: '12 month to the end of' / 'January 2023: N%' / '(SOI target T%)'"
    if cid == "akl-pavement-moderate-or-better-2020":
        ln = t.line_with(AMP, "Road pavement Replacement value")
        return int(re.search(r"(\d+)% rated moderate or better", ln).group(1)), "raw line: Road pavement ... N% rated moderate or better"
    if cid in ("akl-pavement-surface-very-poor-2020", "akl-pavement-base-very-poor-2020"):
        m = re.search(r"([\d.]+) per cent of road pavement surfaces and ([\d.]+) per cent of road pavement bases", t.joined(AMP))
        return f(m.group(1) if "surface" in cid else m.group(2)), "raw lines: section 7.1.2 sentence"
    if cid in ("akl-carriageway-acceptable-2019-20", "akl-ste-rural-2019-20", "akl-ste-urban-2019-20"):
        ls = t.lines(AMP)
        i = ls.index("Percentage of carriageway surface in")
        rows = [ln for ln in ls[i:i + 12] if re.fullmatch(r"\d+% \d+%", ln)]
        if len(rows) != 3:
            return None, f"Table 7-7 rows not found: {rows}"
        k = {"carriageway": 0, "rural": 1, "urban": 2}[next(x for x in ("carriageway", "rural", "urban") if x in cid)]
        return int(rows[k].split()[0].rstrip("%")), "raw lines: Table 7-7, first figure of each 'N% T%' row (2019/2020)"
    if cid == "akl-requests-answered-in-time-2019-20":
        ls = t.lines(AMP)
        i = ls.index("within specified timeframes")
        p = re.fullmatch(r"(0\.\d+) (0\.\d+)", ls[i + 1]).group(1)
        return round(float(p) * 100, 1), "raw lines: Table 7-7 '0.823 0.85' after the measure, times 100"
    if cid == "akl-pavement-base-very-poor-value-2020":
        return int(re.search(r"\(\$(\d+) million\) in very poor condition", t.line_with(AMP, "in very poor condition.")).group(1)), \
            "raw line: ($N million) in very poor condition"
    if cid == "akl-sealed-road-maintenance-need-2021":
        return f(re.search(r"routine maintenance is \$([\d.]+) million", t.line_with(AMP, "routine maintenance is")).group(1)), "raw line"
    if cid == "akl-sealed-road-renewals-need-2021-22":
        ls = t.lines(AMP)
        i = ls.index(next(ln for ln in ls if ln.startswith("Table 7-6:")))
        row = next(ln for ln in ls[i:i + 40] if ln.startswith("Total $"))
        parts = next(ln for ln in ls[i:i + 40] if ln.startswith("Pavement rehabilitation $"))
        return f(row.split()[1].lstrip("$")), f"raw lines: Table 7-6 Total row, first column (rehabilitation row {parts.split()[2]})"
    if cid in ("akl-potholes-filled-first-five-weeks", "akl-potholes-within-target-first-five-weeks"):
        m = re.search(r"(\d+) potholes have been filled with (\d+)% of these", t.line_with(PROMISE, "five weeks since"))
        return int(m.group(1) if "filled" in cid else m.group(2)), "html.parser text: N potholes have been filled with P%"
    if cid == "akl-pothole-promise-24-hours":
        return int(re.search(r"repair (\d+)% of potholes within 24 hours", t.line_with(PROMISE, "pothole promise is")).group(1)), "html.parser text"
    if cid == "akl-pothole-promise-other-roads-days":
        word = re.search(r"sets a (\w+) working day", t.line_with(PROMISE, "working day response")).group(1)
        return {"five": 5}.get(word), f"html.parser text: a {word} working day response time"
    if cid in ("akl-sealed-network-renewed-2023-24", "akl-sealed-network-renewal-plan-2024-25"):
        m = re.search(r"renewed ([\d.]+)% by area .* increase this to ([\d.]+)%", t.line_with(PROMISE, "Last year we renewed"))
        return f(m.group(1) if "renewed" in cid else m.group(2)), "html.parser text: quote in the release"
    if cid == "akl-summer-road-reno-commitment-2024-25":
        return int(re.search(r"more than (\d+) km", t.line_with(PROMISE, "Summer Road Reno")).group(1)), "html.parser text"
    if cid.endswith("-km-2025-26-to-june"):
        m = re.search(r"completed (\d+)km of resurfacing \(comprising (\d+)km of asphalt, (\d+)km of chip seal and (\d+)km",
                      t.line_with(RENO, "To date AT has completed"))
        tot, a, c, r = (int(x) for x in m.groups())
        if a + c + r != tot:
            return None, "parts do not sum"
        k = {"akl-resurfaced": tot, "akl-asphalt": a, "akl-chip-seal": c, "akl-rehabilitation": r}
        return k[cid.rsplit("-km-", 1)[0]], "html.parser text, parts summed to the total"
    if cid == "akl-resurfaced-km-2024-25":
        return int(re.search(r"achieved about (\d+)km", t.line_with(RENO, "Last year we achieved")).group(1)), "html.parser text"
    if cid == "akl-resurfacing-need-km-per-year":
        return re.search(r"\((\d+-\d+)km\)", t.line_with(RENO, "needs to be resurfaced")).group(1), "html.parser text"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

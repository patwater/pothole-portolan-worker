#!/usr/bin/env python3
"""Assess behavior for Portland, Oregon: re-derive every claim from its archive by a second path.

Extract read the archives as flattened layout or reading-order text with regular expressions. This script
reads PDFs as `pdftotext -raw` lines and HTML through html.parser, finds the line that carries each figure and
splits it, and where a second figure in the same source should agree, checks it: the map's citywide PCI against
the lane-mile weighted average of its two street classes, the 2021 unmet need against its own ten-year
annualised column, the 2018 repair gap against the appendix table's Transportation total, the 2025 lane miles
against the district columns, and ODOT's Portland row against its own total.

Kept provisional: figures from a report marked as a draft, ODOT's unverified city-submitted miles, condition
figures from a news release or a report that does not describe the survey, and rounded prose estimates.

Usage: python3 -I scripts/assess_portland.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "portland"
MAP = "pdx-citywide-pavement-map"
NEWS = "pdx-march-madness-2024"
FOS = "pdx-fos-annual-report-2025"
AM21 = "pdx-asset-mgmt-2021"
AM18 = "pdx-assets-2018"
AUD13 = "pdx-audit-transport-funding-2013"
ODOT = "pdx-odot-condition-2025"

DRAFT = "the Fixing Our Streets 2025 report is marked as a revised draft, so its figures could change"
RELEASE = "a condition figure stated in a news release that does not describe the survey"
JUDGMENT = {
    "pdx-pavement-need-annual-2025": DRAFT,
    "pdx-pavement-allocation-annual-2025": DRAFT + "; also a rounded range in prose",
    "pdx-fos-lane-miles-paved-2025": DRAFT,
    "pdx-fos-pothole-budget-2024-2028": DRAFT,
    "pdx-fos-pothole-spent-2025": DRAFT,
    "pdx-odot-federal-aid-poor-miles-2025": "city-submitted miles that ODOT says it did not test or verify",
    "pdx-pci-2008": RELEASE,
    "pdx-pci-network-march-2024": RELEASE + ", and it differs by one point from the 2024 map",
    "pdx-pavement-poor-share-2018": "the report does not say when the streets were rated or whether the share is "
                                    "by lane miles or by value",
    "pdx-pothole-reports-two-weeks-2024": "the two weeks are not dated and the count followed a public appeal",
    "pdx-paving-maintenance-funding-2008-2024": "a rounded figure in a news release, not a budget series",
    "pdx-fos-pavement-repair-2016-2020": "a rounded prose figure that may be the value of repair addressed rather "
                                         "than spending",
}


def num(s):
    s = s.replace(",", "").replace("$", "")
    return int(s) if s.isdigit() else float(s)


def map_row(t, label):
    ls = t.lines(MAP)
    i = ls.index(label)
    m = re.fullmatch(r"streets ([\d,]+) (\d+)", ls[i + 1])
    return num(m.group(1)), int(m.group(2))


def derive(t, cid):
    if cid in ("pdx-pci-citywide-2024", "pdx-pci-busy-streets-2024", "pdx-pci-local-streets-2024"):
        ls = t.lines(MAP)
        if "Pavement Condition, 2024" not in ls:
            return None, "map title line not found"
        bm, bp = map_row(t, "Busy")
        lm, lp = map_row(t, "Local")
        if cid.endswith("busy-streets-2024"):
            return bp, f"raw line after 'Busy': streets {bm:,} {bp}"
        if cid.endswith("local-streets-2024"):
            return lp, f"raw line after 'Local': streets {lm:,} {lp}"
        i = ls.index("AVERAGE PCI")
        city = int(ls[i + 1])
        w = (bm * bp + lm * lp) / (bm + lm)
        if round(w) != city:
            return None, f"weighted {w:.2f} does not round to {city}"
        return city, f"raw line after 'AVERAGE PCI', equal to the lane-mile weighted average {w:.1f} rounded"
    if cid.startswith("pdx-pot") or cid in ("pdx-pci-2008", "pdx-pci-network-march-2024",
                                            "pdx-paving-maintenance-funding-2008-2024"):
        j = t.joined(NEWS)
        pats = {
            "pdx-potholes-filled-march-2024": r"\(March 21, 2024\) In a special two-week \"March Madness\" campaign, "
                                              r"crews .{0,80}? filled ([\d,]+) potholes",
            "pdx-potholes-filled-winter-2024": r"Feb\. 26, PBOT crews filled almost ([\d,]+) potholes",
            "pdx-pothole-reports-two-weeks-2024": r"triple the normal volume, with ([\d,]+) reports received in two weeks",
            "pdx-pothole-repair-goal-days": r"Crews have a goal of filling potholes within (\d+) days",
            "pdx-pci-2008": r"in 2008, the citywide pavement network had a pavement condition index \(PCI\) rating of "
                            r"(\d+) \(out of 100\)",
            "pdx-pci-network-march-2024": r"network pavement condition index is at (\d+) \(on the cusp",
            "pdx-paving-maintenance-funding-2008-2024": r"between 2008-2024 has hovered around \$(\d+) million a year",
            "pdx-pothole-repair-unit-cost": r"cost about \$(\d+) each to repair",
        }
        m = re.search(pats[cid], j)
        if not m:
            return None, "sentence not found in parsed release"
        if cid == "pdx-pothole-repair-goal-days" and "goal of filling potholes within 30 days of receiving a report" not in j:
            return None, "second statement of the goal not found"
        return num(m.group(1)), "parsed release text, sentence re-matched"
    if cid in ("pdx-pavement-need-annual-2025", "pdx-pavement-allocation-annual-2025"):
        ls = t.lines(FOS)
        if cid.endswith("need-annual-2025"):
            ln = t.line_with(FOS, "million annually for the next ten years")
            return num(re.search(r"is \$(\d+) million annually", ln).group(1)), f"raw line '{ln}'"
        ln = t.line_with(FOS, "million allocated annually for all pavement activities")
        m = re.search(r"\$(\d+)-(\d+) million", ln)
        return f"{m.group(1)}-{m.group(2)}", f"raw line '{ln}'"
    if cid == "pdx-fos-lane-miles-paved-2025":
        ln = t.line_with(FOS, "Lane-miles paved in 2025")
        vals = [float(x) for x in ln.split()[4:]]
        if abs(sum(vals[:4]) - vals[4]) > 0.05:
            return None, f"districts {vals[:4]} do not sum to {vals[4]}"
        tot = next(x for x in t.lines(FOS) if x.startswith("Total ") and x.endswith(" 15.6"))
        return vals[4], f"raw table line split into four districts and total; expenditures table total line '{tot}'"
    if cid in ("pdx-fos-pothole-budget-2024-2028", "pdx-fos-pothole-spent-2025"):
        ln = next(x for x in t.lines(FOS) if x.startswith("Potholes $"))
        parts = ln.split()
        bud, spent = num(parts[1]), num(parts[2])
        return (bud if cid.endswith("budget-2024-2028") else spent), f"raw table line, columns 2 and 3 of '{ln[:60]}'"
    if cid.startswith("pdx-pavement-unmet-need"):
        cls = "Busy" if "busy" in cid else "Local"
        ln = t.line_with(AM21, f"Pavement – {cls} Streets")
        m = re.fullmatch(rf"Pavement – {cls} Streets \$([\d,]+) M \$([\d,]+) M", ln)
        total, annual = num(m.group(1)), num(m.group(2))
        if total != annual * 10:
            return None, f"total {total} is not ten times the annualised {annual}"
        return total, f"raw table line; ten times the annualised column ({annual})"
    if cid == "pdx-fos-pavement-repair-2016-2020":
        ln = t.line_with(AM21, "addressed $16M for pavement repair")
        return num(re.search(r"addressed \$(\d+)M", ln).group(1)), f"raw line '{ln}'"
    if cid == "pdx-pavement-poor-share-2018":
        ln = t.line_with(AM18, "are in poor or very poor condition (")
        prev = t.lines(AM18)[t.lines(AM18).index(ln) - 1]
        if "improved streets" not in prev:
            return None, f"preceding line not about improved streets: {prev}"
        return int(re.search(r"\((\d+) percent", ln).group(1)), f"raw line '{ln}'"
    if cid == "pdx-fos-lane-miles-to-2018":
        ln = t.line_with(AM18, "lane-miles of pavement improvements")
        return int(re.search(r"more than (\d+) lane-miles", ln).group(1)), f"raw line '{ln}'"
    if cid == "pdx-rrr-gap-2018":
        ln = t.line_with(AM18, "Total Transportation $295.5")
        a, b, c, d = (float(x.strip("$")) for x in ln.split()[2:6])
        if round(a + b + c, 1) != d:
            return None, f"appendix columns do not sum: {ln}"
        return a, f"appendix line '{ln}', whose R/R/R, mandate and capacity columns sum to its total"
    if cid == "pdx-audit-contract-paving-cut-2013":
        ln = t.line_with(AUD13, "million reduction in contract paving work")
        return float(re.search(r"\$(\d+\.\d) million", ln).group(1)), f"raw line '{ln}'"
    if cid == "pdx-odot-federal-aid-poor-miles-2025":
        ln = t.line_with(ODOT, "Portland 142")
        g, f, p, tot = (int(x) for x in ln.split()[1:5])
        if g + f + p != tot:
            return None, f"row does not sum: {ln}"
        return p, f"raw line '{ln}', poor column; good, fair and poor sum to the total"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

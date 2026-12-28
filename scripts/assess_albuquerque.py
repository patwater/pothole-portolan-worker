#!/usr/bin/env python3
"""Assess behavior for Albuquerque: re-derive every claim from its archive by a second path.

Extract read the archives as flattened layout or reading-order text with regular expressions. This script
reads PDFs as `pdftotext -raw` lines and HTML through html.parser and takes each figure from its own line,
repeating the checks that the source allows: the 2008 treatments against their total, the need's three parts
against its total, the 1999 table's rows recomputed into shares, the report card's shares summing to 100, the bond
question against its listed total, and the paving line in both 2025 documents.

Kept provisional: the 2008 condition count (ratings spread over 1999-2007, method not described) and need (parts
sum to half a million more, dollar year not stated), the professional society's secondhand figures, the initial
capital request (its own total column does not add up) and the Year in Review's rounded figure in a draft file.

Usage: python3 -I scripts/assess_albuquerque.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "albuquerque"
DMD08 = "abq-dmd-street-maintenance-2008"
PR04 = "abq-progress-report-streets-2004"
ASCE = "abq-asce-nm-roads"
BONDS = "abq-street-bonds-2025"
CIP = "abq-cip-request-summary-2025"
YIR = "abq-mayor-year-in-review-2024"
P311 = "abq-311-performance-reports"

SECOND = "a professional society's report card citing the city's survey, not the survey itself"
JUDGMENT = {
    "abq-poor-lane-miles-2008": "the briefing's ratings span 1999 to 2007 and its rating method is not described",
    "abq-maintenance-need-2008": "the three parts sum to half a million dollars more than the stated total, and the "
                                 "dollar year is not stated",
    "abq-poor-share-2011": SECOND,
    "abq-mill-inlay-need-2012": SECOND + "; the year of the lane-mile count is not stated",
    "abq-streets-request-2025": "an initial request whose own total column does not add up for this row",
    "abq-potholes-repaired-2024": "a rounded figure in a promotional summary whose file name marks it as a draft",
}


def num(s):
    s = s.replace(",", "").replace("$", "")
    return int(s) if s.isdigit() else float(s)


def table_1999(t):
    rows = {}
    for ln in t.lines(PR04):
        m = re.fullmatch(r"(Excellent|Good|Fair|Poor|Very Poor) ((?:\d+--[\d.]+% ?){6})", ln)
        if m:
            rows[m.group(1)] = [int(x.split("--")[0]) for x in m.group(2).split()]
    return rows


def derive(t, cid):
    if cid == "abq-street-program-annual-2008":
        ln = t.line_with(DMD08, "TOTAL PROGRAM IS")
        return num(re.search(r"\$(\d+) MILLION", ln).group(1)), f"raw line '{ln}'"
    if cid in ("abq-lane-miles-maintained-2000-2007", "abq-street-investment-2000-2007"):
        ls = t.lines(DMD08)
        i = ls.index("Total Lane Miles Maintained = 2333")
        total = int(ls[i].split("= ")[1])
        parts = [int(x) for x in re.findall(r"(\d+) [A-Z]", ls[i + 1])]
        if sum(parts) != total:
            return None, f"treatments {parts} do not sum to {total}"
        if cid.endswith("maintained-2000-2007"):
            return total, f"raw lines; treatments {parts} sum to {total}"
        return num(re.search(r"=\$(\d+) mil", ls[i + 2]).group(1)), f"raw line '{ls[i + 2]}'"
    if cid == "abq-poor-lane-miles-2008":
        ln = t.line_with(DMD08, "out of 4900 lane miles)")
        return int(re.search(r"\((\d+) out of", ln).group(1)), f"raw line '{ln}'"
    if cid == "abq-maintenance-need-2008":
        ls = t.lines(DMD08)
        i = next(k for k, x in enumerate(ls) if x.startswith("Total Maintenance need"))
        parts = [float(re.search(r"\$([\d.]+) Million", x).group(1)) for x in ls[i - 3:i]]
        total = num(re.search(r"\$(\d+) Million", ls[i]).group(1))
        if abs(sum(parts) - total) > 1:
            return None, f"parts {parts} vs {total}"
        return total, f"raw line '{ls[i]}'; the three preceding lines give {parts}"
    if cid in ("abq-arterial-poor-share-1999", "abq-residential-poor-share-1999"):
        rows = table_1999(t)
        col = 1 if "arterial" in cid else 4
        total = sum(r[col] for r in rows.values())
        return round((rows["Poor"][col] + rows["Very Poor"][col]) / total * 100, 1), \
            f"raw table lines, column {col + 1}: poor + very poor over {total} lane miles"
    if cid == "abq-poor-share-2011":
        ls = t.lines(ASCE)
        ln = next(x for x in ls if re.fullmatch(r"(?:[\d.]+% ){4}[\d.]+%", x))
        v = [float(x.rstrip("%")) for x in ln.split()]
        if abs(sum(v) - 100) > 0.2:
            return None, f"shares sum to {sum(v)}"
        return round(v[3] + v[4], 1), f"raw line '{ln}', last two shares"
    if cid == "abq-mill-inlay-need-2012":
        ls = t.lines(ASCE)
        i = ls.index("1,170 lane miles in poor and very poor")
        return num(re.search(r"take \$(\d+) million", ls[i + 1]).group(1)), f"raw line '{ls[i + 1]}'"
    if cid == "abq-street-bonds-2025":
        q = num(re.search(r"issue \$([\d,]+)", t.lines(BONDS)[1]).group(1))
        tot = num(t.line_with(BONDS, "Total Street Bonds").split("$")[1])
        if q != tot:
            return None, f"question {q} vs total {tot}"
        return tot, "raw 'Total Street Bonds' line, equal to the bond question"
    if cid == "abq-major-paving-rehab-2025":
        a = num(re.search(r"\$([\d,]+)", t.line_with(BONDS, "Major Paving Rehabilitation $")).group(1))
        b = num(re.search(r"\$([\d,]+)\.00", t.line_with(CIP, "Major Paving Rehabilitation $")).group(1))
        if a != b:
            return None, f"bond list {a} vs CIP {b}"
        return a, "raw lines in the bond list and the capital request summary agree"
    if cid == "abq-streets-request-2025":
        ln = t.line_with(CIP, "DMD/Streets Total")
        return num(ln.split()[2]), f"raw line '{ln}', first amount"
    if cid == "abq-potholes-repaired-2024":
        ls = t.lines(YIR)
        i = ls.index(next(x for x in ls if x.startswith("11,000 potholes")))
        if "Repaired" not in ls[i - 1]:
            return None, f"line before is '{ls[i - 1]}'"
        return num(ls[i].split()[0]), f"raw lines '{ls[i - 1]} / {ls[i]}'"
    if cid == "abq-311-municipal-development-calls-nov-2026":
        ln = t.line_with(P311, "Municipal Development: ")
        if "Top 10 reasons for Nov. 2026" not in t.joined(P311):
            return None, "month heading not found"
        return num(ln.split(": ")[1]), f"parsed page line '{ln}' under the November 2026 heading"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

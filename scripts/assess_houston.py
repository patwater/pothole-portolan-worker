#!/usr/bin/env python3
"""Assess behavior for Houston: re-derive every claim from its archive by a second path.

Extract read the Public Works pothole summary as flattened layout text with one pattern per row. This script
reads it as `pdftotext -raw` lines, where each table row is its own line, and rebuilds each value from the
tokens of that line: the 311 table rows by position, the proactive rows from the line after each year
heading, and each total by adding the proactive fill and the next-business-day fill read from their own
lines, then comparing with the stated sum. The About 311 page is read through the HTML parser.

Everything from the summary stays provisional: the archived copy is a television station's release of a
department document, not a city publication, and the document leaves a placeholder unfilled. The yearly
service request figure stays provisional as an undated, rounded lower bound.

Usage: python3 -I scripts/assess_houston.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "houston"
KTRK = "hou-ktrk-pothole-data-2019"
ABOUT = "hou-311-about"
YEARS = ("2015", "2016", "2017", "2018")
SECONDHAND = ("a department summary archived from a television station's site, not a city publication, and it "
              "leaves a placeholder unfilled")
JUDGMENT = {f"hou-{p}-{y}": SECONDHAND for y in YEARS for p in (
    "311-pothole-requests", "311-requests-not-pothole", "potholes-filled-311", "potholes-filled-next-day",
    "potholes-filled-proactive", "potholes-filled-total")}
JUDGMENT.update({c: SECONDHAND for c in ("hou-pothole-definition-2016", "hou-lane-miles-2019", "hou-crew-capacity-2019")})
JUDGMENT["hou-311-service-requests-per-year"] = "an undated, rounded lower bound covering every request type"
for _c in ("hou-311-pothole-requests-2018", "hou-311-requests-not-pothole-2018", "hou-potholes-filled-311-2018"):
    JUDGMENT[_c] = SECONDHAND + "; its 2018 row does not add up by three requests"


def n(tok):
    return int(tok.replace(",", ""))


def table(t):
    lines = t.lines(KTRK)
    i311 = lines.index("POTHOLES REPORTED TO 311")
    ipro = lines.index("POTHOLES PROACTIVELY FILLED BY HOUSTON PUBLIC WORKS")
    itot = next(i for i, ln in enumerate(lines) if ln.startswith("TOTAL POTHOLES REPORTED TO 311"))
    r311, pro, tot = {}, {}, {}
    for ln in lines[i311:ipro]:
        tok = ln.split()
        if len(tok) == 5 and tok[0] in YEARS:
            r311[tok[0]] = [n(x) for x in tok[1:]]
    for ln in lines[ipro:itot]:
        tok = ln.split()
        if len(tok) == 2 and tok[0].rstrip("*") in YEARS:
            pro[tok[0].rstrip("*")] = n(tok[1])
    for ln in lines[itot:]:
        m = re.fullmatch(r"(20\d\d) ([\d,]+) ?\+ ?([\d,]+) = ([\d,]+)", ln)
        if m:
            tot[m.group(1)] = [n(x) for x in m.groups()[1:]]
    return r311, pro, tot


def derive(t, cid):
    m = re.fullmatch(r"hou-(.+)-(20\d\d)", cid)
    if m and m.group(2) in YEARS and m.group(1) != "pothole-definition":
        what, y = m.groups()
        r311, pro, tot = table(t)
        rep, notfit, filled, nextday = r311[y]
        if what == "311-pothole-requests":
            if y != "2018" and notfit + filled != rep:
                return None, f"{notfit} + {filled} != {rep}"
            return rep, f"raw line for {y}, column 1" + ("" if y == "2018" else f" (= {notfit:,} + {filled:,})")
        if what == "311-requests-not-pothole":
            return notfit, f"raw line for {y}, column 2"
        if what == "potholes-filled-311":
            return filled, f"raw line for {y}, column 3"
        if what == "potholes-filled-next-day":
            return (nextday, f"raw line for {y}, column 4, not above column 3") if nextday <= filled else (None, "exceeds fills")
        if what == "potholes-filled-proactive":
            return pro[y], f"raw line under the proactive heading for {y}"
        if what == "potholes-filled-total":
            a, b, s = tot[y]
            if a != pro[y] or b != nextday or a + b != s:
                return None, f"total line {tot[y]} does not match proactive {pro[y]} and next-day {nextday}"
            return pro[y] + nextday, f"{pro[y]:,} proactive + {nextday:,} next-day, equal to the stated {s:,}"
    j = t.joined(KTRK)
    if cid == "hou-pothole-definition-2016":
        m = re.search(r"In 2016 a pothole was redefined as .{0,120}? up to (\d+) feet by (\d+) feet", j)
        return (f"{m.group(1)} feet by {m.group(2)} feet", "joined raw text of the 2016 footnote") if m else (None, "no footnote")
    if cid == "hou-lane-miles-2019":
        ln = t.line_with(KTRK, "lane miles of City streets")
        return n(re.search(r"maintains ([\d,]+) lane miles", ln).group(1)), "raw line naming lane miles"
    if cid == "hou-crew-capacity-2019":
        ln = t.line_with(KTRK, "potholes per day")
        return int(re.search(r"up to (\d+) potholes per day", ln).group(1)), "raw line naming potholes per day"
    if cid == "hou-311-launch":
        ln = t.line_with(ABOUT, "launched its 311 Houston Service Helpline")
        return int(re.search(r"In August (\d{4})", ln).group(1)), "parsed page text, launch sentence"
    if cid == "hou-311-service-requests-per-year":
        ln = t.line_with(ABOUT, "service requests a year")
        return int(re.sub(r"[ ,]", "", re.search(r"more than ([\d, ]+) service requests", ln).group(1))), \
            "parsed page text, 'Did You Know?' line"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

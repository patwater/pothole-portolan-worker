#!/usr/bin/env python3
"""Assess behavior for Calgary: re-derive every claim from its archive by a second path.

Extract read the three city pages as flattened text and matched whole sentences. This script reads them through
the HTML parser, line by line: the Mobility status table's rows are the label line followed by alternating year
and value lines; the repair timelines are the line after each priority label; the condition shares and targets
come from the one line holding each sentence, with the three shares re-added here.

The condition shares, request counts, network size and stated timelines are the city's own figures read from its
own pages, and their open points are carried in each claim's caveats, so they are supported. Two groups stay
provisional: the target shares of good roads, which the page says are still being developed, and the potholes
repaired, whose row sits under a header that counts requests.

Usage: python3 -I scripts/assess_calgary.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "calgary"
PQ = "cal-pavement-quality"
PR = "cal-pothole-repair"
MS = "cal-mobility-status"
WORDS = {"one": 1, "two": 2, "five": 5, "ten": 10, "fourteen": 14}
JUDGMENT = {
    **{f"cal-pqi-target-{c}": "the page says the level of service is still being developed and does not say "
                              "whether Council adopted it" for c in ("arterial", "collector", "local")},
    **{f"cal-potholes-repaired-{p}": "the row sits under a header that counts requests, and the page does not say how "
                                     "potholes are counted" for p in ("2022", "2023", "2024", "2025-jan-oct")},
}


def table_row(t, label):
    ls = t.lines(MS)
    i = ls.index(label)
    out = {}
    for j in range(i + 1, i + 9, 2):
        key = ls[j].rstrip(":").strip()
        out[key] = int(ls[j + 1].replace(",", ""))
    return out


def shares(t):
    ln = t.line_with(PQ, "percent of Calgary's roadways are classified as good")
    g = int(re.search(r"(\d+) percent of Calgary's roadways are classified as good", ln).group(1))
    f = int(re.search(r"(\d+) percent of Calgary's roadways are classified as fair", ln).group(1))
    p = int(re.search(r"with (\d+) percent classified as poor", ln).group(1))
    if g + f + p != 100:
        raise ValueError("shares do not add to 100")
    return {"good": g, "fair": f, "poor": p}


def derive(t, cid):
    m = re.fullmatch(r"cal-share-(good|fair|poor)-2025", cid)
    if m:
        s = shares(t)
        return s[m.group(1)], f"parsed line; good {s['good']} + fair {s['fair']} + poor {s['poor']} = 100"
    if cid == "cal-network-lane-km":
        ln = t.line_with(PQ, "lane kilometres of pavement")
        return int(re.search(r"nearly ([\d,]+) lane", ln).group(1).replace(",", "")), "parsed opening line"
    m = re.fullmatch(r"cal-pqi-target-(arterial|collector|local)", cid)
    if m:
        ln = t.line_with(PQ, f"of {m.group(1)} roads in good")
        return int(re.match(r"(\d+)%", ln).group(1)), f"parsed the line for {m.group(1)} roads"
    if cid == "cal-pothole-target-high-priority":
        ln = t.line_after(PR, "High Priority Locations (Priority 1/2):")
        return WORDS[re.search(r"within (\w+) business days", ln).group(1)], "line after the high priority label"
    if cid == "cal-pothole-target-medium-priority":
        ln = t.line_after(PR, "Medium Priority Locations (Priority 3):")
        a, b = re.search(r"within (\w+) - (\w+) months", ln).groups()
        return WORDS[a], f"line after the medium priority label ({a} to {b} months)"
    if cid == "cal-pothole-inspection-time":
        ln = t.line_with(PR, "Inspections are typically completed")
        return WORDS[re.search(r"within (\w+) to", ln).group(1)], "parsed note under the timelines"
    m = re.fullmatch(r"cal-(pothole-requests|potholes-repaired)-(2022|2023|2024|2025-jan-oct)", cid)
    if m:
        row = table_row(t, "Pothole maintenance" if m.group(1) == "pothole-requests" else "Potholes repaired")
        key = "2025 (Jan - Oct)" if m.group(2).startswith("2025") else m.group(2)
        return row[key], f"table row parsed as year and value line pairs: {row}"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

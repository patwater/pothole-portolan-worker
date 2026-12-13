#!/usr/bin/env python3
"""Assess behavior for Paris: re-derive every claim from its archive by a second path.

Extract read the trend text of each annual report page as flattened text. This script reads the pages as
`pdftotext -raw` lines and takes each year's total for the road services from the chart's series line,
the row of bar labels that runs from 2014, so the totals come from the chart rather than the text. The
2023 page's series also repeats the 2021 total, which checks the oddly titled 2021 file against the newer
page. The caveats say what the counts do not measure; the numbers themselves re-derive, so no claim is held
back.

Usage: python3 -I scripts/assess_paris.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "paris"
P21, P23 = "paris-cdn-2022-11", "paris-ra2023-dansmarue"
JUDGMENT = {}


def series(t, sid):
    """The road services series: bar labels from 2014 on, the line starting with the 2014 value."""
    ln = next((x for x in t.lines(sid) if x.startswith("8 109 ")), "")
    return [int(v.replace(" ", "")) for v in re.findall(r"\d{1,2} \d{3}", ln)]


def derive(t, cid):
    s21, s23 = series(t, P21), series(t, P23)
    if len(s21) != 8 or len(s23) != 10 or s23[7] != s21[-1]:
        return None, f"series lines not as expected: {s21}, {s23}"
    if cid == "paris-road-services-requests-2023":
        return s23[-1], f"chart series line, tenth bar (2023); the same line's 2021 bar, {s23[7]:,}, matches the 2021 page"
    if cid == "paris-roadway-requests-2021":
        m = next((re.fullmatch(r"Chaussée - (\d \d{3}) \((\d+) %\)", x) for x in t.lines(P21) if x.startswith("Chaussée")), None)
        if not m:
            return None, "roadway row not found"
        v = int(m.group(1).replace(" ", ""))
        if round(100 * v / s21[-1]) != int(m.group(2)):
            return None, f"{v} / {s21[-1]} does not round to {m.group(2)} per cent"
        return v, f"raw line '{m.group(0)}'; {v:,} / {s21[-1]:,} (chart's 2021 bar) rounds to {m.group(2)} per cent as shown"
    if cid == "paris-roadway-share-2023":
        m = next((re.fullmatch(r"Chaussée \((\d+,\d) %\)", x) for x in t.lines(P23) if x.startswith("Chaussée")), None)
        return (float(m.group(1).replace(",", ".")), f"raw line '{m.group(0)}'") if m else (None, "roadway row not found")
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

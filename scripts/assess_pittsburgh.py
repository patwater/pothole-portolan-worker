#!/usr/bin/env python3
"""Assess behavior for Pittsburgh: re-derive every claim from its archive by a second path.

Extract read the Paving Program page through regular expressions over tag-stripped text. This
script reads it through html.parser text nodes: the street use sentence, and the rotation schedule
as one line per Council District, whose district numbers are counted and whose dates are ordered.

Usage: python3 -I scripts/assess_pittsburgh.py [--root DIR] [--dry-run]
"""
import datetime
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "pittsburgh"
P = "pgh-paving-program"
JUDGMENT = {
    "pgh-paving-rotation-window-2026": "planned dates that the page does not say are final",
}


def rotation(t):
    rows = []
    for ln in t.lines(P):
        m = re.fullmatch(r"Council District (\d): (\w+) (\d+) - (\w+) (\d+)", ln)
        if m:
            d, m1, d1, m2, d2 = m.groups()
            start = datetime.datetime.strptime(f"{m1} {d1} 2026", "%B %d %Y").date()
            end = datetime.datetime.strptime(f"{m2} {d2} 2026", "%B %d %Y").date()
            rows.append((int(d), start, end))
    return rows


def derive(t, cid):
    if not any("Pittsburgh" in ln for ln in t.lines(P)):
        return None, "page does not name Pittsburgh"
    if cid == "pgh-paving-street-use-categories":
        ln = t.line_with(P, "Streets are broken into")
        w = re.search(r"broken into (\w+) categories: Primary, Secondary, and Tertiary", ln).group(1)
        return {"three": 3}.get(w), f"html.parser text: broken into {w} categories, three names listed"
    rows = rotation(t)
    if cid == "pgh-paving-rotation-districts-2026":
        ds = {d for d, _, _ in rows}
        return (len(ds) if ds == set(range(1, 10)) and len(rows) == 9 else None), "html.parser lines: nine rows, districts 1 to 9"
    if cid == "pgh-paving-rotation-window-2026":
        start, end = min(r[1] for r in rows), max(r[2] for r in rows)
        return f"{start:%B} {start.day} to {end:%B} {end.day}", "html.parser lines: earliest start and latest end, parsed as dates"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

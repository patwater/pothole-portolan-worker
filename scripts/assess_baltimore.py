#!/usr/bin/env python3
"""Assess behavior for Baltimore: re-derive every claim from its archive by a second path.

Extract pulled the story map's text out of the raw page with a regular expression over every
`"text":"..."` string. This script parses the page's `__NEXT_DATA__` script as JSON, walks the whole
tree for `text` members, and reads each target from the one text node that holds it, stripped of
markup with html.parser.

Usage: python3 -I scripts/assess_baltimore.py [--root DIR] [--dry-run]
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "baltimore"
S = "bal-sprint-storymap"
JUDGMENT = {
    "bal-sprint-pothole-target-2023": "a target, with no archived count of what the sprint achieved",
    "bal-sprint-resurfacing-target-2023": "a target, and the overview and the resurfacing section word the unit "
                                          "differently (miles of road, lane miles)",
}


class _Strip(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []

    def handle_data(self, data):
        self.out.append(data)


def strip(fragment):
    p = _Strip()
    p.feed(fragment)
    return " ".join(" ".join(p.out).split())


def texts(t):
    raw = (t.root / t.sources[S]["archive"]).read_text(encoding="utf-8", errors="replace")
    data = json.loads(re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', raw, re.S).group(1))
    found = []

    def walk(node):
        if isinstance(node, dict):
            for k, v in node.items():
                if k == "text" and isinstance(v, str):
                    found.append(strip(v))
                else:
                    walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
    walk(data)
    return found


def derive(t, cid):
    nodes = texts(t)
    if not any("Mayor Scott" in n for n in nodes) or not any("Baltimore" in n for n in nodes):
        return None, "story map text does not name Baltimore and its mayor"
    if cid == "bal-sprint-pothole-target-2023":
        node = next(n for n in nodes if n.startswith("Repair ") and "potholes" in n)
        return int(re.match(r"Repair ([\d,]+) potholes", node).group(1).replace(",", "")), \
            "__NEXT_DATA__ JSON: the overview's list node"
    if cid == "bal-sprint-resurfacing-target-2023":
        node = next(n for n in nodes if "lane-miles of road resurfacing" in n)
        return int(re.search(r"committed to (\d+) lane-miles", node).group(1)), \
            "__NEXT_DATA__ JSON: the road resurfacing section's node"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

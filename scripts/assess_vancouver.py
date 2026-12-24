#!/usr/bin/env python3
"""Assess behavior for Vancouver: re-derive every claim from its archive by a second path.

Extract read the schema.org Dataset record (JSON-LD) in the page head. This script reads the page's
og:description meta tag instead, through html.parser's attribute handling, a separate copy of the
same description that the portal renders independently.

Usage: python3 -I scripts/assess_vancouver.py [--root DIR] [--dry-run]
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "vancouver"
JUDGMENT = {
    "van-pavement-survey-cycle-years": "a stated range with no record of past survey dates beyond 2020; the value is "
                                       "its low end",
}


class _Meta(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta" and a.get("property"):
            self.meta[a["property"]] = a.get("content", "")


def meta(t, source_id):
    p = _Meta()
    p.feed((t.root / t.sources[source_id]["archive"]).read_text(encoding="utf-8"))
    return p.meta


def derive(t, cid):
    if cid == "van-pavement-survey-cycle-years":
        m = meta(t, "van-pavement-condition-rating")
        if m.get("og:title") != "Pavement condition rating 2020" or "opendata.vancouver.ca" not in m.get("og:url", ""):
            return None, "og tags no longer name the 2020 pavement condition rating"
        g = re.search(r"collected every (\d+)-(\d+) years", m["og:description"])
        return int(g.group(1)), f"og:description meta tag: every {g.group(1)}-{g.group(2)} years, low end"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

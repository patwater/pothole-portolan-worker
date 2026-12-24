#!/usr/bin/env python3
"""Assess behavior for Detroit: re-derive every claim from its archive by a second path.

Extract counted the departments in the tag-stripped dataset page. This script reads the dataset
description from the page's JSON-LD block (schema:description), a separate copy of the same text,
and counts the department abbreviations there.

Usage: python3 -I scripts/assess_detroit.py [--root DIR] [--dry-run]
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "detroit"
D = "det-improve-detroit-issues"
JUDGMENT = {}


def description(t):
    raw = (t.root / t.sources[D]["archive"]).read_text(encoding="utf-8", errors="replace")
    block = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S).group(1)
    for node in json.loads(block)["@graph"]:
        if node.get("@type") == "schema:Dataset":
            return re.sub(r"<[^>]+>", " ", node["schema:description"])
    raise KeyError("no dataset node")


def derive(t, cid):
    if cid == "det-improve-detroit-departments":
        desc = description(t)
        if "Improve Detroit" not in desc:
            return None, "JSON-LD description does not name Improve Detroit"
        listed = re.search(r"departments that use Improve Detroit are: (.+?)\. DoIT", desc).group(1)
        names = [x.strip() for x in re.split(r",|\band\b", listed) if x.strip()]
        return len(set(names)), f"JSON-LD schema:description, {len(names)} names listed"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

#!/usr/bin/env python3
"""Assess behavior for Washington, DC: re-derive every claim from its archive by a second path.

Extract read the request repairs page through a regex HTML stripper. This script reads it through
html.parser and takes the number of years from the moratorium heading and its description
separately, which must agree.

Usage: python3 -I scripts/assess_washington_dc.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "washington-dc"
WORDS = {"five": 5}
JUDGMENT = {}


def derive(t, cid):
    if cid == "dc-excavation-moratorium-years":
        head = t.line_with("dc-request-repairs", "Streets Suspended from Excavation for")
        desc = t.line_with("dc-request-repairs", "excavation suspension/moratorium for")
        a = re.search(r"for (\w+) Years", head).group(1).lower()
        b = re.search(r"moratorium for (\w+) subsequent years", desc).group(1).lower()
        if a != b:
            return None, f"heading says {a}, description says {b}"
        return WORDS.get(a), f"html.parser text: heading and description both say {a}"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

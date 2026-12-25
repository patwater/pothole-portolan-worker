#!/usr/bin/env python3
"""Assess behavior for Copenhagen: re-derive every claim from its archive by a second path.

Extract read the two Danish council documents as layout and reading-order text. This script reads them
as `pdftotext -raw` lines joined into one string. The app's map window is taken from the council
member's question as well as the answer and must agree; the permit figures are read from the raw line
text and parsed as Danish numbers ('.' groups thousands).

Kept provisional: the permit count, because the paper gives no period for it and counts several kinds
of permit together.

Usage: python3 -I scripts/assess_copenhagen.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "copenhagen"
SVAR = "cph-svar-huller-givetpraj-2024"
PAPER = "cph-genopretning-2025"
JUDGMENT = {
    "cph-road-permits-count": "the paper gives no period for the count and groups digging, container, scaffolding "
                              "and advertising permits together",
}


def derive(t, cid):
    if cid == "cph-givetpraj-map-window":
        s = t.joined(SVAR)
        answer = re.search(r"inden for de seneste (\d+) dage", s)
        asked = re.findall(r"ligger indberetningen der i (\d+) dage", s)
        if not answer or not asked or any(x != answer.group(1) for x in asked):
            return None, f"answer {answer and answer.group(1)} and question {asked} disagree"
        return int(answer.group(1)), "raw answer to question 1b, matching both copies of the question"
    p = t.joined(PAPER)
    if cid == "cph-road-permits-count":
        m = re.search(r"Antallet af tilladelser er godt og vel (\d{1,3}(?:\.\d{3})+)", p)
        return (int(m.group(1).replace(".", "")), "raw line, Danish thousands separator removed") if m else (None, "no match")
    if cid == "cph-city-share-dig-permits":
        m = re.search(r"knapt (\d+) % af de udstedte gravetilladelser", p)
        return (int(m.group(1)), "raw line on dig permits issued in the last 12 months") if m else (None, "no match")
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

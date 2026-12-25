#!/usr/bin/env python3
"""Assess behavior for Minneapolis: re-derive every claim from its archive by a second path.

Extract read the project page as flattened text with one regular expression over the survey sentences. This
script reads the page through the HTML parser, takes the one line that begins "This project is broken into",
and reads the word after "take" and the word before "phases" by splitting that line into words. The resources
page is checked, line by line, for the quadrant sentence.

Usage: python3 -I scripts/assess_minneapolis.py [--root DIR] [--dry-run]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "minneapolis"
PCI = "mpls-pci-collection"
RES = "mpls-pci-resources"
WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6}
JUDGMENT = {}


def derive(t, cid):
    if cid == "mpls-pavement-survey-cycle":
        line = t.line_with(PCI, "This project is broken into")
        w = line.replace(".", " ").split()
        years = WORDS.get(w[w.index("take") + 1])
        phases = WORDS.get(w[w.index("phases") - 1])
        if years is None or years != phases:
            return None, f"years {years!r} and phases {phases!r} do not agree in {line!r}"
        if "different section of Minneapolis" not in line:
            return None, "one-section-a-year sentence missing"
        if not any("quadrants for pavement condition data collection" in ln for ln in t.lines(RES)):
            return None, "quadrant sentence missing from the resources page"
        return years, f"parsed line '{line[:80]}...': word after 'take' and word before 'phases' agree"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

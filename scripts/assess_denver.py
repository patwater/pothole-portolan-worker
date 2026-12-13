#!/usr/bin/env python3
"""Assess behavior for Denver: re-derive every claim from its archive by a second path.

Extract read the level of service page and the paving summary as flattened text. This script reads the page
through the HTML parser, where the pothole row's goal is the line after "Pothole", and the summary as
`pdftotext -raw` lines, where Denver's row is one line. The two figures from the trade association's
summary stay provisional: they are agency answers to a survey, not a city publication.

Usage: python3 -I scripts/assess_denver.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "denver"
LOS = "denver-doti-level-of-service"
CAPA = "capa-infrastructure-2025"
SECONDHAND = "a trade association's compilation of the city's survey answers, not a city publication"
JUDGMENT = {"denver-pci-capa-2025": SECONDHAND, "denver-annual-asphalt-program-capa-2025": SECONDHAND}


def row(t):
    ln = next((x for x in t.lines(CAPA) if x.startswith("Denver ")), "")
    m = re.fullmatch(r"Denver (\d+) (20\d\d) \$([\d,]+) \$([\d,]+) (\d+)", ln)
    return m.groups() if m else None


def derive(t, cid):
    if cid == "denver-pothole-los-goal":
        ls = t.lines(LOS)
        i = ls.index("Pothole")
        if ls[i - 1] != "Street Maintenance" or not ls[i + 1].isdigit():
            return None, f"row around 'Pothole' not as expected: {ls[i - 1:i + 2]}"
        return int(ls[i + 1]), "parsed table: line after 'Pothole' under Street Maintenance"
    g = row(t)
    if not g:
        return None, "Denver row not found in raw lines"
    miles, budget, per = int(g[0]), int(g[2].replace(",", "")), int(g[3].replace(",", ""))
    if cid == "denver-pci-capa-2025":
        return int(g[4]), f"raw line '{' '.join(g)}', last column"
    if cid == "denver-annual-asphalt-program-capa-2025":
        if round(budget / miles) != per:
            return None, f"{budget} / {miles} does not give {per}"
        return budget, f"raw line; {budget:,} / {miles:,} lane miles = {per:,} per lane mile as listed"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

#!/usr/bin/env python3
"""Assess behavior for Buenos Aires: re-derive every claim from its archive by a second path.

Extract read the 2016 street complaints report as flattened text. This script reads it as `pdftotext -raw`
lines, where the pavement row of Cuadro 1 is one line, and checks it against the first column of the
by-comuna tables, which repeat the same count. The claim stays provisional because the report marks its
data provisional.

Usage: python3 -I scripts/assess_buenos_aires.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "buenos-aires"
REP = "ba-estadistica-2017-1178"
JUDGMENT = {"ba-pavement-street-requests-2016": "the statistics office marks the report's data provisional"}


def derive(t, cid):
    if cid != "ba-pavement-street-requests-2016":
        return "PENDING", "no derivation written"
    rows = [re.fullmatch(r"Pavimento/calle ([\d.]+) (\d+,\d)(?: [\d, ]+)?", ln) for ln in t.lines(REP)]
    counts = {int(m.group(1).replace(".", "")) for m in rows if m}
    total = next((int(m.group(1).replace(".", "")) for m in
                  (re.fullmatch(r"Total ([\d.]+) 100,0", ln) for ln in t.lines(REP)) if m), None)
    if len(counts) != 1 or total is None:
        return None, f"pavement rows disagree or total missing: {counts}, {total}"
    n = counts.pop()
    share = next(m.group(2) for m in rows if m and m.group(0).count(" ") == 2)
    if f"{100 * n / total:.1f}".replace(".", ",") != share:
        return None, f"{n} / {total} does not give {share}"
    found = sum(1 for m in rows if m)
    return n, f"raw lines: Cuadro 1 and {found - 1} by-comuna table rows agree; {n:,} / {total:,} = {share} per cent as listed"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

#!/usr/bin/env python3
"""Assess behavior for Nairobi: re-derive every claim from its archive by a second path.

Extract read the budget PDF in layout mode with regular expressions over collapsed text. This
script reads the `pdftotext -raw` lines, where the Mobility and Works row of the summary by votes
prints as one line (code, name, three shilling figures, three shares), and recomputes each share
from the shilling figures against the county total row that follows the vote rows.

Usage: python3 -I scripts/assess_nairobi.py [--root DIR] [--dry-run]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "nairobi"
B = "nairobi-budget-2024-25"
JUDGMENT = {
    "nbo-mobility-works-share-total-2024-25": "a share of a submitted budget for a vote that covers more than roads",
    "nbo-mobility-works-share-development-2024-25": "a share of a submitted budget for a vote that covers more than roads",
}


def figures(line):
    return [x for x in line.split() if any(ch.isdigit() for ch in x)]


def derive(t, cid):
    if cid.startswith("nbo-mobility-works-share-"):
        ls = t.lines(B)
        row = next(ln for ln in ls if ln.startswith("5334000000 MOBILITY AND WORKS "))
        nums = figures(row)[1:]
        if len(nums) != 6:
            return None, f"Mobility and Works row does not have six figures: {row!r}"
        rec, dev, tot = (int(x.replace(",", "")) for x in nums[:3])
        i = ls.index("5310000000 NAIROBI COUNTY")
        total = figures(ls[i + 1])
        if ls[i + 1].split()[0] != "GOVERNMENT" or total[-3:] != ["100", "100", "100"]:
            return None, "county total row not found after the vote rows"
        c_rec, c_dev, c_tot = (int(x.replace(",", "")) for x in total[:3])
        printed = float(nums[5] if cid.endswith("total-2024-25") else nums[4])
        part, whole = (tot, c_tot) if cid.endswith("total-2024-25") else (dev, c_dev)
        if abs(100 * part / whole - printed) > 0.01:
            return None, f"printed share {printed} does not match {part} / {whole}"
        return printed, "raw line of the vote row; the share recomputed from its shilling figures and the county total agrees"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

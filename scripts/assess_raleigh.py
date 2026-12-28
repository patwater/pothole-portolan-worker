#!/usr/bin/env python3
"""Assess behavior for Raleigh: re-derive every claim from its archive by a second path.

Extract read the allocation report with `pdftotext -layout`, where Raleigh's row is one line. This script reads it
as `pdftotext -raw` lines, where the row is split over five lines with the dollar signs displaced: the population
award ends the first line, the mileage and mileage award are the second, and the total and its two halves follow.
The awards are re-added and the halves re-summed here.

Both claims are the state's figures read from its own table. The allocation stays provisional because it is state
aid allocated to the city, not the city's spending, and the report lets it be spent on more than streets. The
mileage is supported.

Usage: python3 -I scripts/assess_raleigh.py [--root DIR] [--dry-run]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "raleigh"
PB = "raleigh-ncdot-street-aid-2025"
JUDGMENT = {"raleigh-powell-bill-allocation-fy2026": "an allocation of state aid to the city, not the city's own "
                                                     "spending, and usable for more than resurfacing"}


def money(s):
    return round(float(s.replace("$", "").replace(",", "").strip()), 2)


def row(t):
    ls = t.lines(PB)
    i = next(j for j, ln in enumerate(ls) if ln.startswith("Raleigh Durham/Wake "))
    pop_award = money(ls[i].split()[-1])
    _, miles, mile_award = ls[i + 1].split()
    total, octo, jan = (money(x) for x in ls[i + 2:i + 5])
    miles, mile_award = float(miles.replace(",", "")), money(mile_award)
    if round(pop_award + mile_award, 2) != total or round(octo + jan, 2) != total:
        raise ValueError("row does not add up")
    return miles, total, f"raw lines; {pop_award:,.2f} + {mile_award:,.2f} = {total:,.2f} = {octo:,.2f} + {jan:,.2f}"


def derive(t, cid):
    miles, total, detail = row(t)
    if cid == "raleigh-powell-bill-allocation-fy2026":
        return total, detail
    if cid == "raleigh-certified-street-miles-2025":
        return miles, "raw line after Raleigh's first line: '$ <miles> <mileage award>'"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

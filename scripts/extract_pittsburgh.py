#!/usr/bin/env python3
"""Extract behavior for Pittsburgh: derive claims from archived copies in sources/.

Three of Pittsburgh's four listed sources were archived, and none holds a measured figure. The
federal catalog record for the 311 data answered HTTP 404, so no request count exists here.

What is used:
- The Pittsburgh Paving Program page (Department of Mobility and Infrastructure, updated 13 April
  2026): how the yearly paving list is built (an Overall Condition Index for every street, three
  street use categories and an equity adjustment) and the 2026 paving rotation by Council District.
  The OCI is named but no score, scale or survey year is given, so no condition claim is written.
- The Street Maintenance page names the bureau's duties and its five DPW divisions' maps; it holds
  no figure about pavement or potholes and is used in prose only.
- The City Controller's performance audit list names a 2020 audit of the Department of Public
  Works snow and ice removal and street pothole maintenance programme and a 2022 audit of the
  Department of Mobility and Infrastructure. Neither PDF was archived; the list is used in prose and
  in the dossier's list of what could not be found.

Run with: python3 -I scripts/extract_pittsburgh.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "pittsburgh"
PAVING = "pgh-paving-program"
PAVING_DOC = ("the City of Pittsburgh Department of Mobility and Infrastructure page Pittsburgh Paving Program "
              "(last updated 13 April 2026)")
WORDS = {"three": 3}


def names_pittsburgh(arc, what):
    if "Pittsburgh" not in arc.flat:
        raise ExtractError(f"{what} does not name Pittsburgh")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    p = led.arc(PAVING)
    names_pittsburgh(p, "paving program page")
    p.require(r"Pittsburgh Paving Program - Pittsburgh, PA", "page title")
    p.require(r"last updated: 04/13/2026", "page date")
    p.require(r"excited to announce the 2026 Paving Season", "season year")
    p.require(r"Every street in Pittsburgh has an OCI score based upon the physical condition", "OCI sentence")
    cats = p.get(r"Streets are broken into (three|\d+) categories: Primary, Secondary, and Tertiary", "street use categories")
    cats_n = WORDS.get(cats) or num(cats)
    claims.append(led.base(
        PAVING, id="pgh-paving-street-use-categories",
        statement=f"Pittsburgh's paving list, as described for the 2026 season, sorts streets into {cats_n} use categories: "
                  "Primary, Secondary and Tertiary.",
        value=cats_n, unit="street use categories", period="2026", kind="policy",
        method=f"Read from {PAVING_DOC} (the text says three).", confidence="provisional",
        caveats="One of three selection criteria, beside each street's Overall Condition Index and an equity adjustment that "
                "raises the OCI score used for streets in neighborhoods of higher need. The page gives no OCI values, scale "
                "or threshold."))

    rows = re.findall(r"Council District (\d): (\w+ \d+) - (\w+ \d+)", p.flat)
    if not rows:
        raise ExtractError("no paving rotation rows found")
    p.require(r"2026 Paving Rotation Schedule per Council Districts:", "rotation heading")
    districts = sorted({int(d) for d, _, _ in rows})
    if districts != list(range(1, 10)):
        raise ExtractError(f"rotation covers districts {districts}, not 1 to 9")
    first, last = rows[0][1], rows[-1][2]
    claims.append(led.base(
        PAVING, id="pgh-paving-rotation-districts-2026",
        statement=f"Pittsburgh's 2026 paving rotation schedules resurfacing in each of its {len(districts)} Council Districts in turn.",
        value=len(districts), unit="Council Districts", period="2026", kind="policy",
        method=f"Count of distinct Council Districts in the 2026 paving rotation schedule on {PAVING_DOC}.",
        confidence="provisional",
        caveats="A schedule of when crews work in each district, not a count of streets or miles to be paved."))
    window = f"{first} to {last}"
    claims.append(led.base(
        PAVING, id="pgh-paving-rotation-window-2026",
        statement=f"Pittsburgh's 2026 paving rotation runs from {window}, district by district.",
        value=window, unit="dates (2026)", period="2026", kind="policy",
        method=f"First start date and last end date in the 2026 paving rotation schedule on {PAVING_DOC}, in the page's order.",
        confidence="provisional",
        caveats="Planned dates, which the page does not say are final; each district's slot lasts about two weeks."))

    s = led.arc("pgh-street-maintenance")
    names_pittsburgh(s, "street maintenance page")
    s.require(r"The City of Pittsburgh Street Maintenance Bureau takes care of the City's needs in street resurfacing", "mission")
    c = led.arc("pgh-controller-performance-audits")
    names_pittsburgh(c, "controller audit list")
    c.require(r"Department of Public Works Snow and Ice Removal and Street Pothole Maintenance Program", "2020 pothole audit")
    c.require(r"Department of Mobility & Infrastructure \(PDF", "2022 DOMI audit")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

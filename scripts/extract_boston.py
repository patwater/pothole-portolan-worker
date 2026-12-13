#!/usr/bin/env python3
"""Extract behavior for Boston: derive claims from archived copies in sources/.

What is archived on 2026-12-13 gives one figure the city states itself: the CityScore target for pothole
repair (boston.gov/cityscore, which redirects to the Analytics Team's page; Boston About Results carries the
same wording). The numbers behind it are not on the page.

Not written:
- The Public Works pavement condition layer was archived as its ArcGIS REST service page, which lists the
  fields (PCI, TodaysPCI, InspYear, Length, PavementAr, Functional) and supports statistics queries, but
  holds no values. Aggregate queries on it are listed as new sources.
- The 311 dataset (data.boston.gov) answered 403, so no request counts or close times exist yet.
- The Analytics Team's 2023 automated pothole detection pilot with Mercedes-Benz gives findings in words only.
- The streets projects page gives the Sidewalk Condition Index (sidewalks, not road pavement) and sidewalk
  mileage; this dossier is about road pavement, so they stay in the notes.
- The boston.com story of 2 December 2026 is journalism on the 311 data and quotes officials; it is a lead.

Run with: python3 -I scripts/extract_boston.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import Ledger, run  # noqa: E402

SLUG = "boston"


def build(root):
    led = Ledger(root, SLUG)
    cs = led.arc("boston-cityscore")
    cs.require(r"Pothole Repair On-Time % The Public Works Department repairs potholes to increase safety and "
               r"reduce vehicular damage\.", "CityScore pothole metric")
    target = int(cs.get(r"We aim to repair at least (\d+)% of potholes reported through 311 within one business "
                        r"day\.", "pothole target"))
    led.arc("boston-about-results").require(
        rf"We aim to repair at least {target}% of potholes reported through 311 within one business day\.",
        "same target on Boston About Results")
    return [led.base(
        "boston-cityscore", id="boston-pothole-repair-target",
        statement=f"Boston's Public Works Department aims to repair at least {target} per cent of potholes "
                  "reported through 311 within one business day, the target behind the city's CityScore "
                  "measure of on-time pothole repair.",
        value=target, unit="per cent of 311 pothole reports, repaired within one business day (target)",
        period="stated December 2026", kind="policy",
        method="Read from the Pothole Repair On-Time % entry on the CityScore page; Boston About Results "
               "carries the same sentence.",
        confidence="provisional",
        caveats="A target, not a result. The page does not show the share actually achieved, and the 311 data "
                "that would show it could not be fetched. A closed 311 case is not always a repaired pothole.")]


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

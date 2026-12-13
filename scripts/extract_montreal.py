#!/usr/bin/env python3
"""Extract behavior for Montreal: derive claims from archived copies in sources/.

The city's page on year-round road maintenance (updated 21 February 2023) states how many potholes the city
repairs each year on the arterial network, as a range. That is the one figure in the fetched sources.

Not written: the Données Québec catalog pages for the 311 requests, the mechanised pothole filling works and
the pavement condition surveys describe the datasets (survey campaigns, method in outline, what the filling
records include) but hold no values; the files themselves are served from donnees.montreal.ca, which refused
by robots.txt. Aggregate reads of the same resources through the Données Québec datastore are listed for the
next fetch.

Run with: python3 -I scripts/extract_montreal.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import Ledger, run  # noqa: E402

SLUG = "montreal"
PAGE = "mtl-road-maintenance"


def fr(s):
    return int(s.replace(" ", "").replace("\xa0", "").replace(" ", ""))


def build(root):
    led = Ledger(root, SLUG)
    p = led.arc(PAGE)
    p.require(r"Mis à jour le 21 février 2023", "page date")
    g = p.groups(r"Chaque année, la Ville répare entre ([\d\s \xa0]+?) et ([\d\s \xa0]+?) nids-de-poule "
                 r"uniquement sur le réseau artériel", "pothole range")
    lo, hi = fr(g[0]), fr(g[1])
    return [led.base(
        PAGE, id="mtl-potholes-repaired-arterial-yearly",
        statement=f"Montreal says it repairs between {lo:,} and {hi:,} potholes a year on its arterial network "
                  "alone, according to the city's road maintenance page (updated February 2023).",
        value=lo, unit=f"to {hi:,} potholes repaired a year on the arterial network (city's stated range)",
        period="stated February 2023", kind="program_output",
        method="Read from the road maintenance page: 'Chaque année, la Ville répare entre ... et ... nids-de-poule "
               "uniquement sur le réseau artériel.' The value is the low end of the stated range.",
        confidence="provisional",
        caveats="A range stated by the city, not a count for any one year, and limited to the arterial network; "
                "the boroughs' own repairs on local streets are not included.")]


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

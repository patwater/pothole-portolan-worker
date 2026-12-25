#!/usr/bin/env python3
"""Extract behavior for Minneapolis: derive claims from archived copies in sources/.

Three city pages were archived, and only one carries a number. Public Works' project page for pavement
condition data collection says the survey is done with an automated data collection van, in four phases
over four years, one section of the city each year. The resources page names those sections quadrants
and links a map, which was not archived. The potholes page describes reporting and repair practice in
words (cold mix in winter, hot mix from spring) and gives no figures.

Not written: the open data page was not retrieved (its robots.txt redirected), the Big Ten Academic
Alliance geoportal record of the 2019 311 dataset archived only a browser verification page, and the two
Star Tribune articles were not retrieved. No count of pothole requests, no condition score, no repair
time and no spending figure was archived.

Run with: python3 -I scripts/extract_minneapolis.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, run  # noqa: E402

SLUG = "minneapolis"
PCI = "mpls-pci-collection"
RES = "mpls-pci-resources"
WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6}


def build(root):
    led = Ledger(root, SLUG)
    pci = led.arc(PCI)
    pci.require(r"We collect pavement condition data by driving an automated data collection van along the street",
                "survey method")
    phases, years = pci.groups(r"This project is broken into (\w+) phases\. It will take (\w+) years to complete\. "
                               r"Each year we will collect data in a different section of Minneapolis", "survey cycle")
    if phases not in WORDS or years not in WORDS:
        raise ExtractError(f"survey cycle words not understood: {phases!r}, {years!r}")
    n_phases, n_years = WORDS[phases], WORDS[years]
    if n_phases != n_years:
        raise ExtractError(f"phases ({n_phases}) and years ({n_years}) differ; one section a year no longer holds")
    pci.require(r"Last updated on June 26, 2026", "page date")
    res = led.arc(RES)
    res.require(r"how we divide the city into quadrants for pavement condition data collection", "quadrants")
    return [led.base(
        PCI, id="mpls-pavement-survey-cycle",
        statement=f"Minneapolis Public Works says its pavement condition data collection, done by driving an automated "
                  f"data collection van along the streets, takes {n_years} years to complete, with data collected in a "
                  "different section of the city each year.",
        value=n_years, unit="years (survey cycle, one section of the city a year)",
        period="stated on a page last updated June 26, 2026", kind="policy",
        method=f"Read from the project page: 'This project is broken into {phases} phases. It will take {years} years to "
               "complete. Each year we will collect data in a different section of Minneapolis.' The number of phases "
               "equals the number of years, and the resources page calls the sections quadrants.",
        confidence="provisional",
        caveats="Describes how the survey is organized, not what it found: the page gives no condition score, no index "
                "name or scale and no start year for the cycle. The quadrant map it links was not archived.")]


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

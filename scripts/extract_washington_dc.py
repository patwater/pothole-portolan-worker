#!/usr/bin/env python3
"""Extract behavior for Washington, DC: derive claims from archived copies in sources/.

What is archived holds one figure about DC's own roads: DDOT's request repairs page says that streets
recently restored or repaved are closed to excavation for five years, except in emergencies.

Not written, and why:
- dc-pci and dc-pci-2022 are data.gov catalog pages for Montgomery County, Maryland's Pavement Condition
  Index datasets, not DDOT's. They describe the county's 5,200 lane miles and its PCI method. Nothing is
  taken from them for DC; the script checks the publisher so that a later edit cannot quietly use them.
- dc-pavement-map-layers is the layer list of DDOT's Pavement map service: PCI layers for fiscal years
  2012, 2013 and 2014 and an IRI layer for fiscal year 2014. It names fields but holds no values.
- dc-311-2026 is the data.gov catalog page for the District's 2026 311 service requests dataset. It
  describes the dataset and its download links but gives no counts.

Run with: python3 -I scripts/extract_washington_dc.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, run  # noqa: E402

SLUG = "washington-dc"


def build(root):
    led = Ledger(root, SLUG)
    for sid in ("dc-pci", "dc-pci-2022"):
        a = led.arc(sid)
        a.require(r"Montgomery County of Maryland - Pavement Condition Index", f"{sid} publisher")
        if "District Department of Transportation" in a.flat:
            raise ExtractError(f"{sid} now names DDOT; re-check whether it is DC's data before using it")
    led.arc("dc-pavement-map-layers").require(
        r"Description: Pavement Condition Index \(PCI\) of DC Streets in FY-2014", "latest PCI layer named in the service")
    led.arc("dc-311-2026").require(r"District of Columbia - 311 City Service Requests in 2026", "311 dataset title")

    rr = led.arc("dc-request-repairs")
    rr.require(r"Request Repairs \| ddot", "DDOT page title")
    years = rr.get(r"Streets Suspended from Excavation for (Five|\d+) Years Provides a listing of those streets that have "
                   r"recently been restored or repaved and are under an excavation suspension/moratorium for (?:five|\d+) "
                   r"subsequent years, except in cases of emergency", "excavation moratorium")
    years = {"Five": 5}.get(years) or int(years)
    rr.require(r"Pothole Repair Request this quick effective temporary repair to extend the life of the driving surface "
               r"before milling and paving takes place", "pothole repair described as temporary")
    return [led.base(
        "dc-request-repairs", id="dc-excavation-moratorium-years",
        statement=f"DDOT closes streets that have recently been restored or repaved to excavation for {years} years, "
                  "except in emergencies.",
        value=years, unit="years", period="as stated on the page, retrieved 2026-12-13", kind="policy",
        method="Read from DDOT's request repairs page, which links a list of streets under the moratorium (the text says "
               "five).",
        confidence="provisional",
        caveats="A rule protecting new pavement from utility cuts, not a measure of condition or repair. The page gives no "
                "count of streets under the moratorium.")]


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

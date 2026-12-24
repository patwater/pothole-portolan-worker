#!/usr/bin/env python3
"""Extract behavior for Boston: derive claims from archived copies in sources/.

Two kinds of figure are archived:

- The CityScore target for pothole repair (boston.gov/cityscore, which redirects to the Analytics Team's
  page; Boston About Results carries the same wording). The share achieved is not on the page.
- Three aggregate statistics queries on the Public Works pavement condition layer (ArcGIS), fetched
  2026-12-17: segments and mean PCI by inspection year, segments by PCI value, and segments and mean
  TodaysPCI by functional class. They hold grouped counts, sums and means only, no records. From them
  this script takes the number of segments in the layer, the mean PCI of the segments inspected in each
  year from 2019 to 2024, the mean TodaysPCI by functional class, and the number of segments in three
  PCI bands. Lengths and areas are not used, because the layer does not state their unit; each claim
  rests on one query.

The PCI-by-value query hit the layer's 2,000-row limit (exceededTransferLimit). It is ordered by PCI, so
every value up to its last row (97.87) is present and the bands at or below 75 are complete; the band
above 75 is not, and is not written. The three queries agree on the total of 5,223 segments where they
overlap (inspection year and functional class), which the script checks.

Not written:
- The layer's service page lists the fields (PCI, TodaysPCI, InspYear, Length, PavementAr, Functional)
  but holds no values. It does not define PCI or TodaysPCI or state the survey method.
- The 311 dataset (data.boston.gov) answered 403, so no request counts or close times exist yet.
- The Analytics Team's 2023 automated pothole detection pilot with Mercedes-Benz gives findings in words only.
- The streets projects page gives the Sidewalk Condition Index (sidewalks, not road pavement) and sidewalk
  mileage; this dossier is about road pavement, so they stay in the notes.
- The boston.com story of 2 December 2026 is journalism on the 311 data and quotes officials; it is a lead.

Run with: python3 -I scripts/extract_boston.py [--root DIR]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, run  # noqa: E402

SLUG = "boston"
YEAR_Q = "boston-pci-by-inspection-year"
VALUE_Q = "boston-pci-length-by-value"
CLASS_Q = "boston-pci-by-functional-class"
LAYER = "the Boston Public Works pavement condition layer (PWD.Pavement_condition, ArcGIS FeatureServer layer 3)"
CLASSES = (("AR - Arterial", "arterial"), ("CO - Collector", "collector"), ("RT - Residential Local", "residential-local"),
           ("RE - Residential Dead End", "residential-dead-end"))


def rows(root, led, source_id):
    """The attribute rows of an archived ArcGIS statistics response."""
    s = led.sources[source_id]
    if s.get("status") != "fetched":
        raise ExtractError(f"source {source_id} is not fetched")
    data = json.loads((Path(root) / s["archive"]).read_text(encoding="utf-8"))
    if "features" not in data:
        raise ExtractError(f"{source_id}: no features in the archived response")
    return data, [f["attributes"] for f in data["features"]]


def pci_index(year, share):
    return {"name": "Pavement Condition Index (PCI) as recorded in the Public Works pavement condition layer",
            "scale": "recorded values run from 0 to about 100; the layer's map legend uses 100, 75, 50 and 25 or less. "
                     "The layer does not define the index or say which PCI standard it follows.",
            "survey_year": year, "network_share_surveyed": share,
            "survey_method": NOT_STATED}


def build(root):
    led = Ledger(root, SLUG)
    claims = [target_claim(led)]
    claims += layer_claims(root, led)
    return claims


def layer_claims(root, led):
    claims = []
    _, by_year = rows(root, led, YEAR_Q)
    _, by_class = rows(root, led, CLASS_Q)
    vdata, by_value = rows(root, led, VALUE_Q)
    total = sum(r["segments"] for r in by_year)
    if total != sum(r["segments"] for r in by_class):
        raise ExtractError("inspection-year and functional-class queries disagree on the number of segments")
    if any(r["inspyear"] is None for r in by_year):
        raise ExtractError("a segment has no inspection year")
    years = sorted(r["inspyear"] for r in by_year)
    claims.append(led.base(
        YEAR_Q, id="bos-pci-layer-segments",
        statement=f"Boston's Public Works pavement condition layer holds {total:,} street segments, each with an "
                  f"inspection year from {years[0]} to {years[-1]}.",
        value=total, unit="street segments", period=f"inspections {years[0]}-{years[-1]}, retrieved 2026-12-17",
        kind="policy",
        method=f"Sum of segment counts over the inspection-year groups of an aggregate statistics query on {LAYER}; "
               "the functional-class query gives the same total.",
        confidence="provisional",
        caveats="A count of mapped segments, not of miles; the layer's segment lengths have no stated unit. Whether "
                "the layer covers every city-maintained street is not stated."))
    length_total = sum(r["length_sum"] for r in by_year)
    for r in by_year:
        y = r["inspyear"]
        if y < 2019:
            continue
        share = round(100 * r["length_sum"] / length_total, 1)
        mean = round(r["pci_avg"], 1)
        claims.append(led.base(
            YEAR_Q, id=f"bos-pci-mean-inspected-{y}",
            statement=f"The {r['segments']:,} street segments inspected in {y} have a mean PCI of {mean} in "
                      "Boston's pavement condition layer.",
            value=mean, unit="PCI (mean of segments)", period=str(y), kind="measured_condition",
            method=f"The pci_avg field for inspection year {y} in an aggregate statistics query on {LAYER}, rounded to "
                   f"one decimal; the network share is that year's segment length over the layer's total length "
                   "(a ratio, so the unit of length cancels).",
            confidence="provisional",
            caveats=f"An unweighted mean over {r['segments']:,} segments, not weighted by length or area. Each segment "
                    f"carries one inspection year in the layer, so this is the condition recorded for the streets "
                    f"inspected in {y}, not a citywide figure for that year, and years with few segments may not be "
                    "representative.",
            condition_index=pci_index(y, share)))
    for name, key in CLASSES:
        r = next((x for x in by_class if x["functional"] == name), None)
        if r is None:
            raise ExtractError(f"functional class {name} missing")
        label = name.split(" - ", 1)[1].lower()
        mean = round(r["todayspci_avg"], 1)
        claims.append(led.base(
            CLASS_Q, id=f"bos-todays-pci-mean-{key}",
            statement=f"Boston's {r['segments']:,} {label} street segments have a mean TodaysPCI of {mean} in the Public "
                      "Works pavement condition layer.",
            value=mean, unit="TodaysPCI (mean of segments)", period="as retrieved 2026-12-17", kind="measured_condition",
            method=f"The todayspci_avg field for functional class {name} in an aggregate statistics query on {LAYER}, "
                   "rounded to one decimal.",
            confidence="provisional",
            caveats="TodaysPCI is not defined in the layer; it may be a modelled current value projected from the "
                    "inspected PCI, and for most inspection years its mean is close to the inspected PCI's. An "
                    "unweighted mean over segments inspected between 2016 and 2024.",
            condition_index=pci_index("inspections 2016-2024, as current in the layer", NOT_STATED)))
    if not vdata.get("exceededTransferLimit") is True:
        raise ExtractError("expected the PCI-by-value query to be truncated; re-check the band logic")
    pcis = [r["pci"] for r in by_value]
    if pcis != sorted(pcis) or pcis[0] is None or max(pcis) <= 75:
        raise ExtractError("PCI-by-value rows are not ordered by PCI or stop at or below 75")
    for key, lo, hi, words in (("25-or-less", None, 25, "of 25 or less"), ("over-25-to-50", 25, 50, "above 25 and up to 50"),
                               ("over-50-to-75", 50, 75, "above 50 and up to 75")):
        n = sum(r["segments"] for r in by_value if (lo is None or r["pci"] > lo) and r["pci"] <= hi)
        claims.append(led.base(
            VALUE_Q, id=f"bos-pci-segments-{key}",
            statement=f"{n:,} street segments in Boston's pavement condition layer have a recorded PCI {words}.",
            value=n, unit="street segments", period="inspections 2016-2024, retrieved 2026-12-17", kind="measured_condition",
            method=f"Sum of segment counts over the PCI values {words} in an aggregate statistics query on {LAYER} that "
                   "groups segments by PCI. The query stopped at its 2,000-row limit, but it is ordered by PCI and its "
                   "last row is above 75, so every value up to 75 is present.",
            confidence="provisional",
            caveats="A count of segments, not of length; segments differ in length. The segments were inspected in "
                    "different years from 2016 to 2024. The bands follow the layer's map legend; the city's own "
                    "definition of good, fair or poor is not stated.",
            condition_index=pci_index("2016-2024", NOT_STATED)))
    return claims


def target_claim(led):
    cs = led.arc("boston-cityscore")
    cs.require(r"Pothole Repair On-Time % The Public Works Department repairs potholes to increase safety and "
               r"reduce vehicular damage\.", "CityScore pothole metric")
    target = int(cs.get(r"We aim to repair at least (\d+)% of potholes reported through 311 within one business "
                        r"day\.", "pothole target"))
    led.arc("boston-about-results").require(
        rf"We aim to repair at least {target}% of potholes reported through 311 within one business day\.",
        "same target on Boston About Results")
    return led.base(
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
                "that would show it could not be fetched. A closed 311 case is not always a repaired pothole.")


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

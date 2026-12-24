#!/usr/bin/env python3
"""Extract behavior for Kansas City, Missouri: derive claims from archived copies in sources/.

Only one archive holds a city figure that can be checked: an aggregate count of the rows in Open
Data KC's Pothole Tracker 2022 dataset (frqd-pm5w on data.kcmo.org), fetched 2026-12-21. It is a
Socrata `count(*)` response with no records. The dataset's name and its tie to Kansas City come from
the archived 2022 chart of pothole complaints resolved (kc-2022-complaints-chart), whose source
line names Open Data KC and links that dataset; the script checks both before writing the claim.

Not written:
- The 2022 chart loads its figures from a linked spreadsheet, so the archived page holds no values.
- The ICMA 311 data report page is a landing page with no figures in the archived text.
- The KSHB story (2019) is journalism. Its year-to-date count of pothole requests, its winter count
  of potholes filled, its reading of two days of cases and the Public Works spokesperson's account of
  how crews choose which holes to fill first stay leads, as news reports are elsewhere in this repo.
- Every kcmo.gov page was refused under robots.txt (HTTP 403), and the 2019 Pothole Requests count
  query answered 404.

Run with: python3 -I scripts/extract_kansas_city.py [--root DIR]
"""
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, run  # noqa: E402

SLUG = "kansas-city"
COUNT_2022 = "kc-pothole-tracker-2022-count"
CHART = "kc-2022-complaints-chart"
DATASET_ID = "frqd-pm5w"


def socrata_count(root, led, source_id):
    """The single count in an archived Socrata count(*) response."""
    s = led.sources[source_id]
    if s.get("status") != "fetched":
        raise ExtractError(f"source {source_id} is not fetched")
    if urlparse(s["url"]).hostname != "data.kcmo.org" or f"/resource/{DATASET_ID}.json" not in s["url"]:
        raise ExtractError(f"{source_id}: URL is not a query on Open Data KC dataset {DATASET_ID}")
    data = json.loads((Path(root) / s["archive"]).read_text(encoding="utf-8"))
    if not (isinstance(data, list) and len(data) == 1 and set(data[0]) == {"count"}):
        raise ExtractError(f"{source_id}: archived response is not a single count row")
    return int(data[0]["count"])


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # The chart names the city, the 311 centre, the year and the dataset the count was taken from.
    chart = led.arc(CHART)
    chart.require(r"2022 Kansas City pothole complaints resolved", "chart title naming Kansas City")
    chart.require(r"pothole complaints filed with Kansas City's 311 center in 2022", "chart description")
    chart.require(r"Source: Open Data KC", "chart source line")
    raw = chart.path.read_text(encoding="utf-8", errors="replace")
    if f"data.kcmo.org/311/Pothole-Tracker-2022/{DATASET_ID}" not in raw:
        raise ExtractError("chart no longer links the Pothole Tracker 2022 dataset")

    rows = socrata_count(root, led, COUNT_2022)
    claims.append(led.base(
        COUNT_2022, id="kc-pothole-tracker-2022-rows",
        statement=f"Open Data KC's Pothole Tracker 2022 dataset of 311 pothole requests held {rows:,} rows when counted "
                  "on 21 December 2026.",
        value=rows, unit="rows (311 pothole requests)", period="2022", kind="reported_demand",
        method=f"Socrata count(*) query on Open Data KC dataset {DATASET_ID}, archived as a single count with no records. "
               "The dataset's name and its scope (pothole complaints filed with Kansas City's 311 center in 2022) come "
               "from the archived 2022 chart, which cites it as its source.",
        confidence="provisional",
        caveats="A count of rows, not checked against the dataset's columns: whether each row is one request, whether "
                "every row was opened in 2022 and whether duplicates are removed are not stated. It counts what residents "
                "reported, which depends on 311 use, trust and demographics; it does not measure road condition and must "
                "not be used to compare cities."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

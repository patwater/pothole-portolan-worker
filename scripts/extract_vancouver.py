#!/usr/bin/env python3
"""Extract behavior for Vancouver: derive claims from archived copies in sources/.

The three fetched pages are the City of Vancouver open data portal's landing pages for the pavement
condition rating and the two 3-1-1 service request datasets. Their visible body is rendered by
script and holds nothing, but each page carries a schema.org Dataset record (JSON-LD) in its head,
with the dataset's name, creator and full description. This script reads that record with the json
module and checks that its creator is the City of Vancouver before using it.

Written: from the pavement condition rating record, the survey cycle the city states ("collected every
3-4 years"), as a policy range. Everything else in the records is method and scope, used in the
dossier's prose and checked here so the prose cannot drift from the archive: the 2020 survey, the
PCI under ASTM D6433, semi-automated collection by an external contractor, one lane surveyed on
local roads and one in each direction on arterials, the Major Road Network left out (surveyed by
TransLink), and the 3-1-1 system's start (June 2009) and upgrade (August 2022).

Not written:
- No index value, share by rating class or record count is in any archived page; the portal's
  catalog API, which would give them, refused under robots.txt on 2026-12-21.
- The case volume dataset answered 404; vancouver.ca (the data and maps page and the two records
  releases) refused under robots.txt.

Run with: python3 -I scripts/extract_vancouver.py [--root DIR]
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, run  # noqa: E402

SLUG = "vancouver"
PCR = "van-pavement-condition-rating"
REQ = "van-311-requests"
REQ_OLD = "van-311-2009-2021"


def dataset_record(root, led, source_id, name):
    """The schema.org Dataset record in the head of an archived portal page."""
    s = led.sources[source_id]
    if s.get("status") != "fetched":
        raise ExtractError(f"source {source_id} is not fetched")
    raw = (Path(root) / s["archive"]).read_text(encoding="utf-8")
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not m:
        raise ExtractError(f"{source_id}: no JSON-LD dataset record")
    rec = json.loads(m.group(1))
    if rec.get("@type") != "Dataset" or rec.get("name") != name:
        raise ExtractError(f"{source_id}: record is not the dataset {name!r}")
    if rec.get("creator", {}).get("name") != "City of Vancouver":
        raise ExtractError(f"{source_id}: record's creator is not the City of Vancouver")
    rec["text"] = re.sub(r"\s+", " ", rec["description"].replace("\u200b", ""))
    return rec


def need(rec, pattern, what):
    m = re.search(pattern, rec["text"])
    if not m:
        raise ExtractError(f"anchor not found for {what}: /{pattern}/")
    return m


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    p = dataset_record(root, led, PCR, "Pavement condition rating 2020")
    need(p, r"Pavement Condition data collected in 2020, is used to report the overall pavement condition \(PCI\) at "
            r"the network level", "survey year and index")
    need(p, r"Data was collected using a semi-automated process by an external contractor hired by the City", "method")
    need(p, r"The data was collected from 1 lane for local roads and 1 lane in each direction for arterial roads",
         "lanes surveyed")
    need(p, r"follow the American Society of Testing Materials \(ASTM\) D6433 standard", "standard")
    need(p, r"Major road network \(MRN\) roads are not included because they are collected by Translink", "MRN excluded")
    need(p, r"Very Good: .+ Good: .+ Fair: .+ Poor: .+ Very Poor: ", "five rating classes")
    need(p, r"extrapolated to represent the entire network", "extrapolation")
    lo, hi = (int(x) for x in need(p, r"avement condition data is collected every (\d+)-(\d+) years", "survey cycle").groups())
    claims.append(led.base(
        PCR, id="van-pavement-survey-cycle-years",
        statement=f"The City of Vancouver says its pavement condition data is collected every {lo} to {hi} years, in "
                  "the description of its pavement condition rating dataset (survey of 2020).",
        value=lo, unit=f"to {hi} years between pavement condition surveys (city's stated range)",
        period="dataset description as retrieved December 2026", kind="policy",
        method="Read from the description in the schema.org Dataset record of the open data portal's 'Pavement "
               "condition rating 2020' page: 'Pavement condition data is collected every 3-4 years.' The value is the "
               "low end of the stated range.",
        confidence="provisional",
        caveats="A stated practice, not a record of past survey dates; the only survey year the archived page names "
                "is 2020. The survey covers one lane on local roads and one lane in each direction on arterials, "
                "extrapolated to the whole network, and leaves out the Major Road Network, which TransLink surveys."))

    for sid, name, years in ((REQ, "3-1-1 service requests", "from 2022"),
                             (REQ_OLD, "3-1-1 service requests 2009-2021", "from 2009 to 2021")):
        r = dataset_record(root, led, sid, name)
        need(r, rf"Customer initiated service requests received by 3-1-1 Contact Centre {years}\.", "scope")
        need(r, r"The 3-1-1 case management system started collecting case service requests data on June 1, 2009\. The "
                r"system was upgraded on August 17, 2022\.", "system dates")
        need(r, r"Address data of some selected service request types (is|was) not disclosed to provide privacy "
                r"protection", "privacy note")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

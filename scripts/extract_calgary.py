#!/usr/bin/env python3
"""Extract behavior for Calgary: derive claims from archived copies in sources/.

Three archived city pages carry numbers.

- The pavement quality page gives the shares of the network in good, fair and poor condition on the city's
  Pavement Quality Index at the end of the 2025 construction season (the three shares are checked to add to a
  hundred), the PQI band cut points, the inspection cycle, the network's size in lane kilometres, and the target
  shares of good roads by road class that the city is developing as a level of service.
- The pothole repair page gives the targeted repair timelines by priority and the usual time to inspect.
- The Mobility status reports page (the 2025 report) gives, for 2022 to 2024 and January to October 2025, the
  number of pothole maintenance service requests and the number of potholes repaired.

Not written: the 311 dashboard page embeds its figures in a frame that was not archived, and the 311 summary report
reference explains the monthly reports without figures. The CBC article was unavailable. No budget or spending
figure is in any archived page. The pavement quality page also gives a national average share of good roads from
other municipalities' data; it is not written, because nothing says those municipalities rate roads on the same
index.

Run with: python3 -I scripts/extract_calgary.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "calgary"
PQ = "cal-pavement-quality"
PR = "cal-pothole-repair"
MS = "cal-mobility-status"
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
         "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14}


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    pq = led.arc(PQ)
    bands = pq.groups(r"PQI values below (\d+) are in poor condition, between (\d+) and less than ?(\d+) are in fair "
                      r"condition and (\d+) and above are in good condition", "PQI bands")
    poor_below, fair_lo, fair_hi, good_from = (int(x) for x in bands)
    if not (poor_below == fair_lo and fair_hi == good_from):
        raise ExtractError(f"PQI bands do not join up: {bands}")
    major = pq.get(r"Calgary's major roads are typically inspected (bi-annually)", "major road cycle")
    local_years = int(pq.get(r"Local roads, which are the roads in neighborhoods, are assessed every (\d+) years",
                             "local road cycle"))
    index = dict(
        name="Pavement Quality Index (PQI)",
        scale=f"Bands only: below {poor_below} poor, {fair_lo} to under {fair_hi} fair, {good_from} and above good; "
              "the page does not state the full range",
        survey_year="2025 (end of the construction season)",
        network_share_surveyed="not stated",
        survey_method="A condition assessment capturing the road surface and the structure beneath it, tracked in a "
                      f"pavement management data system; the page says major roads are typically inspected {major} "
                      f"and local roads every {local_years} years")
    year, good = pq.groups(r"As of the end of the (\d{4}) construction season, (\d+) percent of Calgary's roadways are "
                           r"classified as good or above condition", "good share")
    good = int(good)
    fair, poor = (int(x) for x in pq.groups(r"(\d+) percent of Calgary's roadways are classified as fair condition, "
                                            r"with (\d+) percent classified as poor", "fair and poor shares"))
    if good + fair + poor != 100:
        raise ExtractError(f"condition shares do not add to 100: {good} {fair} {poor}")
    for band, val, words in (("good", good, "good or above"), ("fair", fair, "fair"), ("poor", poor, "poor")):
        claims.append(led.base(
            PQ, id=f"cal-share-{band}-{year}",
            statement=f"{val} percent of Calgary's roadways were classified in {words} condition on the Pavement "
                      f"Quality Index as of the end of the {year} construction season.",
            value=val, unit="percent of roadways", period=year, kind="measured_condition", condition_index=index,
            method=f"Read from the pavement quality page's paragraph on what the PQI rating means; the good, fair and "
                   f"poor shares ({good}, {fair}, {poor}) add to 100.",
            confidence="provisional",
            caveats="The page does not say whether the shares are of lane kilometres or of road segments, or what "
                    "share of the network was inspected in 2025 rather than carried forward from earlier "
                    "inspections. The PQI is Calgary's own index and is not converted to any other."))

    lane_km = num(pq.get(r"Calgary's nearly ([\d,]+) lane kilometres of pavement are inspected regularly", "lane km"))
    claims.append(led.base(
        PQ, id="cal-network-lane-km",
        statement=f"Calgary has nearly {lane_km:,} lane kilometres of pavement, which are inspected regularly and "
                  "tracked in a pavement management data system, according to its pavement quality page.",
        value=lane_km, unit="lane-kilometres (approximate)", period="stated December 2026", kind="policy",
        method="Read from the pavement quality page's opening paragraph.",
        confidence="provisional",
        caveats="A rounded size of the network ('nearly'), for context. Not a measure of condition or of work done."))

    motion = pq.get(r"in response to a Notice of Motion put forward in (\d{4})", "notice of motion")
    pq.require(r"The City continues work to develop a level of service for our roadways", "level of service in progress")
    targets = (("arterial", r"(\d+)% of arterial roads in good or greater condition"),
               ("collector", r"(\d+)% of collector roads in good"),
               ("local", r"(\d+)% of local roads in good or greater condition"))
    for cls, pat in targets:
        val = int(pq.get(pat, f"{cls} target"))
        claims.append(led.base(
            PQ, id=f"cal-pqi-target-{cls}",
            statement=f"Calgary's target pavement quality level of service for {cls} roads is {val}% in good or "
                      "greater condition on the Pavement Quality Index, according to its pavement quality page.",
            value=val, unit=f"percent of {cls} roads in good or greater condition (target)",
            period="stated December 2026", kind="policy",
            method=f"Read from the page's list of target pavement quality levels by road class (arterial, collector, "
                   f"local).",
            confidence="provisional",
            caveats=f"The page says the city is still developing this level of service, in response to a Notice of "
                    f"Motion of {motion}, and that it was expected back at Council during budget deliberations in "
                    "November 2024; the page does not say whether Council adopted it. A target, not a measurement."
                    + (" The page's sentence for collectors breaks off after 'in good'." if cls == "collector" else "")))

    pr = led.arc(PR)
    pr.require(r"these are targeted timelines based on factors such as weather, resource capacity", "targets caveat")
    pr.require(r"prioritized using a five-point scale based on pothole severity, safety impacts and location", "scale")
    high = WORDS[pr.get(r"High Priority Locations \(Priority 1/2\): Repaired within (\w+) business days of inspection",
                        "high priority target").lower()]
    claims.append(led.base(
        PR, id="cal-pothole-target-high-priority",
        statement=f"Calgary targets repair of high priority potholes (priority 1 and 2) within {high} business days "
                  "of inspection, according to its pothole repair page.",
        value=high, unit="business days after inspection (target)", period="stated December 2026", kind="policy",
        method="Read from the pothole repair page's list of repair timelines by priority; the page writes the number "
               "as a word.",
        confidence="provisional",
        caveats="A targeted timeline that the page says can vary with weather, resource capacity, equipment and "
                "service priorities; it starts at inspection, not at the resident's report. No achieved repair time "
                "is published in the sources fetched."))
    m1, m2 = (WORDS[x.lower()] for x in pr.groups(r"Medium Priority Locations \(Priority 3\): Repaired within (\w+) - "
                                                    r"(\w+) months of inspection", "medium priority target"))
    claims.append(led.base(
        PR, id="cal-pothole-target-medium-priority",
        statement=f"Calgary targets repair of medium priority potholes (priority 3) within {m1} to {m2} months of "
                  "inspection, according to its pothole repair page.",
        value=m1, unit=f"to {m2} months after inspection (city's target range)", period="stated December 2026",
        kind="policy",
        method="Read from the pothole repair page's list of repair timelines by priority. The value is the low end "
               "of the stated range.",
        confidence="provisional",
        caveats="A targeted timeline that can vary, as the page says. Alleys and priority 4 and 5 potholes have no "
                "timeline; their repair depends on the volume of higher priority work."))
    i1, i2 = (WORDS[x.lower()] for x in pr.groups(r"Inspections are typically completed within (\w+) to (\w+) business "
                                                    r"days", "inspection time"))
    claims.append(led.base(
        PR, id="cal-pothole-inspection-time",
        statement=f"Calgary says pothole inspections are typically completed within {i1} to {i2} business days, "
                  "according to its pothole repair page.",
        value=i1, unit=f"to {i2} business days to inspect (city's stated range)", period="stated December 2026",
        kind="response_time",
        method="Read from the note under the repair timelines on the pothole repair page. The value is the low end of "
               "the stated range.",
        confidence="provisional",
        caveats="A typical range stated by the city, not a measured distribution of inspection times, and it does not "
                "say from what point it is counted. Added to the repair targets, it gives the time a resident might "
                "wait, but the page does not add them."))

    ms = led.arc(MS)
    ms.require(r"Past Mobility status reports 2025 Mobility Status Report", "report list")
    ms.require(r"Service requests \(# of requests\) Measure 2022 2023 2024 2025 \(Jan - Oct\)", "table header")
    periods = ("2022", "2023", "2024", "2025-jan-oct")
    req = [num(x) for x in ms.groups(r"Pothole maintenance 2022: ([\d,]+) 2023: ([\d,]+) 2024: ([\d,]+) 2025 \(Jan - "
                                     r"Oct\): ([\d,]+)", "pothole maintenance requests")]
    rep = [num(x) for x in ms.groups(r"Potholes repaired 2022: ([\d,]+) 2023: ([\d,]+) 2024: ([\d,]+) 2025 \(Jan - "
                                     r"Oct\): ([\d,]+)", "potholes repaired")]
    for p, r_, k in zip(periods, req, rep):
        when = "January to October 2025" if p.startswith("2025") else p
        period = "2025 (January to October)" if p.startswith("2025") else p
        claims.append(led.base(
            MS, id=f"cal-pothole-requests-{p}",
            statement=f"Calgary's Mobility Department counted {r_:,} pothole maintenance service requests in {when}, "
                      "according to its 2025 Mobility status report page.",
            value=r_, unit="pothole maintenance service requests (311)", period=period, kind="reported_demand",
            method="Read from the Pothole maintenance row of the page's service requests table (2022, 2023, 2024 and "
                   "January to October 2025).",
            confidence="provisional",
            caveats="A count of requests residents made through 311, which depends on how many people report and how "
                    "they report, not a measure of the streets. The page does not say whether duplicate requests are "
                    "removed." + (" Ten months only, so not comparable with full years." if p.startswith("2025") else "")))
        claims.append(led.base(
            MS, id=f"cal-potholes-repaired-{p}",
            statement=f"Calgary repaired {k:,} potholes in {when}, according to the service requests table of its "
                      "2025 Mobility status report page.",
            value=k, unit="potholes repaired", period=period, kind="program_output",
            method="Read from the Potholes repaired row of the page's service requests table.",
            confidence="provisional",
            caveats="A count of repairs, not of requests and not a measure of the pavement. The row sits in a table "
                    "headed as a count of requests, and the page does not say how potholes are counted; the pothole "
                    "repair page says crews may repair several potholes at one location."
                    + (" Ten months only, so not comparable with full years." if p.startswith("2025") else "")))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

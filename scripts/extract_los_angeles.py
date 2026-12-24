#!/usr/bin/env python3
"""Extract behavior for Los Angeles: derive claims from archived copies in sources/.

Two archived sources carry figures. StreetsLA's (Bureau of Street Services) Current Statistics and
Data page gives its pothole work in the February to March 2024 winter storm response and the
average resurfacing cycles for select and local streets. The mayor's release of February 21, 2026
gives the potholes repaired since the December storm and the year's repaving goal.

The source listed as la-pci-scores is not a Los Angeles source: the archived catalog page is San
Francisco Public Works' PCI dataset on data.sf.gov, so nothing is taken from it. The 2013-2014 311
catalog page and the MyLA311 FAQ carry no pothole figures; the FAQ says the new 311 system did not
migrate requests made before March 28, 2025. The Crosstown story is journalism and a lead only. See
cities/los-angeles/notes.md.

Run with: python3 -I scripts/extract_los_angeles.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "los-angeles"
STATS = "streetsla-current-statistics"
MAYOR = "la-mayor-pothole-surge"
STORM = "February 4 to March 12, 2024"


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- StreetsLA, Current Statistics and Data -----------------------------------------------------
    s = led.arc(STATS)
    s.require(r"Current Statistics and Data \| Bureau of Street Services", "page title")
    s.require(r"Winter Storm Emergency Response Statistics \(2/4/24 through 3/12/24\)", "storm table heading")
    closed, repairs, sqft = (num(x) for x in s.groups(
        r"Service Type Service Requests Potholes ([\d,]+) service requests closed ([\d,]+) individual repairs ([\d,]+) square feet "
        r"Land and Mudslides", "storm table, potholes row"))
    mobile = s.groups(r"Service Type Potholes Land and Mudslides Tree Emergencies Palm Fronds Service Requests ([\d,]+) service "
                      r"requests closed ([\d,]+) individual repairs ([\d,]+) square feet", "storm table, mobile view")
    if tuple(num(x) for x in mobile) != (closed, repairs, sqft):
        raise ExtractError("the desktop and mobile storm tables disagree")
    storm_caveat = ("Emergency response figures for one winter storm period, not a year. StreetsLA does not say how a repair "
                    "relates to a service request (one request can lead to several repairs). Counts of crew work, not a "
                    "measure of pavement condition.")
    method = ("Read from the Winter Storm Emergency Response Statistics table (2/4/24 through 3/12/24) on StreetsLA's Current "
              "Statistics and Data page, potholes row; the page's mobile view of the table gives the same figures.")
    claims.append(led.base(
        STATS, id="la-storm-pothole-requests-closed-2024",
        statement=f"StreetsLA reports closing {closed:,} pothole service requests during its winter storm response from "
                  f"{STORM}.",
        value=closed, unit="pothole service requests closed", period=STORM, kind="program_output", method=method,
        confidence="provisional",
        caveats=storm_caveat + " Requests closed count work done on residents' reports; they are not a count of reports made."))
    claims.append(led.base(
        STATS, id="la-storm-pothole-repairs-2024",
        statement=f"StreetsLA reports {repairs:,} individual pothole repairs during its winter storm response from {STORM}.",
        value=repairs, unit="individual pothole repairs", period=STORM, kind="program_output", method=method,
        confidence="provisional", caveats=storm_caveat))
    claims.append(led.base(
        STATS, id="la-storm-pothole-area-2024",
        statement=f"StreetsLA reports repairing {sqft:,} square feet of potholes during its winter storm response from {STORM}.",
        value=sqft, unit="square feet of pothole repair", period=STORM, kind="program_output", method=method,
        confidence="provisional", caveats=storm_caveat))

    sel_lo, sel_hi, loc_lo, loc_hi = s.groups(
        r"Resurfacing occurs, on average, every (\d+) to (\d+) years for .select streets. \(major arterial streets and corridors\) "
        r"and (\d+) to (\d+) years for .local streets. \(typically residential streets\)", "resurfacing cycles")
    s.require(r"Pavement Preservation Program \(PPP\) includes different treatments", "pavement preservation program")
    for key, label, lo, hi, what in (("select", "select streets", sel_lo, sel_hi, "major arterial streets and corridors"),
                                     ("local", "local streets", loc_lo, loc_hi, "typically residential streets")):
        claims.append(led.base(
            STATS, id=f"la-resurfacing-cycle-{key}",
            statement=f"StreetsLA says it resurfaces {label} ({what}) on average every {lo} to {hi} years.",
            value=f"{lo} to {hi}", unit="years between resurfacings, on average", period="2026 (page as retrieved)",
            kind="policy",
            method="Read from the Pavement Preservation section of StreetsLA's Current Statistics and Data page.",
            confidence="provisional",
            caveats="An average cycle as StreetsLA states it, not a measured interval and not a measure of condition. The "
                    "page does not say over what years the average holds."))

    # ---- Mayor's release, February 21, 2026 -------------------------------------------------------------
    m = led.arc(MAYOR)
    m.require(r"City Crews At Work: Mayor Bass Announces Surge in Resources to Fill Potholes Citywide", "release title")
    m.require(r"Posted on 02/21/2026", "release date")
    filled = num(m.get(r"Since the record-breaking holiday storm this past December, City crews have repaired more than ([\d,]+) "
                       r"potholes across Los Angeles", "potholes repaired since the storm"))
    claims.append(led.base(
        MAYOR, id="la-potholes-repaired-since-dec-storm-2026",
        statement=f"The mayor's office said on February 21, 2026 that city crews had repaired more than {filled:,} potholes since "
                  "the December holiday storm.",
        value=filled, unit="potholes repaired (more than)", period="December 2025 to February 21, 2026",
        kind="program_output",
        method="Read from the mayor's release 'City Crews At Work: Mayor Bass Announces Surge in Resources to Fill Potholes "
               "Citywide', posted 02/21/2026.",
        confidence="provisional",
        caveats="A rounded lower bound in a press release; the release does not give an exact count or say how repairs are "
                "counted. The storm is dated only as 'this past December'."))
    goal = num(m.get(r"the Bureau of Street Services plans to repave at least (\d+)\+? lane miles of City streets by the end of 2026",
                     "repaving goal"))
    claims.append(led.base(
        MAYOR, id="la-repaving-goal-2026",
        statement=f"The mayor's office said in February 2026 that StreetsLA plans to repave at least {goal} lane miles of city "
                  "streets by the end of 2026.",
        value=goal, unit="lane miles (goal)", period="2026", kind="policy",
        method="Read from the mayor's release of 02/21/2026, which writes the figure as 'at least 120+ lane miles'.",
        confidence="provisional",
        caveats="A stated plan, not miles repaved. The release gives no baseline and does not say whether lane miles of "
                "partial-width paving count."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

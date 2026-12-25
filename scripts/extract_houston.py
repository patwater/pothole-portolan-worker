#!/usr/bin/env python3
"""Extract behavior for Houston: derive claims from archived copies in sources/.

Two archived records carry numbers. A three-page summary of pothole figures, written in Word by Houston
Public Works (its PDF metadata names an HPW author) and released through KTRK-TV in February 2019, gives for
2015 to 2018 the potholes reported to 311, the reports that did not fit the city's pothole definition, the
potholes filled from 311 calls, those filled by the next business day, the potholes the department filled
proactively, and its own totals. The About Houston 311 page gives the helpline's launch and its yearly
volume of calls and service requests of all types.

Cross-checks: each year's total is the proactive fills plus the next-business-day fills, as the summary's
own sums state; for 2015 to 2017 the reports not fitting the definition plus the potholes filled from 311
calls equal the reports. For 2018 those two columns sum to three more than the reports column, so that
year's figures carry a caveat instead of failing the run.

Not written: the 311 heat map page is an application shell with no figures (it says the map is archived);
the summary's two pictures (a chart under "BY COMMUNITY" and an image on page 3) cannot be read as text.

Run with: python3 -I scripts/extract_houston.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "houston"
KTRK = "hou-ktrk-pothole-data-2019"
ABOUT = "hou-311-about"
YEARS = ("2015", "2016", "2017", "2018")
SRC = ("A Houston Public Works summary released through KTRK-TV in February 2019, archived from the station's "
       "site rather than from a city publication. ")
YEAR_NOTE = "The summary does not say whether its years are calendar or fiscal years. "
DEF_NOTE = ("The city's pothole definition changed between 2015 (up to 2.2 by 5.5 feet) and 2016 (up to 5 by 5 "
            "feet), so 2015 is not on the same footing as the later years. ")


def build(root):
    led = Ledger(root, SLUG)
    k = led.arc(KTRK)
    k.require(r"POTHOLES REPORTED TO 311", "311 table title")
    k.require(r"POTHOLES PROACTIVELY FILLED BY HOUSTON PUBLIC WORKS", "proactive table title")
    k.require(r"TOTAL POTHOLES REPORTED TO 311 & PROACTIVELY FILLED IN HOUSTON", "total table title")

    rows311, proactive, totals = {}, {}, {}
    for y in YEARS:
        rows311[y] = [num(x) for x in k.groups(rf"\b{y} ([\d,]+) ([\d,]+) ([\d,]+) ([\d,]+) ", f"311 row {y}")]
        proactive[y] = num(k.get(rf"\b{y}\*? ([\d,]+) (?:20\d\d|\*Productivity|TOTAL)", f"proactive row {y}"))
        a, b, t = k.groups(rf"\b{y} ([\d,]+) ?\+ ?([\d,]+) = ([\d,]+)", f"total row {y}")
        a, b, t = num(a), num(b), num(t)
        if a != proactive[y] or b != rows311[y][3] or a + b != t:
            raise ExtractError(f"{y} total does not reproduce: {a} + {b} = {t}, proactive {proactive[y]}, "
                               f"next day {rows311[y][3]}")
        totals[y] = t
        rep, notfit, filled, nextday = rows311[y]
        if y != "2018" and notfit + filled != rep:
            raise ExtractError(f"{y}: {notfit} + {filled} != {rep}")
        if nextday > filled:
            raise ExtractError(f"{y}: more filled by the next business day than filled")
    r18 = rows311["2018"]
    gap18 = r18[1] + r18[2] - r18[0]
    if gap18 != 3:
        raise ExtractError(f"2018 column gap changed: {gap18}")
    gap_note = ("For 2018 the reports not fitting the definition plus the potholes filled from 311 calls come to "
                f"{r18[1] + r18[2]:,}, three more than the {r18[0]:,} reports listed; the summary does not explain the gap. ")
    k.require(r"Productivity decreased due to trucks being out of service", "2018 footnote")
    k.require(r"about 9,000 potholes, were not passing to IMS", "2018 missing records")

    claims = []
    for y in YEARS:
        rep, notfit, filled, nextday = rows311[y]
        tail = (DEF_NOTE if y == "2015" else "") + (gap_note if y == "2018" else "") + YEAR_NOTE
        claims.append(led.base(
            KTRK, id=f"hou-311-pothole-requests-{y}",
            statement=f"Houston Public Works counted {rep:,} pothole requests reported to 311 in {y}, in the summary "
                      "released through KTRK-TV in February 2019.",
            value=rep, unit="requests", period=y, kind="reported_demand",
            method=f"Read from the {y} row of the table 'Potholes reported to 311', column 'Potholes Reported (311 Calls)'.",
            confidence="provisional",
            caveats=SRC + "A count of resident reports, not of potholes and not a measure of the streets. " + tail))
        claims.append(led.base(
            KTRK, id=f"hou-311-requests-not-pothole-{y}",
            statement=f"Of the pothole requests reported to 311 in {y}, Houston Public Works counted {notfit:,} that did "
                      "not fit its pothole definition, in the summary released through KTRK-TV in February 2019.",
            value=notfit, unit="requests", period=y, kind="reported_demand",
            method=f"Read from the {y} row of the table 'Potholes reported to 311', column 'Reports not Fitting Pothole "
                   "Definition'." + ("" if y == "2018" else " This column plus the potholes filled from 311 calls equals the reports column."),
            confidence="provisional",
            caveats=SRC + "A classification of resident reports by the department. The summary says a defect larger than "
                          "a pothole needs a skin patch or panel replacement instead. " + tail))
        claims.append(led.base(
            KTRK, id=f"hou-potholes-filled-311-{y}",
            statement=f"Houston Public Works filled {filled:,} potholes from 311 calls in {y}, according to the summary "
                      "released through KTRK-TV in February 2019.",
            value=filled, unit="potholes", period=y, kind="program_output",
            method=f"Read from the {y} row of the table 'Potholes reported to 311', column 'Potholes Filled (311 Calls)'.",
            confidence="provisional",
            caveats=SRC + "A count of crew work on reported potholes, not a measure of the streets. " + tail))
        claims.append(led.base(
            KTRK, id=f"hou-potholes-filled-next-day-{y}",
            statement=f"Houston Public Works filled {nextday:,} potholes from 311 calls by the next business day in {y}, "
                      f"out of {filled:,} filled from 311 calls, according to the summary released through KTRK-TV in "
                      "February 2019.",
            value=nextday, unit="potholes filled by the next business day", period=y, kind="response_time",
            method=f"Read from the {y} row of the table 'Potholes reported to 311', column 'Potholes Filled by Next "
                   f"Business Day (311 Calls)'; it does not exceed the {filled:,} filled from 311 calls that year.",
            confidence="provisional",
            caveats=SRC + "A count, not a time: the summary does not say how the next business day is counted or give "
                          "repair times for the rest. " + tail))
        claims.append(led.base(
            KTRK, id=f"hou-potholes-filled-proactive-{y}",
            statement=f"Houston Public Works filled {proactive[y]:,} potholes proactively in {y}, without a 311 call, "
                      "according to the summary released through KTRK-TV in February 2019.",
            value=proactive[y], unit="potholes", period=y, kind="program_output",
            method=f"Read from the {y} row of the table 'Potholes proactively filled by Houston Public Works'; the same "
                   "figure is the first term of that year's total.",
            confidence="provisional",
            caveats=SRC + "A count of crew work, not a measure of the streets. "
                    + ("The summary says productivity fell in 2018 with trucks out of service and an operator shortage, "
                       "and that about 9,000 fills were not recorded because of a mobile app fault, so are not in this "
                       "count. " if y == "2018" else "") + tail))
        claims.append(led.base(
            KTRK, id=f"hou-potholes-filled-total-{y}",
            statement=f"Houston Public Works gives {totals[y]:,} as its total of potholes filled in {y}, the proactive "
                      "fills plus those filled from 311 calls by the next business day, in the summary released through "
                      "KTRK-TV in February 2019.",
            value=totals[y], unit="potholes", period=y, kind="program_output",
            method=f"Read from the {y} row of the total table, '{proactive[y]:,} + {rows311[y][3]:,} = {totals[y]:,}'; "
                   "the two terms equal the proactive fills and the next-business-day fills, and the sum reproduces.",
            confidence="provisional",
            caveats=SRC + "The total counts only the 311 fills done by the next business day, not all fills from 311 "
                          f"calls ({rows311[y][2]:,} that year). A count of crew work, not a measure of the streets. "
                    + ("It leaves out the roughly 9,000 unrecorded 2018 fills. " if y == "2018" else "") + YEAR_NOTE))

    d15 = k.groups(r"In 2015 a pothole was defined as .{0,100}?up to ([\d.]+) feet by ([\d.]+) feet", "2015 definition")
    d16 = k.groups(r"In 2016 a pothole was redefined as .{0,100}?up to (\d+) feet by (\d+) feet", "2016 definition")
    claims.append(led.base(
        KTRK, id="hou-pothole-definition-2016",
        statement=f"Since 2016 Houston Public Works has defined a pothole as an area of missing or severely deteriorated "
                  f"pavement up to {d16[0]} feet by {d16[1]} feet, up from {d15[0]} feet by {d15[1]} feet in 2015, according to the summary released "
                  "through KTRK-TV in February 2019.",
        value=f"{d16[0]} feet by {d16[1]} feet", unit="(the largest area that counts as a pothole)", period="2016",
        kind="policy",
        method="Read from the summary's two footnotes on the definition of a pothole in 2015 and in 2016.",
        confidence="provisional",
        caveats=SRC + "The definition decides which reports count as potholes; larger defects are routed to skin "
                      "patching or panel replacement."))
    lane = num(k.get(r"Houston Public Works maintains ([\d,]+) lane miles of City streets", "lane miles"))
    claims.append(led.base(
        KTRK, id="hou-lane-miles-2019",
        statement=f"Houston Public Works said in February 2019 that it maintains {lane:,} lane miles of city streets.",
        value=lane, unit="lane miles", period="stated February 2019", kind="policy",
        method="Read from the sentence 'Houston Public Works maintains 16,000 lane miles of City streets' in the summary.",
        confidence="provisional",
        caveats=SRC + "A rounded figure."))
    cap = num(k.get(r"crews can fill up to (\d+) potholes per day", "crew capacity"))
    claims.append(led.base(
        KTRK, id="hou-crew-capacity-2019",
        statement=f"Houston Public Works said in February 2019 that its crews can fill up to {cap} potholes per day.",
        value=cap, unit="potholes per day (stated capacity)", period="stated February 2019", kind="program_output",
        method="Read from the sentence 'Houston Public Works crews can fill up to 300 potholes per day' in the summary.",
        confidence="provisional",
        caveats=SRC + "A stated capacity, not a measured daily rate."))

    ab = led.arc(ABOUT)
    launch = int(ab.get(r"In August (\d{4}), the City of Houston launched its 311 Houston Service Helpline", "launch year"))
    claims.append(led.base(
        ABOUT, id="hou-311-launch",
        statement=f"The City of Houston launched its 311 Houston Service Helpline in August {launch}.",
        value=launch, unit="year launched", period=str(launch), kind="policy",
        method="Read from the About Houston 311 page: 'In August 2001, the City of Houston launched its 311 Houston "
               "Service Helpline'.",
        confidence="provisional",
        caveats="The page says each request is assigned to a department with a deadline for resolution, but it gives "
                "no deadline for potholes."))
    sr = num(ab.get(r"create more than ([\d,]+, ?\d{3}) service requests a year", "service requests a year").replace(" ", ""))
    ab.require(r"311 agents handle more than one million calls every year", "calls a year")
    claims.append(led.base(
        ABOUT, id="hou-311-service-requests-per-year",
        statement=f"Houston's 311 page says its agents create more than {sr:,} service requests a year, of all types.",
        value=sr, unit="service requests a year (all types)", period="stated December 2026", kind="reported_demand",
        method="Read from the page's 'Did You Know?' box: 'more than 1 million calls and create more than 500, 000 "
               "service requests a year'.",
        confidence="provisional",
        caveats="A rounded lower bound for requests of more than 200 types, potholes among them, and the year it "
                "describes is not stated. It counts resident requests and is not a measure of the streets."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

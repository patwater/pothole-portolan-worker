#!/usr/bin/env python3
"""Extract behavior for Philadelphia: derive claims from archived copies in sources/.

The archived record with numbers is the City Controller's November 2016 review of pothole repair and
response, which examined the Streets Department's Cityworks records for potholes filled from 1 January 2015
to 30 June 2016 and reports yearly potholes filled and miles paved for FY2008 to FY2016. The city's current
service page states the repair standard.

Not written: the Controller's 2019 data release page is archived but its "Download Full Report" link is
empty, so its figures are not held; the 2008 "Hole Truth" copy is a web-archive frame with no text; the
PhillyVoice and Inquirer articles are journalism and stay leads; the 311 dataset page names the Carto SQL
API but holds no counts, so aggregate queries on it are listed as new sources.

Run with: python3 -I scripts/extract_philadelphia.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "philadelphia"
AUD = "philly-controller-pothole-2016"
SCOPE = ("Covers potholes the Streets Department repaired; state roads (PennDOT), SEPTA track areas, cave-ins "
         "and ditches are excluded. One Cityworks case can include several potholes, and the Controller found "
         "duplicate entries that may skew response times.")
FILLED = ("A count of potholes the Streets Department filled, as it reported them to the Controller. It measures "
          "repair work, not road condition or residents' requests.")


def build(root):
    led = Ledger(root, SLUG)
    a = led.arc(AUD)
    a.require(r"Review of Pothole Repair (?:&|and) Response", "title")
    a.require(r"November 2016", "date")
    claims = []

    page = led.arc("philly-report-pothole")
    page.require(r"The Department of Streets typically repairs potholes within three business days\.", "standard")
    a.require(r"customer service standard response time as three business days when reported by 2 p\.m\. Monday "
              r"through Friday", "audit standard")
    claims.append(led.base(
        "philly-report-pothole", id="philly-pothole-repair-standard",
        statement="Philadelphia's Department of Streets typically repairs potholes within three business days, "
                  "according to the city's service page for reporting street damage.",
        value="three business days", unit="(stated repair standard)", period="stated December 2026",
        kind="policy",
        method="Read from the Pothole entry of the city's report-a-pothole service page.",
        confidence="provisional",
        caveats="A standard, not a result. The Controller's 2016 review gives the same standard, counted from "
                "reports made by 2 p.m. on a weekday. Potholes on state roads are PennDOT's and those near trolley "
                "tracks involve SEPTA."))

    filled = num(a.get(r"After examining the records for ([\d,]+) potholes filled between January 1, 2015 and "
                       r"June 30, 2016", "potholes examined"))
    rows = a.groups(r"1 to 3 days ([\d,]+) ([\d.]+)% .{0,200}?4 to 49 days ([\d,]+) ([\d.]+)% .{0,200}?50 to 99 days "
                    r"([\d,]+) .{0,200}?100\+ days ([\d,]+) .{0,200}?Total ([\d,]+)", "response time table")
    on_time, on_pct, d4, _, d50, d100, total = num(rows[0]), float(rows[1]), num(rows[2]), rows[3], num(rows[4]), \
        num(rows[5]), num(rows[6])
    if on_time + d4 + d50 + d100 != total or total != filled:
        raise ExtractError(f"response table does not add up: {rows}")
    late = num(a.get(r"A total of ([\d,]+) pothole repairs, about 22\.42 percent, were completed outside", "late"))
    avg4 = a.get(r"repaired between four and 49 days, averaging about ([\d.]+) business days", "4-49 day average")
    if late != d4 + d50 + d100:
        raise ExtractError("late repairs do not match the table")
    claims.append(led.base(
        AUD, id="philly-potholes-repaired-within-standard-2015-2016",
        statement=f"Of {filled:,} potholes the Streets Department filled from January 2015 to June 2016, "
                  f"{on_time:,} ({on_pct} per cent) were repaired within its three-day standard, the City "
                  "Controller found.",
        value=on_pct, unit="per cent of potholes filled within three days", period="January 2015 to June 2016",
        kind="response_time",
        method="Read from the response-time table in the executive summary of the Controller's November 2016 "
               "review; the four bands were checked to sum to the total examined.",
        confidence="provisional",
        caveats=SCOPE + " The Controller converted calendar days to business days for this count."))
    claims.append(led.base(
        AUD, id="philly-potholes-repaired-late-2015-2016",
        statement=f"{late:,} of the potholes the Streets Department filled from January 2015 to June 2016 were "
                  "repaired outside its three-day standard, the City Controller found.",
        value=late, unit="potholes repaired late", period="January 2015 to June 2016", kind="response_time",
        method="Read from the executive summary of the Controller's November 2016 review and checked against the "
               "sum of the three late bands of its table.",
        confidence="provisional",
        caveats=SCOPE + f" Of these, {d4:,} took four to 49 days, averaging about {avg4} business days."))
    a.require(r"Twelve cases involving 52 potholes took over 100 days to repair, averaging 172 days", "100+ days")
    claims.append(led.base(
        AUD, id="philly-potholes-over-100-days-2015-2016",
        statement=f"{d100} potholes filled from January 2015 to June 2016, in twelve cases, took more than 100 "
                  "days to repair, averaging 172 days, the City Controller found.",
        value=d100, unit="potholes taking over 100 days", period="January 2015 to June 2016",
        kind="response_time",
        method="Read from the executive summary table and the \"Response time not met\" section of the review.",
        confidence="provisional",
        caveats=SCOPE + " The longest, 474 calendar days for 11 potholes on a Fairmount Park road, followed a "
                "status change from pothole to asphalt adjustment."))

    fy = a.groups(r"The Streets Department filled ([\d,]+) potholes in FY2014 and that figure climbed to ([\d,]+) the "
                  r"following year\. The Department fixed slightly less potholes, ([\d,]+), in FY2016\.", "FY counts")
    avg = num(a.get(r"Between FY2008 and FY2011, the average number of potholes filled each year was ([\d,]+)\.",
                    "FY2008-2011 average"))
    for year, v in zip(("FY2014", "FY2015", "FY2016"), fy):
        v = num(v)
        claims.append(led.base(
            AUD, id=f"philly-potholes-filled-{year.lower()}",
            statement=f"Philadelphia's Streets Department filled {v:,} potholes in {year}, according to the City "
                      "Controller's 2016 review.",
            value=v, unit="potholes filled", period=year, kind="program_output",
            method="Read from the Discussion section of the Controller's November 2016 review, which gives "
                   "figures the Streets Department supplied.",
            confidence="provisional",
            caveats=FILLED + f" The yearly average for FY2008 to FY2011 was {avg:,}; the review links the rise to "
                    "snowy winters and the age of road surfaces. Fiscal years run July to June."))

    goal = int(a.get(r"The Streets Department has an annual goal of paving (\d+) miles of streets", "paving goal"))
    claims.append(led.base(
        AUD, id="philly-paving-goal",
        statement=f"Philadelphia's Streets Department has an annual goal of paving {goal} miles of streets, which "
                  "it had not met since at least 2008, according to the City Controller's 2016 review.",
        value=goal, unit="miles a year (goal)", period="stated November 2016", kind="policy",
        method="Read from the Discussion section of the Controller's November 2016 review.",
        confidence="provisional",
        caveats="The review attributes the shortfall to a smaller workforce and budget cuts."))
    p15, p16 = a.groups(r"By 2015 and FY2016, the Department had paved (\d+) and (\d+) miles each year", "miles paved")
    p09 = int(a.get(r"in FY2009 when it paved (\d+) miles of road", "FY2009 miles"))
    p13 = int(a.get(r"The number of miles paved fell to (\d+) miles in FY2013", "FY2013 miles"))
    claims.append(led.base(
        AUD, id="philly-miles-paved-fy2016",
        statement=f"Philadelphia's Streets Department paved {p16} miles of streets in FY2016, against its annual "
                  f"goal of {goal} miles, according to the City Controller's 2016 review.",
        value=int(p16), unit="miles paved", period="FY2016", kind="program_output",
        method="Read from the Discussion section of the Controller's November 2016 review.",
        confidence="provisional",
        caveats=f"The review gives {p15} miles for the year before, {p09} in FY2009 (the closest to the goal) and "
                f"{p13} in FY2013, the lowest it reports."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

#!/usr/bin/env python3
"""Extract behavior for Philadelphia: derive claims from archived copies in sources/.

The archived record with numbers is the City Controller's November 2016 review of pothole repair and
response, which examined the Streets Department's Cityworks records for potholes filled from 1 January 2015
to 30 June 2016 and reports yearly potholes filled and miles paved for FY2008 to FY2016. The city's current
service page states the repair standard.

Two aggregate queries on the city's 311 table (public_cases_fc, through the Carto SQL API that the
OpenDataPhilly dataset page names) were archived on 2026-12-24. Both return only the service name
"Street Defect" for the pothole and street defect filter. One gives requests by calendar year of the
request; the other gives, for cases with a closed date, the median and 90th percentile days from request
to close. The two are cross-checked: closed cases never exceed requests in a year. The Controller's
review says the Streets Department sorts street defects into potholes, cave-ins and ditches, so the 311
counts cover more than potholes.

Not written: the Controller's 2019 data release page is archived but its "Download Full Report" link is
empty, so its figures are not held; the 2008 "Hole Truth" copy is a web-archive frame with no text; the
PhillyVoice and Inquirer articles are journalism and stay leads.

Run with: python3 -I scripts/extract_philadelphia.py [--root DIR]
"""
import json
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "philadelphia"
AUD = "philly-controller-pothole-2016"
SCOPE = ("Covers potholes the Streets Department repaired; state roads (PennDOT), SEPTA track areas, cave-ins "
         "and ditches are excluded. One Cityworks case can include several potholes, and the Controller found "
         "duplicate entries that may skew response times.")
COUNTS = "philly311-pothole-service-names-by-year"
CLOSE = "philly311-pothole-close-days-by-year"
STREET_DEFECT = ("The 311 service name is Street Defect, which the Controller's 2016 review says covers potholes, "
                 "cave-ins and ditches, so the count is wider than potholes alone.")
DEMAND = ("It counts what residents reported to Philly311, which depends on 311 use, trust and demographics; it "
          "does not measure road condition and must not be used to compare cities. Duplicates are not stated to "
          "be removed.")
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
    claims.extend(street_defect_311(led, a))
    return claims


def carto_rows(led, source_id, fields):
    """Rows of an archived Carto SQL response, after checking the URL is an aggregate on public_cases_fc."""
    s = led.sources[source_id]
    if s.get("status") != "fetched":
        raise ExtractError(f"source {source_id} is not fetched")
    q = unquote(s["url"])
    if urlparse(s["url"]).hostname != "phl.carto.com" or "FROM public_cases_fc" not in q or "GROUP BY" not in q \
            or "HAVING count(*) >= 10" not in q:
        raise ExtractError(f"{source_id}: URL is not a grouped aggregate on public_cases_fc")
    data = json.loads((Path(led.root) / s["archive"]).read_text(encoding="utf-8"))
    if set(data.get("fields", {})) != set(fields) or data.get("total_rows") != len(data.get("rows", [])):
        raise ExtractError(f"{source_id}: response fields or row count not as expected")
    names = {r["service_name"] for r in data["rows"]}
    if names != {"Street Defect"}:
        raise ExtractError(f"{source_id}: unexpected service names {names}")
    return {int(r["year"]): r for r in data["rows"]}


def street_defect_311(led, a):
    page = led.arc("philly-311-requests")
    page.require(r"This represents all service and information requests since December 8th, 2014 submitted to "
                 r"Philly311", "dataset scope")
    page.require(r"Carto", "Carto SQL API named")
    a.require(r"the apparent backlog of cases that had been repaired were not entered into the system as closed in a "
              r"timely manner", "close dates lag repairs")
    a.require(r"The Streets Department has three classifications of street defects: potholes, cave-ins and ditches",
              "street defect classes")
    counts = carto_rows(led, COUNTS, {"year", "service_name", "cases"})
    close = carto_rows(led, CLOSE, {"year", "service_name", "closed_cases", "median_days", "p90_days"})
    retrieved = led.sources[COUNTS]["retrieved"]
    full = [y for y in sorted(counts) if 2019 <= y <= 2025]
    if full != list(range(2019, 2026)) or set(close) != set(counts):
        raise ExtractError("311 responses do not cover 2019 to 2025 in both queries")
    out = []
    for y in sorted(counts):
        n, c = int(counts[y]["cases"]), close[y]
        if int(c["closed_cases"]) > n or not c["median_days"] <= c["p90_days"]:
            raise ExtractError(f"311 responses disagree for {y}: {counts[y]} {c}")
        partial = y == int(retrieved[:4])
        period = f"{y}-01-01 to {retrieved}" if partial else str(y)
        when = f"from 1 January {y} to the query date, {retrieved}," if partial else f"in {y}"
        out.append(led.base(
            COUNTS, id=f"philly-311-street-defect-requests-{'2026-to-date' if partial else y}",
            statement=f"Philly311 received {n:,} Street Defect service requests {when} according to an aggregate "
                      "query on the city's 311 table.",
            value=n, unit="requests", period=period, kind="reported_demand",
            method="Carto SQL count of rows in public_cases_fc by calendar year of requested_datetime, where the "
                   "service name contains pothole or street defect, groups of ten or more; only Street Defect "
                   "was returned.",
            confidence="provisional",
            caveats=STREET_DEFECT + " " + DEMAND + (" A partial year." if partial else "")))
    for y in full:
        c = close[y]
        n, closed = int(counts[y]["cases"]), int(c["closed_cases"])
        med, p90 = round(c["median_days"], 1), round(c["p90_days"], 1)
        common = (STREET_DEFECT + f" Counts only the {closed:,} of {n:,} requests made in {y} that had a closed date "
                  f"when queried on {retrieved}. A close date records when a case was marked closed, "
                  "not when a hole was filled: the Controller found state-road cases closed in batches long after "
                  "repair, and one case can hold several potholes. Calendar days, not business days, so not directly comparable with the three-day "
                  "standard.")
        how = ("Carto SQL percentile_cont over closed_datetime minus requested_datetime, in days, for Street "
               f"Defect requests made in {y} with a closed date; rounded to one decimal.")
        out.append(led.base(
            CLOSE, id=f"philly-311-street-defect-median-days-to-close-{y}",
            statement=f"Street Defect requests made to Philly311 in {y} took a median of {med} calendar days from "
                      "request to close, among those closed, according to an aggregate query on the city's 311 table.",
            value=med, unit="days (median, request to close)", period=str(y), kind="response_time",
            method=how, confidence="provisional", caveats=common))
        out.append(led.base(
            CLOSE, id=f"philly-311-street-defect-p90-days-to-close-{y}",
            statement=f"One in ten closed Street Defect requests made to Philly311 in {y} took more than {p90} "
                      "calendar days from request to close, according to an aggregate query on the city's 311 table.",
            value=p90, unit="days (90th percentile, request to close)", period=str(y), kind="response_time",
            method=how, confidence="provisional", caveats=common))
    reported = num(a.get(r"The initial data was made up of ([\d,]+) street defects reported to the Streets Department\. Of "
                         r"these repair requests",
                         "street defects reported 2015-2016"))
    out.append(led.base(
        AUD, id="philly-street-defects-reported-2015-2016",
        statement=f"The Streets Department's Cityworks system held {reported:,} street defect repair requests for the "
                  "period the City Controller reviewed, January 2015 to June 2016.",
        value=reported, unit="requests (street defects)", period="January 2015 to June 2016", kind="reported_demand",
        method="Read from the Methodology and Scope of Work section of the Controller's November 2016 review.",
        confidence="provisional",
        caveats="Reports of potholes, cave-ins and ditches through 311, the Streets Department and other channels, "
                "before the Controller narrowed them to the 21,397 pothole repairs it examined. " + DEMAND))
    return out


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

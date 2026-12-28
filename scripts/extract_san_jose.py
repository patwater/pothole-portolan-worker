#!/usr/bin/env python3
"""Extract behavior for San Jose: derive claims from archived copies in sources/.

Every city page on sanjoseca.gov and every Metropolitan Transportation Commission page except Vital Signs was
unavailable (robots.txt answered HTTP 403), so the claims rest on four kinds of archive:

- The Santa Clara Valley Transportation Authority's 2025 monitoring report section on street pavement, whose
  Table 1 gives each county jurisdiction's annual network PCI for 2023 and 2024 (San Jose's row is read, and its
  change column is checked against the two years), and which states the regional PCI goal.
- MTC's Vital Signs street pavement page, for the Bay Area average in 2024 (regional context only).
- The city's open data portal page for its 311 service request dataset, which lists the row count of each yearly
  file. These are requests of every type, not pothole requests.
- Two San Jose Spotlight articles from 2021 (April and June), which restate city figures: the average PCI then
  and the goal, the pavement maintenance backlog, the pavement maintenance budget, potholes filled, and the
  three-year paving plan. Press restating the city, so every one of these stays provisional.

Not written: the open data pages for the pavement index and paving archive datasets give no figure beyond dates
(they describe the survey method in words); the CSAC needs assessment page is a landing page with no figures;
Vital Signs names no San Jose figure in its text. The yearly 311 files were not fetched (rule 7), so no count of
pothole requests exists here.

Run with: python3 -I scripts/extract_san_jose.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "san-jose"
VTA = "sj-vta-tsmp-pavement"
VS = "sj-vitalsigns-pavement"
OD311 = "sj-opendata-311"
WORST = "sj-spotlight-worst-roads"
BACKLOG = "sj-spotlight-backlog"

PCI_SCALE = "0 to 100; 0 is failed and 100 is excellent or new"
VTA_METHOD = ("Visual inspection of the number and severity of surface distresses, per the report; the city's open "
              "data page says city streets are assessed every few years by a contracted electronic assessment vehicle "
              "and estimated by an algorithm in the years between")
PRESS = ("Reported by San Jose Spotlight, a local nonprofit newsroom, restating city figures; not a city publication, "
         "and the city document behind it was not fetched.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    vta = led.arc(VTA)
    vta.require(r"2025 Transportation Systems Monitoring Program Report", "report title")
    vta.require(r"Table 1\. 2024 Pavement Condition Index Scores by Jurisdiction in Santa Clara County", "table title")
    vta.require(r"Annual Network PCI Scores 2023 Annual Network PCI Scores 2024 Change 2023 to 2024", "table columns")
    vta.require(r"expressed as a numerical index between 0 and 100\. Zero is the worst or failed condition and 100 "
                r"represents a roadway that is in excellent or new condition", "scale")
    p23, p24, chg = (int(x) for x in vta.groups(r"San Jose (\d+) (\d+) (-?\d+) ", "San Jose row"))
    if p24 - p23 != chg:
        raise ExtractError(f"San Jose row does not difference out: {p23} {p24} {chg}")
    for year, val in (("2024", p24), ("2023", p23)):
        claims.append(led.base(
            VTA, id=f"sj-pci-{year}-vta",
            statement=f"San Jose's annual network Pavement Condition Index was {val} in {year}, according to the Santa "
                      "Clara Valley Transportation Authority's 2025 monitoring report.",
            value=val, unit="PCI points", period=year, kind="measured_condition",
            condition_index=dict(name="Pavement Condition Index (PCI), annual network score",
                                 scale=PCI_SCALE, survey_year=year, network_share_surveyed="not stated",
                                 survey_method=VTA_METHOD),
            method=f"Read from San Jose's row of Table 1 (annual network PCI for 2023 and 2024 and the change); "
                   f"{p24} minus {p23} reproduces the change column of {chg}.",
            confidence="provisional",
            caveats="Compiled by the county congestion management agency from MTC data and MTC staff, not published "
                    "by the city in the sources fetched. The column is labelled annual, unlike MTC's three-year moving "
                    "average, and the report does not say how a single year's score is formed for streets not "
                    "surveyed that year. The report's text on the table counts decreases for 2022 to 2023 while the "
                    "table shows 2023 to 2024."))
    goal = int(vta.get(r"The PCI Goal established for the Bay Area's local roadways is (\d+)\.", "regional goal"))
    if goal != int(vta.get(r"and the goal of (\d+) \(Good\)", "goal restated")):
        raise ExtractError("regional goal is stated two ways")
    claims.append(led.base(
        VTA, id="bay-area-pci-goal-vta",
        statement=f"The Pavement Condition Index goal established for the Bay Area's local roadways is {goal}, "
                  "according to the Santa Clara Valley Transportation Authority's 2025 monitoring report.",
        value=goal, unit="PCI points (regional goal)", period="stated in the 2025 report", kind="policy",
        method="Read from the report's peer county comparison sentence, cross-checked against the earlier sentence "
               "naming the goal of 75 (Good).",
        confidence="provisional",
        caveats="A regional goal, not a San Jose target, and not a measurement. The report does not say who "
                "established it or when."))

    vs = led.arc(VS)
    vs.require(r"PCI is calculated using a three-year moving average and ranges from zero \(failed\) to 100", "definition")
    region = int(vs.get(r"In 2024 Bay Area streets had an average PCI of (\d+)", "regional average"))
    if region != int(vs.get(r"The regional average PCI score held steady at (\d+) in 2024", "regional restated")):
        raise ExtractError("regional average stated two ways")
    claims.append(led.base(
        VS, id="bay-area-pci-2024-mtc",
        statement=f"MTC Vital Signs reports the average PCI across Bay Area streets in 2024 as {region}.",
        value=region, unit="PCI points", period="2024", kind="measured_condition",
        condition_index=dict(name="Pavement Condition Index (PCI), MTC Vital Signs",
                             scale="0 (failed) to 100 (brand-new)", survey_year="2024",
                             network_share_surveyed="not stated",
                             survey_method="A three-year moving average. Segment PCI is collected on a rolling basis "
                                           "and imputed for interim years from facility age and treatments using MTC "
                                           "StreetSaver."),
        method="Read from the page headline for the region, cross-checked against the regional performance sentence.",
        confidence="provisional",
        caveats="Regional context only, not a comparison between cities. A three-year moving average, unlike the "
                "annual network score in the county report."))

    od = led.arc(OD311)
    od.require(r"311 Service Request Data", "dataset title")
    rows = num(od.get(r"2025 Service Requests CSV Static Dataset Updated Dec 9, 2026 , ([\d,]+) rows", "2025 file rows"))
    claims.append(led.base(
        OD311, id="sj-311-requests-all-types-2025",
        statement=f"San Jose's open data portal lists its 2025 file of 311 service requests, of all request types, "
                  f"as holding {rows:,} rows.",
        value=rows, unit="rows in the 311 service request file (all request types)", period="2025",
        kind="reported_demand",
        method="Read from the dataset page's entry for the 2025 Service Requests CSV (static file, updated "
               "December 9, 2026).",
        confidence="provisional",
        caveats="Requests of every type, not pothole requests; the page does not say how many are about potholes or "
                "whether a row is one request. A count of what residents report, which depends on app adoption and "
                "habit, not a measure of the streets. The file itself was not fetched (rule 7)."))

    w = led.arc(WORST)
    w.require(r"June 2, 2021", "article date")
    avg = int(w.get(r"According to data from the city, San Jose has an average pavement condition index of (\d+)",
                    "average PCI 2021"))
    frm, to = (int(x) for x in w.groups(r"goal of lifting its average PCI score from (\d+) up to (\d+)", "goal"))
    if frm != avg:
        raise ExtractError("the goal's starting point differs from the average")
    claims.append(led.base(
        WORST, id="sj-pci-average-2021-spotlight",
        statement=f"San Jose had an average pavement condition index of {avg} according to city data, as San Jose "
                  "Spotlight reported in June 2021.",
        value=avg, unit="PCI points", period="2021 (as reported June 2021)", kind="measured_condition",
        condition_index=dict(name="Pavement condition index (PCI), as the article reports it",
                             scale="0 to 100, per the article", survey_year="not stated (reported June 2021)",
                             network_share_surveyed="not stated",
                             survey_method="The article says scores come from a laser-equipped truck that measures "
                                           "street surfaces"),
        method="Read from the article's sentence on city data; the goal sentence starts from the same figure.",
        confidence="provisional",
        caveats=PRESS + " The article does not say which year's survey or which average (one year or several) the "
                        "figure is, so it is not set beside the county report's annual scores as a trend."))
    claims.append(led.base(
        WORST, id="sj-pci-goal-2021-spotlight",
        statement=f"San Jose's goal, as San Jose Spotlight reported in June 2021, was to lift its average PCI score "
                  f"from {frm} to {to}.",
        value=to, unit="PCI points (city goal)", period="stated June 2021", kind="policy",
        method="Read from the article's sentence on the goal of lifting the average PCI score.",
        confidence="provisional",
        caveats=PRESS + " The article gives no target year for the goal itself; elsewhere it says the city projected "
                        "an average of that level in ten years."))
    backlog = int(w.get(r"About \$(\d+) million is attributed to pavement maintenance", "pavement backlog"))
    claims.append(led.base(
        WORST, id="sj-pavement-backlog-2021-spotlight",
        statement=f"About ${backlog} million of San Jose's infrastructure maintenance backlog was attributed to "
                  "pavement maintenance in 2021, as San Jose Spotlight reported.",
        value=backlog, unit="million USD (deferred pavement maintenance)", period="2021", kind="backlog",
        method="Read from the article's breakdown of the citywide backlog (total, roads and roadway lighting, then "
               "pavement maintenance).",
        confidence="provisional",
        caveats=PRESS + " The article says the figure was down from the amount reported in 2018. An estimate of "
                        "deferred work, not spending."))
    b12, b21 = (num(x) for x in w.groups(r"\$([\d.]+) million in the 2012 financial year to \$([\d.]+) million in "
                                         r"the 2021 financial year", "pavement budget"))
    for fy, val in (("2021", b21), ("2012", b12)):
        claims.append(led.base(
            WORST, id=f"sj-pavement-budget-fy{fy}-spotlight",
            statement=f"San Jose's budget for pavement maintenance was ${val} million in the {fy} financial year, as "
                      "San Jose Spotlight reported in June 2021.",
            value=val, unit="million USD", period=f"financial year {fy}", kind="spending",
            method="Read from the article's sentence on the pavement maintenance budget over the past decade.",
            confidence="provisional",
            caveats=PRESS + " A budget, not audited expenditure. The same sentence gives a larger figure for the "
                            "2020 financial year, so the series did not rise every year."))
    filled = num(w.get(r"Heyne estimates the city filled around ([\d,]+) potholes last year", "potholes filled"))
    claims.append(led.base(
        WORST, id="sj-potholes-filled-2020-spotlight",
        statement=f"San Jose filled around {filled:,} potholes in 2020, by a transportation department spokesperson's "
                  "estimate reported by San Jose Spotlight in June 2021.",
        value=filled, unit="potholes filled (estimate)", period="2020 (the year before June 2021)",
        kind="program_output",
        method="Read from the article's sentence on quick pothole filling ('last year', in an article of June 2021).",
        confidence="provisional",
        caveats=PRESS + " A spokesperson's rounded estimate. A count of repairs, not a measure of the pavement or of "
                        "requests."))

    bk = led.arc(BACKLOG)
    bk.require(r"April 5, 2021", "article date")
    plan = int(bk.get(r"The city began a three-year maintenance program this winter, which aims to repave (\d+) miles "
                      r"of city streets", "three-year plan"))
    y21 = int(bk.get(r"In 2021 alone, the plan covers (\d+) miles", "2021 miles"))
    w.require(r"207 of the 325 miles of streets that San Jose plans to pave in the next three years",
              "the other article's three-year figure, quoted in a caveat")
    if not y21 < plan:
        raise ExtractError("one year's miles exceed the three-year plan")
    claims.append(led.base(
        BACKLOG, id="sj-paving-plan-three-year-miles-spotlight",
        statement=f"San Jose's three-year paving plan begun in the winter of 2020 to 2021 aimed to repave {plan} miles "
                  "of city streets, as San Jose Spotlight reported in April 2021.",
        value=plan, unit="miles of streets planned for repaving", period="three years from winter 2020 to 2021",
        kind="program_output",
        method=f"Read from the article's sentence on the three-year maintenance program; its figure for 2021 alone "
               f"({y21} miles) is smaller, as it should be.",
        confidence="provisional",
        caveats=PRESS + " A plan, not miles delivered. The June 2021 article gives a different figure (325 miles) "
                        "for the streets the city planned to pave in the next three years, and neither article "
                        "explains the gap; the two may count different treatments."))
    claims.append(led.base(
        BACKLOG, id="sj-paving-plan-2021-miles-spotlight",
        statement=f"San Jose's paving plan covered {y21} miles of city streets in 2021, as San Jose Spotlight "
                  "reported in April 2021.",
        value=y21, unit="miles of streets planned for repaving", period="2021", kind="program_output",
        method="Read from the article's sentence on the plan for 2021, which splits it between major and local "
               "streets.",
        confidence="provisional",
        caveats=PRESS + " A plan for the year, not miles delivered."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

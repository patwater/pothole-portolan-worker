#!/usr/bin/env python3
"""Extract behavior for Louisville (Louisville Metro, Kentucky): derive claims from archived copies in sources/.

Five archived records about Louisville Metro carry numbers.

- Public Works' three-year paving plan for fiscal years 2022 to 2024 (released October 2021), with the 2020
  pavement condition survey: weighted average PCI by road class for 2013, 2015 and 2020, the share of local
  roads above PCI 55, the condition goals, the planning budget, Public Works' and its consultant's estimates of
  unmet need, the annual maintenance need, a recommended budget and the lane miles planned for FY22. The
  consultant's 5-Year PAVER Plan, bound into the same file, describes the automated survey.
- Metro Council's bulletin of June 26, 2026 on the amended FY27 budgets, with the paving allocation.
- Spectrum News 1, March 20, 2026, relaying the Mayor's Office count of potholes filled since January 1.
- Louisville Public Media, February 2016, giving the number of Metro roads resurfaced in 2015 from city data.
- The Kentucky Transportation Cabinet's FY2023 county supplement to its Maintenance Rating Program, with a
  pothole feature score for state-maintained roads in Jefferson County (not Metro streets).

Not written: four listed sources on louisvilleco.gov (the 2025 street resurfacing protocol, the six-year paving
budget map, the street maintenance page and the report-a-pothole page) belong to the City of Louisville,
Colorado, not Louisville Metro, Kentucky, and are not used. The Data.gov landing page for the 2025 Metro311
dataset describes the data but gives no counts. The Cabinet's pavement data page is a directory.

Run with: python3 -I scripts/extract_louisville.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "louisville"
PLAN = "lou-paving-plan-fy22"
COUNCIL = "lou-council-budget-fy2026-27"
SPEC = "lou-spectrum-pothole-repairs-2026"
LPM = "lou-lpm-repaving-suburbs-2016"
KYTC = "lou-kytc-county-supplement-fy23"

CLASSES = ["Local", "Secondary Collector", "Primary Collector", "Minor Arterial", "Major Arterial"]
PLAN_SRC = "From Louisville Metro Public Works' three-year paving plan for FY22 to FY24, released in October 2021."
SURVEY = dict(
    name="Pavement Condition Index (PCI), ASTM D6433, computed in PAVER",
    scale="0 to 100 (86 to 100 very good to excellent, 0 to 40 very poor)",
    survey_year=2020,
    network_share_surveyed=100,
    survey_method="Automated survey by Mandli Communications with vehicle-mounted cameras, LiDAR and laser crack "
                  "measurement; distresses rated to ASTM 6433-20 and PCI computed in PAVER 7. Divided roads were "
                  "driven in each direction, undivided roads in one.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []
    plan = led.arc(PLAN)
    plan.require(r"Our most recent survey, completed in 2020, rated all roadways for PCI", "2020 survey covered all roads")
    plan.require(r"standardized by ASTM D6433", "PCI standard")
    plan.require(r"automated pavement condition rating for approximately 2,178 centerline miles", "consultant scope")
    plan.require(r"PCI scores reported by a previous vendor collected in 2012", "previous vendor")
    pat = r"Weighted Avg PCI Classification 2013 2015 2020 " + " ".join(
        f"{c} (\\d+|N/A) (\\d+|N/A) (\\d+)" for c in CLASSES)
    g = plan.groups(pat, "PCI trend table")
    trend = {c: g[3 * i:3 * i + 3] for i, c in enumerate(CLASSES)}
    avg = plan.groups(r"N/A Average (\d+) (\d+) (\d+) (\d+) (\d+) Page", "district table average row")
    # The district table orders the classes Local, Primary Collector, Secondary Collector, Minor, Major.
    by_district = dict(zip(["Local", "Primary Collector", "Secondary Collector", "Minor Arterial", "Major Arterial"], avg))
    for c in CLASSES:
        if trend[c][2] != by_district[c]:
            raise ExtractError(f"2020 PCI for {c} differs between tables: {trend[c][2]} vs {by_district[c]}")

    for c in CLASSES:
        v = int(trend[c][2])
        slug = c.lower().replace(" ", "-")
        claims.append(led.base(
            PLAN, id=f"lou-pci-{slug}-2020",
            statement=f"Louisville Metro Public Works reports a weighted average Pavement Condition Index of {v} for "
                      f"{c.lower()} roads in its 2020 survey of all Metro-maintained roads.",
            value=v, unit="PCI points (weighted average, 0 to 100)", period="2020",
            kind="measured_condition", condition_index=dict(SURVEY),
            method=f"Read from the {c} row, 2020 column, of the Weighted Avg PCI table in the plan's conclusion; it "
                   "matches the Average row of the table of weighted average PCI by class and council district.",
            confidence="provisional",
            caveats=PLAN_SRC + " A weighted average for one road class, not a network figure; the plan gives none "
                               "for all classes together. The weighting is not described."))
    loc13 = int(trend["Local"][0])
    claims.append(led.base(
        PLAN, id="lou-pci-local-2013",
        statement=f"Louisville Metro Public Works reports a weighted average Pavement Condition Index of {loc13} for "
                  "local roads in its 2013 survey, the first of its three surveys.",
        value=loc13, unit="PCI points (weighted average, 0 to 100)", period="2013",
        kind="measured_condition",
        condition_index=dict(name="Pavement Condition Index (PCI), as reported by Public Works", scale="0 to 100",
                             survey_year=2013, network_share_surveyed="not stated",
                             survey_method="not stated for the 2013 survey; the plan says it established a PCI value "
                                           "for all classifications of roads, and the consultant's report refers "
                                           "to PCI scores collected by a previous vendor in 2012"),
        method="Read from the Local row, 2013 column, of the Weighted Avg PCI table in the plan's conclusion.",
        confidence="provisional",
        caveats=PLAN_SRC + " The plan does not say whether the 2013 survey used the same method as the 2020 survey, "
                           "so the two are not presented as a measured change."))

    above = plan.groups(r">55 (\d+)% (\d+)% (\d+)% (\d+)% (\d+)% <40", "share above 55 row")
    loc_above = int(above[0])
    claims.append(led.base(
        PLAN, id="lou-local-share-above-55-2020",
        statement=f"In Louisville Metro's 2020 survey, {loc_above} percent of local roads had a Pavement Condition "
                  "Index above 55, against Public Works' goal of at least 72 percent within ten years.",
        value=loc_above, unit="percent of local roads with PCI above 55", period="2020",
        kind="measured_condition", condition_index=dict(SURVEY),
        method="Read from the >55 row, Local column, of the Condition of Roadways by Classification table based on "
               "the 2020 pavement inspections; the goal is from the plan's Purpose section.",
        confidence="provisional",
        caveats=PLAN_SRC + " The plan does not say whether the share is of segments, length or area. In the same "
                           "table the 0 to 40 band and the below 40 row for local roads differ by one point."))
    plan.require(r"The goal on the local roads is to have at least 72% with an average PCI greater than 55", "local goal")

    goal = int(plan.get(r"achieving an average PCI greater than 55 on (\d+)% of the arterial and collector roads with fewer "
                        r"than 2% having a PCI less than 40 PCI over the next 3 years",
                        "arterial and collector goal"))
    claims.append(led.base(
        PLAN, id="lou-pci-goal-arterial-collector",
        statement=f"Louisville Metro Public Works set a goal of a PCI above 55 on {goal} percent of arterial and "
                  "collector roads, with fewer than 2 percent below 40, within three years of its FY22 plan.",
        value=goal, unit="percent of arterial and collector roads with PCI above 55 (goal)", period="FY22 to FY24",
        kind="policy",
        method="Read from the Purpose section of the plan.",
        confidence="provisional", caveats=PLAN_SRC + " A goal, not a result."))

    budget = num(plan.get(r"Public Works is using a paving budget of \$([\d,]+) for fiscal years 2022, 2023, and 2024",
                          "planning budget"))
    if len(re.findall(r"Total Budget \$" + f"{budget:,}", plan.flat)) != 3:
        raise ExtractError("the three fiscal year tables do not each show the planning budget")
    claims.append(led.base(
        PLAN, id="lou-paving-budget-fy22-24",
        statement=f"Louisville Metro Public Works planned on a paving budget of ${budget:,} a year for fiscal years "
                  "2022, 2023 and 2024.",
        value=budget, unit="USD per fiscal year (planning budget)", period="FY22 to FY24",
        kind="spending",
        method="Read from the plan's overview; each of the three fiscal year budget tables shows the same total.",
        confidence="provisional",
        caveats=PLAN_SRC + " A planning assumption of consistent funding, not an adopted appropriation or money spent."))

    lm = plan.get(r"Total \$10,730,452 \$[\d,]+ \$[\d,]+ \$[\d,]+ \$[\d,]+ \$[\d,]+ (\d+\.\d+)", "FY22 lane miles")
    block = plan.get(r"Proposed spending by Council District and Road Classification for FY 22(.*?)Total \$10,730,452",
                     "FY22 district table")
    rows = re.findall(r"\b(\d{1,2}) (?:\$[\d,]+ ){6}(\d+\.\d+)", block)
    if len(rows) != 26 or abs(sum(float(r[1]) for r in rows) - float(lm)) > 0.2:
        raise ExtractError(f"FY22 district lane miles do not add up to {lm}: {len(rows)} rows")
    claims.append(led.base(
        PLAN, id="lou-fy22-planned-lane-miles",
        statement=f"Louisville Metro Public Works planned to pave {lm} lane miles in fiscal year 2022, across all 26 "
                  "council districts.",
        value=float(lm), unit="lane miles planned for paving", period="FY22",
        kind="program_output",
        method="Read from the total row of Appendix A (proposed spending by council district and road class for "
               "FY 22); the 26 district rows add up to the total within rounding.",
        confidence="provisional",
        caveats=PLAN_SRC + " Planned work, not work completed."))

    need = num(plan.get(r"our analysis of the data and suggests there is \$([\d,]+)\.00 in unmet need", "PW unmet need"))
    paver = plan.get(r"the 5-Year PAVER Plan suggests Metro has \$([\d,]+\.\d\d) of unfunded need at the beginning",
                     "PAVER unfunded need")
    prior = num(plan.get(r"since 2015 when Public Works estimated a total unmet need of \$([\d,]+)", "2015 unmet need"))
    claims.append(led.base(
        PLAN, id="lou-unmet-need-public-works-2021",
        statement=f"Louisville Metro Public Works estimated ${need:,} in unmet paving need in its FY22 plan, down from "
                  f"its 2015 estimate of ${prior:,}.",
        value=need, unit="USD (unmet need, Public Works estimate)", period="2021 (FY22 plan)",
        kind="backlog",
        method="Read from the plan's discussion of the 5-Year PAVER Plan (our analysis of the data suggests there is "
               "N in unmet need).",
        confidence="provisional",
        caveats=PLAN_SRC + f" Public Works says it disagrees with its consultant's far larger figure (${paver}) and "
                           "gives no method for its own."))
    claims.append(led.base(
        PLAN, id="lou-unmet-need-paver-2021",
        statement=f"The consultant's 5-Year PAVER Plan for Louisville Metro put unfunded paving need at ${paver} at the "
                  "start of the plan.",
        value=paver, unit="USD (unfunded need, consultant model)", period="2021 (start of the 5-Year PAVER Plan)",
        kind="backlog",
        method="Read from the plan's discussion of the 5-Year PAVER Plan (Metro has N of unfunded need at the "
               "beginning of the plan). The value is kept as written, with cents.",
        confidence="provisional",
        caveats=PLAN_SRC + " A model output at a budget of $20 million a year, which Public Works says it does not "
                           "agree with, partly because the age of most pavement segments is not known."))

    maint = num(plan.get(r"from an estimated \$18,000,000 in 2015, to \$([\d,]+) in 2022", "annual maintenance need"))
    if f"2022 $ {maint:,}" not in plan.flat:
        raise ExtractError("annual maintenance need not matched in the FY2022 row of the table")
    claims.append(led.base(
        PLAN, id="lou-annual-maintenance-need-2022",
        statement=f"Louisville Metro Public Works estimated that maintaining its roads required a paving budget of "
                  f"${maint:,} in 2022.",
        value=maint, unit="USD per year (estimated need)", period="2022",
        kind="spending",
        method="Read from the plan's text (required paving budgets increasing to N in 2022) and matched against the "
               "2022 row of the annual maintenance column in its table.",
        confidence="provisional",
        caveats=PLAN_SRC + " An estimated need, not a budget or money spent."))

    rec = num(plan.get(r"annual paving budget for Louisville Metro should be expanded to \$([\d,]+) for the next fiscal",
                       "recommended budget"))
    claims.append(led.base(
        PLAN, id="lou-recommended-paving-budget",
        statement=f"Based on the 2020 survey, Louisville Metro Public Works recommended expanding the annual paving "
                  f"budget to ${rec:,} for the next fiscal year.",
        value=rec, unit="USD per year (recommended)", period="FY23 (recommendation in the FY22 plan)",
        kind="spending",
        method="Read from the plan's conclusion.",
        confidence="provisional",
        caveats=PLAN_SRC + " A recommendation, not an appropriation."))

    co = led.arc(COUNCIL)
    co.require(r"Louisville Metro Government sent this bulletin at 06/26/2026", "bulletin date")
    fy27 = num(co.get(r"\$(\d+) million in funding has been allocated to continue progress in addressing the paving "
                      r"needs of the community", "FY27 paving"))
    claims.append(led.base(
        COUNCIL, id="lou-paving-allocation-fy27",
        statement=f"Louisville Metro Council's amended FY27 capital and operating budgets allocate ${fy27} million to "
                  "paving, according to the council's bulletin of June 26, 2026.",
        value=fy27, unit="million USD", period="FY27 (2026-27)",
        kind="spending",
        method="Read from the list of budget amendments in the Metro Council bulletin.",
        confidence="supported",
        caveats="An allocation in the adopted budget, not money spent. The bulletin does not split it between "
                "resurfacing and other paving work."))

    sp = led.arc(SPEC)
    sp.require(r"PUBLISHED 7:40 AM ET Mar\. 20, 2026", "article date")
    filled = num(sp.get(r"Since Jan\. 1, workers from the Louisville Metro Department of Transportation have filled "
                        r"more than ([\d,]+) potholes, according to a release from the Louisville Mayor's Office",
                        "potholes filled"))
    claims.append(led.base(
        SPEC, id="lou-potholes-filled-2026-ytd",
        statement=f"Louisville Metro Department of Transportation crews filled more than {filled:,} potholes from "
                  "January 1 to March 20, 2026, Spectrum News 1 reported, citing the Mayor's Office.",
        value=filled, unit="potholes filled (lower bound)", period="January 1 to March 20, 2026",
        kind="program_output",
        method="Read from the Spectrum News 1 report published March 20, 2026 (Since Jan. 1, workers ... have filled "
               "more than N potholes, according to a release from the Louisville Mayor's Office).",
        confidence="provisional",
        caveats="A press report of a Mayor's Office release, which was not fetched; a lower bound (more than). It "
                "counts repairs, not requests and not the state of the streets."))

    lp = led.arc(LPM)
    roads = num(lp.get(r"Nearly (\d+) Metro-maintained roads were resurfaced during 2015", "roads resurfaced 2015"))
    claims.append(led.base(
        LPM, id="lou-roads-resurfaced-2015",
        statement=f"Louisville Public Media reported that nearly {roads} Metro-maintained roads were resurfaced during "
                  "2015, from Public Works data.",
        value=roads, unit="roads resurfaced (approximate)", period="2015",
        kind="program_output",
        method="Read from the Louisville Public Media article of February 2016 (Nearly N Metro-maintained roads were "
               "resurfaced during 2015).",
        confidence="provisional",
        caveats="A press analysis of city data, approximate (nearly); roads vary in length, so the count is not a "
                "measure of distance paved."))

    ky = led.arc(KYTC)
    ky.require(r"Maintenance Rating Program - FY 2023", "report title")
    ky.require(r"Three years of data \(2022, 2021, and 2020\) were used for this supplement", "data years")
    hdr = "BULLITT FRANKLIN HENRY JEFFERSON OLDHAM SHELBY SPENCER TRIMBLE Feature Description"
    seg = ky.get(re.escape(hdr) + r"(.*?)Total Score", "District Five table")
    vals = re.search(r"Potholes ((?:\d+\.\d ){8})", seg + " ")
    if not vals:
        raise ExtractError("Potholes row not found in District Five table")
    row = vals.group(1).split()
    score = float(row[hdr.split().index("JEFFERSON")])
    claims.append(led.base(
        KYTC, id="lou-kytc-jefferson-pothole-score-fy23",
        statement=f"The Kentucky Transportation Cabinet's FY2023 Maintenance Rating Program county supplement gives "
                  f"state-maintained roads in Jefferson County a score of {score} for the potholes feature.",
        value=score, unit="Maintenance Rating Program feature score (scale not stated)", period="2020 to 2022 data",
        kind="measured_condition",
        condition_index=dict(
            name="Kentucky Transportation Cabinet Maintenance Rating Program, potholes feature score",
            scale="not stated in the county supplement",
            survey_year="2020 to 2022 (three years combined)",
            network_share_surveyed="not stated",
            survey_method="Maintenance Rating Program sample ratings, combined to county level following a Kentucky "
                          "Transportation Center analysis; county confidence levels vary with road mileage"),
        method="Read from the Potholes row of the District Five scores table, in the column headed Jefferson (the "
               "fourth of eight counties).",
        confidence="provisional",
        caveats="State-maintained roads only, not Louisville Metro's streets. The supplement does not state the "
                "score's scale or how the feature is rated, so the figure is not compared with any other index."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

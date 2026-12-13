#!/usr/bin/env python3
"""Extract behavior for Toronto: derive claims from archived copies in sources/.

Toronto's figures come mainly from the Transportation Services program summary in the 2025
Budget: road condition by the share of major and local roads in good or fair condition (the
Pavement Quality Index), the pothole repair service level, potholes filled, the state of good
repair backlog and the ten-year road rehabilitation plan. The potholes page gives the repair
standard, and the Auditor General's 2025 utility cut audit gives the scale of cuts made into the
pavement each year.

The Auditor General's other archived reports (the 2017 bid-rigging audit, the 2023 winter
maintenance follow-up, the 2026 common-themes and annual reports) and the corporate asset
management release hold no road or pothole figure used here. The 311 service standard page links
two 2025 dashboards with pothole figures that were not archived; see cities/toronto/notes.md.

Run with: python3 -I scripts/extract_toronto.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num, run  # noqa: E402

SLUG = "toronto"
BUDGET = "toronto-ts-budget-2025"
BUDGET_DOC = "the Transportation Services program summary in Toronto's 2025 Operating Budget and 2025-2034 Capital Budget and Plan"
CAD = "million Canadian dollars"


def whole(x):
    """A float that is a whole number becomes an int, so the statement and the value read alike."""
    x = round(x, 3)
    return int(x) if x == int(x) else x


def pqi(year):
    return {"name": "Pavement Quality Index (PQI), reported as the share of roads in good or fair condition",
            "scale": "PQI score; a road is poor below 55 for major roads and below 45 for local roads. The full range "
                     "of the score and the cut between fair and good are not stated in this source.",
            "survey_year": year, "network_share_surveyed": NOT_STATED, "survey_method": NOT_STATED}


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- 2025 Budget, Transportation Services program summary ----------------------------------
    b = led.arc(BUDGET)
    b.require(r"2025 Program Summary Transportation Services", "program summary title")
    major, local = (num(x) for x in b.groups(
        r"In 2024, the percentage of Major Roads and Local Roads in good/fair condition is (\d+)% and (\d+)% respectively",
        "2024 good or fair shares"))
    major_poor, local_poor = (num(x) for x in b.groups(
        r"considered .poor. is when the Pavement Quality Index \(PQI\) is below a score of (\d+) for Major Roads and (\d+) for "
        r"Local Roads", "PQI poor thresholds"))
    b.require(r"starting in 2024, level of service for roads will be presented in terms of percentage of roads in "
              r"Poor/Fair/Good condition", "change of reporting basis")
    b.require(r"the accuracy of information will be further refined", "refinement caveat")
    basis = ("2024 is the first year the city reports road condition as the share of roads in each category rather than as "
             "an average PQI, and the budget says the accuracy of the converted data will be refined. The survey method "
             "and the share of the network surveyed are not stated.")
    for key, label, value in (("major", "Major Roads", major), ("local", "Local Roads", local)):
        claims.append(led.base(
            BUDGET, id=f"tor-{key}-roads-good-fair-2024",
            statement=f"Toronto reports {value} percent of its {label} in good or fair condition in 2024, by the Pavement "
                      "Quality Index.",
            value=value, unit=f"percent of {label.lower()}", period="2024", kind="measured_condition",
            method=f"Read from the service outcomes panel of {BUDGET_DOC}.",
            confidence="provisional", caveats=basis, condition_index=pqi(2024)))
    for key, label, value in (("major", "Major Roads", major_poor), ("local", "Local Roads", local_poor)):
        claims.append(led.base(
            BUDGET, id=f"tor-pqi-poor-threshold-{key}",
            statement=f"Toronto's 2025 budget counts one of its {label} as poor when its Pavement Quality Index is below {value}.",
            value=value, unit="PQI score", period="2025", kind="policy",
            method=f"Read from the service outcomes panel of {BUDGET_DOC}.",
            confidence="provisional", caveats="The full range of the PQI score is not stated in this source."))

    r22, r23, target, proj = (num(x) for x in b.groups(
        r"% of roadway potholes made safe (\d+)% (\d+)% (\d+)% 3 \d+% \d+% .{0,60}?within 4 days of receiving an (\d+)%",
        "pothole service level row"))
    b.require(r"2022 2023 2024 2024 2025 2026 Service Measure Status Actual Actual Target Projection Target Target",
              "service measure column heads")
    b.require(r"Transportation Services completed almost 300,000 potholes repairs in 2024, a 40% increase over 2023 "
              r"potholes, but attributed to delays in completing the requests withint? the 4 day timeline",
              "footnote 3")
    measure = "the share of roadway potholes made safe within 4 days of an emergency service request"
    for key, value, period, how in (("2022", r22, "2022", "actual"), ("2023", r23, "2023", "actual"),
                                    ("2024-projection", proj, "2024 (projection)", "projected")):
        claims.append(led.base(
            BUDGET, id=f"tor-potholes-made-safe-4-days-{key}",
            statement=f"Toronto's {how} figure for {measure} is {value} percent for {period.split(' ')[0]}.",
            value=value, unit="percent of roadway potholes", period=period, kind="response_time",
            method=f"Read from the service level measures table of {BUDGET_DOC} ({how} column for {period.split(' ')[0]}).",
            confidence="provisional",
            caveats=f"The target is {target} percent. A footnote ties the shortfall to a rise in repairs, almost 300,000 in "
                    "2024 and 40 percent more than in 2023, which delayed work past the 4-day timeline."
                    + (" A projection made for the 2025 budget, not a year-end actual." if key.endswith("projection") else "")))
    claims.append(led.base(
        BUDGET, id="tor-potholes-made-safe-4-days-target",
        statement=f"Toronto's target is to make {target} percent of roadway potholes safe within 4 days of an emergency "
                  "service request.",
        value=target, unit="percent of roadway potholes", period="2024-2026", kind="policy",
        method=f"Read from the service level measures table of {BUDGET_DOC}; the target is the same for 2024, 2025 and 2026.",
        confidence="provisional",
        caveats="Performance has fallen short of it: the same table gives 69 percent in 2022, 16 percent in 2023 and a "
                "50 percent projection for 2024. The measure counts potholes made safe, which can be a temporary patch."))
    b.require(r"% of roadway potholes made safe \d+% \d+% (\d+)% 3 \1% \1%", "same target in each year")
    filled = num(b.get(r"Filled ([\d,]+) potholes in 2024", "potholes filled in 2024"))
    claims.append(led.base(
        BUDGET, id="tor-potholes-filled-2024",
        statement=f"Toronto Transportation Services reports that it filled {filled:,} potholes in 2024.",
        value=filled, unit="potholes filled", period="2024", kind="program_output",
        method=f"Read from the experience and successes list of {BUDGET_DOC}.",
        confidence="provisional",
        caveats="A footnote in the same document puts 2024 repairs at almost 300,000, 40 percent more than in 2023. The "
                "potholes page says the number varies from year to year with freeze-thaw cycles."))
    km = num(b.get(r"Resurfacing or reconstructing approximately (\d+) kilometres of local and major roads",
                   "km resurfaced or reconstructed"))
    claims.append(led.base(
        BUDGET, id="tor-roads-resurfaced-km-2024",
        statement=f"Toronto reports resurfacing or reconstructing about {km} kilometres of local and major roads, listed "
                  "among its 2024 results.",
        value=km, unit="kilometres of road", period="2024", kind="program_output",
        method=f"Read from the experience and successes list of {BUDGET_DOC}.",
        confidence="provisional",
        caveats="The budget gives the figure as approximate and lists it under the capital spend rate it supported; the "
                "year is inferred from the list, which reports 2024 results."))

    maj_now, maj_2034, maj_share = b.groups(
        r"The backlog for Major Roads will increase from \$([\d.]+) billion at the end of 2024 to \$([\d.]+) billion, or about "
        r"(\d+) per cent of assets, by 2034", "major roads backlog")
    loc_now, loc_2034, loc_share = b.groups(
        r"The backlog for Local Roads will increase from \$([\d.]+) million at the end of 2024 to \$([\d.]+) billion, or about "
        r"(\d+) per cent of assets, by 2034 if no additional funding for SOGR is provided", "local roads backlog")
    backlog_caveat = ("The budget's estimate of road rehabilitation needs not yet funded, updated for recent cost escalation; "
                      "it is not a survey of the pavement.")
    for key, label, now, later, share, now_m in (
            ("major", "Major Roads", maj_now, maj_2034, maj_share, whole(float(maj_now) * 1000)),
            ("local", "Local Roads", loc_now, loc_2034, loc_share, whole(float(loc_now)))):
        claims.append(led.base(
            BUDGET, id=f"tor-{key}-roads-backlog-2024",
            statement=f"Toronto estimates the rehabilitation backlog for its {label} at {now_m:,.0f} million Canadian dollars "
                      "at the end of 2024.",
            value=now_m, unit=CAD, period="end of 2024", kind="backlog",
            method=f"Read from the state of good repair section of {BUDGET_DOC}"
                   + (", converted from billions to millions." if key == "major" else "."),
            confidence="provisional", caveats=backlog_caveat))
        later_m = whole(float(later) * 1000)
        claims.append(led.base(
            BUDGET, id=f"tor-{key}-roads-backlog-2034-projection",
            statement=f"Toronto projects the rehabilitation backlog for its {label} to reach {later_m:,.0f} million Canadian "
                      f"dollars, about {share} percent of the asset value, by 2034 without added state of good repair funding.",
            value=later_m, unit=CAD, period="2034 (projection)", kind="backlog",
            method=f"Read from the state of good repair section of {BUDGET_DOC}, converted from billions to millions.",
            confidence="provisional",
            caveats=backlog_caveat + " A projection under the 2025-2034 capital plan as proposed."))
    major_plan, local_plan = b.groups(
        r"Of this, \$([\d.]+) million is planned for the Major Road Rehabilitation Program, and \$([\d.]+) million is planned "
        r"for Local Road Rehabilitation", "ten-year rehabilitation plan")
    b.require(r"Excluding the Gardiner Expressway and Don Valley Parkway, the 10-Year Capital Plan will fund", "plan scope")
    for key, label, value in (("major", "Major Road Rehabilitation Program", major_plan),
                              ("local", "Local Road Rehabilitation", local_plan)):
        claims.append(led.base(
            BUDGET, id=f"tor-{key}-road-rehab-plan-2025-2034",
            statement=f"Toronto's 2025-2034 capital plan sets aside {float(value):,.3f} million Canadian dollars for "
                      f"{label}.",
            value=float(value), unit=CAD, period="2025-2034", kind="spending",
            method=f"Read from the state of good repair section of {BUDGET_DOC}.",
            confidence="provisional",
            caveats="Planned funding over ten years, not money spent. It excludes the Gardiner Expressway and Don Valley "
                    "Parkway. The budget reports that capital spending from 2020 to 2024 averaged 85 percent of plan."))

    # ---- Potholes page ----------------------------------------------------------------------------
    pg = led.arc("toronto-potholes-page")
    days = pg.get(r"Crews will repair potholes within (four|\d+) days of it being reported", "repair standard")
    days_n = {"four": 4}.get(days, None) or num(days)
    if days_n != 4:
        raise ExtractError(f"potholes page repair standard is {days}, not four days")
    claims.append(led.base(
        "toronto-potholes-page", id="tor-pothole-repair-standard-days",
        statement=f"Toronto's potholes page, as retrieved in 2026, says crews will repair potholes within {days_n} days of a report.",
        value=days_n, unit="days", period="2026", kind="policy",
        method="Read from the City of Toronto potholes page (the text says four days).",
        confidence="provisional",
        caveats="The budget's version of the standard is narrower: a pothole made safe within 4 days of an emergency "
                "service request. In winter, potholes are patched with cold mix as a temporary repair."))

    # ---- Auditor General, utility cut audit, June 25, 2025 --------------------------------------
    ag = led.arc("toronto-ag-2025-256794")
    ag.require(r"Audit of Transportation Services: Improving Utility Cut Permit and Inspection Processes Date: June 25, 2025",
               "audit title and date")
    cuts = num(ag.get(r"Each year, the Utility Management Unit of Transportation Services issues approximately ([\d,]+) utility "
                      r"cut permits", "permits a year"))
    claims.append(led.base(
        "toronto-ag-2025-256794", id="tor-utility-cut-permits-per-year",
        statement=f"Toronto issues about {cuts:,} utility cut permits a year, each allowing a utility to excavate part of the "
                  "public right-of-way, according to the Auditor General's 2025 audit.",
        value=cuts, unit="permits per year", period="2025", kind="program_output",
        method="Read from the summary of the Auditor General's June 25, 2025 report on utility cut permits.",
        confidence="provisional",
        caveats="An approximate annual figure. A cut may open pavement, sidewalk or boulevard. The audit estimated that the "
                "city may have forgone about 20 million dollars in pavement degradation fees from 2018 to 2024 for lack of "
                "cut size data, and recommended charging them."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

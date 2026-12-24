#!/usr/bin/env python3
"""Extract behavior for Cincinnati: derive claims from archived copies in sources/.

What is used:
- The 2025 pavement evaluation report by Roadway Asset Services for the Department of
  Transportation and Engineering (dated March 2026, data collected August 10 to September 18,
  2025): the network PCI, the share of rated centerline miles in each PCI band, the backlog share
  (PCI below 40), how much of the network was rated, the share of asphalt segments with potholes
  in the distress inventory, and the consultant's budget scenarios (the fix-all need, the
  steady-state budget and the budget the scenarios assumed).
- The Street Rehabilitation Program page: lane miles managed, the approximate annual budget, the
  page's own overall PCI figure, and the cost-of-street-rehab table for fiscal years 2018 to 2025.
- The 311 pothole request page: the stated response window.
- The February 2023 city release: pothole requests received and potholes repaired from January 1
  to February 9, 2023.
- Internal Audit's July 2023 pothole repair operations audit: the repair-log sample and the crew
  workload.

What is not used:
- The WCPO story (February 2024) is journalism. Its figures (an overall PCI of 70, about 1,100
  pothole requests in early 2024) are leads only; the city documents behind them were not archived.
- The December 2016 CincyInsights launch release names a potholes dashboard and the open data portal but
  gives no pothole figure.

Run with: python3 -I scripts/extract_cincinnati.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num, run  # noqa: E402

SLUG = "cincinnati"
PCI = "cin-pci-survey-2025"
PCI_DOC = ("the 2025 pavement evaluation report prepared by Roadway Asset Services for Cincinnati's Department of "
           "Transportation and Engineering (dated March 2026)")
REHAB = "cin-street-rehab"
REHAB_DOC = "the Street Rehabilitation Program page of Cincinnati's Department of Transportation and Engineering"
BANDS = (("excellent", "Excellent", "92 - 100"), ("very-good", "Very Good", "82 - 91"), ("good", "Good", "68 - 81"),
         ("fair", "Fair", "50 - 67"), ("poor", "Poor", "35 - 49"), ("very-poor", "Very Poor", "20 - 34"),
         ("failed", "Failed", "0 - 19"))
YEARS = [f"FY{y}" for y in range(2018, 2026)]


def need_city(arc, what):
    if "Cincinnati" not in arc.flat:
        raise ExtractError(f"{what} does not name Cincinnati")


def pci_index(share, method_extra=""):
    return {"name": "Pavement Condition Index (PCI), ASTM D6433-11",
            "scale": "0 to 100, where 0 is a failed road and 100 an excellent one; bands Excellent 92-100, Very Good "
                     "82-91, Good 68-81, Fair 50-67, Poor 35-49, Very Poor 20-34, Failed 0-19",
            "survey_year": 2025, "network_share_surveyed": share,
            "survey_method": "Automated survey by a data collection vehicle with laser crack measurement (LCMS-2) and "
                             "right-of-way imagery, August 10 to September 18, 2025; distresses rated by software under "
                             "ASTM D6433-11 over the full length of each section's outside travel lane" + method_extra}


def rehab_row(arc, label, nxt):
    """The eight fiscal-year cells of one row of the cost-of-street-rehab table, FY2018 to FY2025."""
    body = arc.get(re.escape(label) + r" (.*?) " + re.escape(nxt), f"rehab table row {label}")
    body = re.sub(r"(\d), (\d{3})", r"\1,\2", body)  # the page prints one cell as "$35, 500"
    cells = re.findall(r"\$\d[\d,]*(?:, \d{3})?(?:\.\d+)?(?: m)?(?: \(est\.\))?|N/A|\d+(?:\.\d+)?(?: \(est\.\))?", body)
    return cells


def cell_value(cell):
    est = "(est.)" in cell
    c = cell.replace("(est.)", "").replace(" m", "").replace(", ", ",").strip()
    return num(c), est


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- 2025 pavement evaluation report ---------------------------------------------------------
    p = led.arc(PCI)
    need_city(p, "pavement report")
    p.require(r"Pavement Evaluation Report City of Cincinnati, OH March 2026", "report title and date")
    p.require(r"The pavement data collection started on August 10, 2025, and completed on September 18, 2025", "dates")
    p.require(r"ASTM D6433-11 is based on a 0 to 100 rating scale where 0 represents a failed roadway condition and 100 "
              r"represents an excellent roadway condition", "scale")
    p.require(r"The inspections covered 100% of the length of a section for the outside lane of travel", "lane covered")
    with_pci, with_pct, without, total = p.groups(
        r"Total With PCI ([\d.,]+) ([\d.]+)% Total Without PCI ([\d.,]+) [\d.]+% Total ([\d.,]+) 100\.00%",
        "inspection breakdown totals")
    with_pci, with_pct, total = num(with_pci), num(with_pct), num(total)
    share = with_pct
    avg = num(p.get(r"the weighted arithmetic average PCI for all roads was (\d+)", "network PCI"))
    p.require(rf"The City's network average PCI score is {avg} \(as of September, 2025\)", "network PCI restated")
    p.require(r"The network PCI in 2025 was 60\.3", "scenario starting PCI")
    claims.append(led.base(
        PCI, id="cin-network-pci-2025",
        statement=f"Cincinnati's 2025 pavement survey gives the city's street network an average Pavement Condition Index "
                  f"of {avg}, in the Fair band.",
        value=avg, unit="PCI (0-100)", period="2025", kind="measured_condition",
        method=f"Read from the executive summary and results section of {PCI_DOC}, which call it the weighted arithmetic "
               "average PCI of all rated roads.",
        confidence="provisional",
        caveats="The same report starts its budget scenarios from a network PCI of 60.3, and the city's Street "
                "Rehabilitation Program page, as retrieved, gives an overall rating of 67 from undated data. The survey "
                "rated the outside travel lane of each section.",
        condition_index=pci_index(share)))

    rows = {}
    for key, label, rng in BANDS:
        area, apct, miles, mpct = p.groups(
            rf"{re.escape(rng)} {label} ([\d,]+) ([\d.]+)% ([\d.]+) ([\d.]+)%", f"PCI band {label}")
        rows[key] = num(mpct)
        claims.append(led.base(
            PCI, id=f"cin-pci-band-{key}-share-2025",
            statement=f"Cincinnati's 2025 pavement survey rated {num(mpct)} percent of the city's rated centerline miles "
                      f"{label} (PCI {rng.replace(' - ', ' to ')}).",
            value=num(mpct), unit="percent of rated centerline miles", period="2025", kind="measured_condition",
            method=f"Read from Table 1.1, PCI ranges by percent, of {PCI_DOC} (percent of network miles column).",
            confidence="provisional",
            caveats=f"By area the same band holds {num(apct)} percent of rated pavement. Shares are of the "
                    f"{with_pci} centerline miles that received a PCI.",
            condition_index=pci_index(share)))
    total_pct = round(sum(rows.values()), 1)
    if abs(total_pct - 100.0) > 0.2:
        raise ExtractError(f"PCI band shares sum to {total_pct}, not 100")

    backlog = num(p.get(r"Currently approximately ([\d.]+)% of the roadway network falls into this category", "backlog"))
    p.require(r"these are the roads that fall below a PCI of 40", "backlog definition")
    p.require(rf"The current backlog sits at {backlog}%, which is considered high", "backlog restated")
    claims.append(led.base(
        PCI, id="cin-pci-backlog-share-2025",
        statement=f"Cincinnati's 2025 pavement report puts about {backlog} percent of the road network in its backlog, "
                  "the roads with a PCI below 40.",
        value=backlog, unit="percent of the road network", period="2025", kind="measured_condition",
        method=f"Read from the results section and the summary of {PCI_DOC}.",
        confidence="provisional",
        caveats="The report's own band table splits at 35, not 40, and names no Serious category, though the backlog "
                f"sentence does; the table's Very Poor and Failed bands together hold "
                f"{round(rows['very-poor'] + rows['failed'], 1)} percent of rated miles. The "
                "report does not say whether the figure is by miles or by area.",
        condition_index=pci_index(share)))

    claims.append(led.base(
        PCI, id="cin-pci-centerline-miles-rated-2025",
        statement=f"Cincinnati's 2025 pavement survey gave a PCI to {with_pci} of the {total:,} centerline miles in the "
                  "city's network.",
        value=with_pci, unit="centerline miles rated", period="2025", kind="program_output",
        method=f"Read from Table 3.1, inspection breakdown, of {PCI_DOC}.",
        confidence="provisional",
        caveats=f"That is {with_pct} percent of the network. The rest was not collected because it was not accessible, "
                "gated, under construction or for other reasons the table lists."))

    lo, mod = (num(x) for x in p.groups(r"Potholes ([\d.]+)% ([\d.]+)% [\d.]+% Rutting", "pothole distress row"))
    p.require(r"Table 6.7: Cincinnati, OH Asphalt Distress Breakdown by Percentage of Segments", "distress table")
    for sev, value in (("low", lo), ("moderate", mod)):
        claims.append(led.base(
            PCI, id=f"cin-asphalt-segments-{sev}-potholes-2025",
            statement=f"Cincinnati's 2025 pavement survey found {sev}-severity potholes on {value} percent of asphalt "
                      "street segments.",
            value=value, unit="percent of asphalt segments", period="2025", kind="measured_condition",
            method=f"Read from Table 6.7, asphalt distress breakdown by percentage of segments, of {PCI_DOC}.",
            confidence="provisional",
            caveats="A segment counts if it shows any pothole of that severity. The survey ran from August to "
                    "September, after the late-winter season when potholes mostly form, and covered one lane per section.",
            condition_index=pci_index(share)))

    fix_all = num(p.get(r"the City needs a total budget of (\$[\d,]+) to treat all of their roads", "fix-all need"))
    claims.append(led.base(
        PCI, id="cin-fix-all-need-2025",
        statement=f"Cincinnati's 2025 pavement report estimates that treating every road in its current condition would "
                  f"cost {fix_all:,} dollars.",
        value=fix_all, unit="dollars", period="2025", kind="backlog",
        method=f"Read from the unlimited funding (fix all) scenario of {PCI_DOC}.",
        confidence="provisional",
        caveats="A model estimate from the consultant's budget software, using the report's assumed unit costs; mill and "
                "overlay makes up 72.98 percent of it. It is not a survey of the pavement."))
    ss = num(p.get(r"Approximately (\$[\d,]+) per year is needed to maintain a Network PCI of ~60", "steady state"))
    claims.append(led.base(
        PCI, id="cin-steady-state-budget-need-2025",
        statement=f"Cincinnati's 2025 pavement report estimates that about {ss:,} dollars a year is needed to hold the "
                  "network PCI near 60.",
        value=ss, unit="dollars per year", period="2025-2030", kind="spending",
        method=f"Read from the steady state network PCI scenario of {PCI_DOC}.",
        confidence="provisional",
        caveats="An estimate of need from a five-year model with 4 percent yearly cost inflation, not money budgeted or "
                "spent. The report also says the current budget of about 21 million dollars would let the PCI slip from "
                "60.3 to 59.9."))
    cur = num(p.get(r"Cincinnati has a budget of (\$[\d,]+) which was run in two forms", "scenario budget"))
    claims.append(led.base(
        PCI, id="cin-scenario-annual-budget-2026",
        statement=f"Cincinnati's 2025 pavement report models the city's annual pavement budget as {cur:,} dollars.",
        value=cur, unit="dollars per year", period="FY2026-27", kind="spending",
        method=f"Read from the budget scenarios section of {PCI_DOC}, which says the scenarios were updated in fiscal year "
               "2026/27.",
        confidence="provisional",
        caveats="The budget the consultant was given for its scenarios, not an appropriation read from a city budget "
                "document; the report elsewhere rounds it to about 21 million dollars."))

    # ---- Street Rehabilitation Program page ------------------------------------------------------
    r = led.arc(REHAB)
    need_city(r, "street rehab page")
    lm, budget = r.groups(r"The Department of Transportation & Engineering \(DOTE\) manages ([\d,]+) lane miles of streets "
                          r"in the City of Cincinnati, covering all 52 neighborhoods\. DOTE's focus is its annual street "
                          r"rehabilitation program, which is budgeted at approximately \$(\d+) million annually",
                          "lane miles and budget")
    lm, budget = num(lm), num(budget)
    claims.append(led.base(
        REHAB, id="cin-lane-miles-managed",
        statement=f"Cincinnati's Department of Transportation and Engineering says it manages {lm:,} lane miles of city "
                  "streets, as its page read in 2026.",
        value=lm, unit="lane miles", period="2026", kind="policy",
        method=f"Read from {REHAB_DOC}.",
        confidence="provisional",
        caveats="A lane mile is 10 feet wide by 1 mile long. The February 2023 public services release gives the patched "
                "network as over 3,000 lane miles."))
    claims.append(led.base(
        REHAB, id="cin-street-rehab-budget-annual",
        statement=f"Cincinnati's street rehabilitation program is budgeted at about {budget} million dollars a year, as the "
                  "program page read in 2026.",
        value=budget, unit="million dollars per year", period="2026", kind="spending",
        method=f"Read from {REHAB_DOC}.",
        confidence="provisional",
        caveats="An approximate figure; the page says grants add to it. The page's own table gives lower capital budgets "
                "for recent fiscal years, and the 2025 pavement report models about 20.35 million dollars."))
    rng = r.get(r"We rehabilitate approximately (\d+ to \d+) lane miles per year out of the estimated", "lane miles a year")
    claims.append(led.base(
        REHAB, id="cin-lane-miles-rehabbed-per-year-stated",
        statement=f"Cincinnati's program page, as it read in 2026, says the city rehabilitates approximately {rng} lane miles a "
                  "year.",
        value=rng, unit="lane miles per year", period="2026", kind="program_output",
        method=f"Read from {REHAB_DOC}.",
        confidence="provisional",
        caveats="A stated range; the page's own table reports between 20 and 96 lane miles rehabilitated a year, "
                "excluding grants, from fiscal years 2018 to 2025."))
    page_pci = num(r.get(r"The city's overall PCI rating is (\d+) based on latest data available", "page PCI"))
    r.require(r"We assess the status of each of the city's 6,000 \+ streets every year by scoring their respective condition "
              r"on a scale of zero to 100", "page PCI method")
    claims.append(led.base(
        REHAB, id="cin-page-overall-pci",
        statement=f"Cincinnati's street rehabilitation page, as retrieved in 2026, gives the city's overall PCI rating as "
                  f"{page_pci}.",
        value=page_pci, unit="PCI (0-100)", period="not stated", kind="measured_condition",
        method=f"Read from {REHAB_DOC}, which says it is based on the latest data available.",
        confidence="provisional",
        caveats="The page does not date the figure. The 2025 survey report gives a network average of 61, so this figure "
                "appears to come from an earlier year or a different averaging. The page says streets are graded by block "
                "or segment and averaged into one score per street.",
        condition_index={"name": "Pavement Condition Index (PCI)", "scale": "0 to 100, banded as in the 2025 survey report",
                         "survey_year": NOT_STATED, "network_share_surveyed": NOT_STATED,
                         "survey_method": "Not stated beyond each street being scored every year by block or segment "
                                          "and averaged per street"}))

    r.require(r"Cost of Street Rehab by Lane Mile FY 2018 FY 2019 FY 2020 FY 2021 FY 2022 FY 2023 FY 2024 FY 2025",
              "table header")
    r.require(r"FY 2024 and 2025 data is estimated", "estimate note")
    r.require(r"Dollar amounts are rounded to nearest hundred thousand place", "rounding note")
    r.require(r"Lane miles reported as completed in a given construction season may be funded by multiple prior budget "
              r"fiscal years", "funding note")
    table = (
        ("Street Rehab CIP Budget", "Street Rehab CAP Budget", "cip-budget", "million dollars", "spending",
         "the street rehabilitation budget in the Capital Improvement Program, funded by the transportation department"),
        ("Street Rehab CAP Budget", "Rehab Cost Per LM", "cap-budget", "million dollars", "spending",
         "the street rehabilitation budget in the Capital Acceleration Plan, which ran from fiscal years 2016 to 2021"),
        ("Rehab Cost Per LM", "Total LM Rehab, excluding grants", "rehab-cost-per-lane-mile", "dollars per lane mile",
         "spending", "the cost to rehabilitate one lane mile"),
        ("Total LM Rehab, excluding grants", "Preventive Maintenance Cost Per LM", "lane-miles-rehabbed", "lane miles",
         "program_output", "the lane miles rehabilitated, excluding grant-funded work"),
        ("Preventive Maintenance Cost Per LM", "Total LM Preventive Maintenance", "preventive-cost-per-lane-mile",
         "dollars per lane mile", "spending", "the cost of preventive maintenance per lane mile"),
        ("Total LM Preventive Maintenance", "Notes:", "lane-miles-preventive", "lane miles", "program_output",
         "the lane miles given preventive maintenance"),
    )
    for label, nxt, key, unit, kind, what in table:
        cells = rehab_row(r, label, nxt)
        if len(cells) > len(YEARS):
            raise ExtractError(f"row {label} has {len(cells)} cells: {cells}")
        for fy, cell in zip(YEARS, cells):
            if cell == "N/A":
                continue
            value, est = cell_value(cell)
            year = fy[2:]
            note = "An estimate; the page says fiscal 2024 and 2025 figures are estimated."
            if fy == "FY2025":
                note += " The same notes also say fiscal 2025 data is not yet available."
            if kind == "spending" and unit == "million dollars":
                note_base = "Budgeted amounts, not money spent, rounded to the nearest hundred thousand dollars."
            elif kind == "spending":
                note_base = "A unit cost as the page reports it, not a total."
            else:
                note_base = ("A count of work done, not a measure of pavement condition. Lane miles completed in a season "
                             "may be funded from several prior fiscal years.")
            if key == "lane-miles-preventive" and fy == "FY2021":
                continue
            claims.append(led.base(
                REHAB, id=f"cin-{key}-{fy.lower()}",
                statement=f"Cincinnati's street rehabilitation table gives {what} in fiscal year {year} as "
                          f"{value:,} {unit}{' (estimated)' if est else ''}.",
                value=value, unit=unit, period=fy, kind=kind,
                method=f"Read from the cost-of-street-rehab-by-lane-mile table on {REHAB_DOC} ({fy[:2]} {year} column).",
                confidence="provisional",
                caveats=note_base + (" " + note if est else "")
                + (" No preventive maintenance was done in fiscal 2021, because of the COVID-19 pandemic."
                   if key == "lane-miles-preventive" else "")
                + (" The page prints this cell with a stray space, as $35, 500." if ", " in cell else "")))
    pm_row = rehab_row(r, "Total LM Preventive Maintenance", "Notes:")
    if pm_row[3] != "N/A":
        raise ExtractError("FY2021 preventive maintenance is no longer N/A")
    r.require(r"No preventive maintenance was conducted in fiscal year 2021 due to the COVID 19 pandemic", "COVID note")

    # ---- 311 pothole request page -----------------------------------------------------------------
    s = led.arc("cin-311-pothole")
    need_city(s, "311 page")
    weeks = s.get(r"Department of Public Services crews respond within (two|\d+) weeks - often within a few days",
                  "response window")
    weeks = {"two": 2}.get(weeks) or num(weeks)
    claims.append(led.base(
        "cin-311-pothole", id="cin-pothole-response-window-weeks",
        statement=f"Cincinnati's 311 pothole page, as retrieved in 2026, says public services crews respond within {weeks} "
                  "weeks, often within a few days.",
        value=weeks, unit="weeks", period="2026", kind="policy",
        method="Read from the Pothole Repair on City Street request page of 311Cincy (the text says two weeks).",
        confidence="provisional",
        caveats="The page says high volume and bad weather can lengthen the timeline. The 2023 internal audit found the "
                "only metric then in use was that potholes be filled within a reasonable amount of time. Highways and "
                "their ramps belong to the state and private streets are not repaired."))

    # ---- February 2023 release ------------------------------------------------------------------
    u = led.arc("cin-pothole-update-2023")
    need_city(u, "February 2023 release")
    u.require(r"Update on City Pothole Repair Efforts", "release title")
    u.require(r"Pothole Service Requests \(SR\) 01/01/2023 to 02/09/2023", "period")
    srs, closed, fixed = (num(x) for x in u.groups(
        r"([\d,]+) Pothole SR's Received \(excludes duplicates\) ([\d,]+) Closed Pothole SR's ([\d,]+) Total Potholes "
        r"Repaired \(multiple pothole repairs per SR\)", "request and repair counts"))
    period = "2023-01-01 to 2023-02-09"
    claims.append(led.base(
        "cin-pothole-update-2023", id="cin-pothole-requests-2023-jan-feb",
        statement=f"Cincinnati received {srs:,} pothole service requests from January 1 to February 9, 2023, excluding "
                  "duplicates.",
        value=srs, unit="requests", period=period, kind="reported_demand",
        method="Read from the City of Cincinnati release Update on City Pothole Repair Efforts (February 2023).",
        confidence="provisional",
        caveats="Counts how many reports residents made in about six weeks of winter, which depends on how readily people "
                "use 311; it is not a measure of the pavement."))
    claims.append(led.base(
        "cin-pothole-update-2023", id="cin-potholes-repaired-2023-jan-feb",
        statement=f"Cincinnati's Department of Public Services repaired {fixed:,} potholes from January 1 to February 9, "
                  "2023.",
        value=fixed, unit="potholes repaired", period=period, kind="program_output",
        method="Read from the City of Cincinnati release Update on City Pothole Repair Efforts (February 2023).",
        confidence="provisional",
        caveats="One request can lead to several repairs. The release describes the repairs as temporary fixes to make "
                "travel safe."))
    claims.append(led.base(
        "cin-pothole-update-2023", id="cin-pothole-requests-closed-2023-jan-feb",
        statement=f"Cincinnati closed {closed:,} pothole service requests from January 1 to February 9, 2023.",
        value=closed, unit="requests closed", period=period, kind="program_output",
        method="Read from the City of Cincinnati release Update on City Pothole Repair Efforts (February 2023).",
        confidence="provisional",
        caveats=f"More requests were closed than the {srs:,} received in the same weeks, so some closed requests were "
                "opened before January 1. Closing a request is crew work, not a measure of the pavement."))

    # ---- Internal Audit, July 2023 ------------------------------------------------------------------
    a = led.arc("cin-pothole-audit-2023")
    need_city(a, "audit")
    a.require(r"Subject: Pothole Repair Operations Audit", "audit subject")
    a.require(r"Date: July 17, 2023", "audit date")
    a.require(r"The data collected was from fiscal year \(FY\) 2021 through May 2023", "audit data period")
    n_bad, n_all = a.groups(r"found (\d+) of (\d+) \(100%\) were incomplete", "log sample")
    if n_bad != n_all:
        raise ExtractError("log sample is no longer all incomplete")
    n_all = num(n_all)
    claims.append(led.base(
        "cin-pothole-audit-2023", id="cin-audit-repair-logs-incomplete-2023",
        statement=f"Cincinnati's 2023 internal audit found all {n_all} of the daily pothole repair logs it sampled "
                  "incomplete.",
        value=n_all, unit="sampled repair logs, all incomplete", period="2023", kind="policy",
        method="Read from the findings of Internal Audit's July 17, 2023 Pothole Repair Operations Audit, which sampled "
               "two weeks of logs from two yards.",
        confidence="provisional",
        caveats="A small sample. The department agreed and said an electronic system could replace the paper logs."))
    crew = num(a.get(r"Each pothole crew may receive up to (\d+) SRs", "crew load"))
    a.require(r"assigning it to a pothole crew of two to four people", "crew size")
    claims.append(led.base(
        "cin-pothole-audit-2023", id="cin-audit-requests-per-crew-2023",
        statement=f"Cincinnati's 2023 internal audit found that each pothole crew of two to four people may receive up to "
                  f"{crew} service requests a day, assigned on paper.",
        value=crew, unit="service requests per crew per day", period="2023", kind="policy",
        method="Read from the findings of Internal Audit's July 17, 2023 Pothole Repair Operations Audit.",
        confidence="provisional",
        caveats="An upper bound that depends on the volume and location of reports, not an average."))
    a.require(r"Currently, TROD relies upon citizens to report potholes", "reliance on reports")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

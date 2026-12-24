#!/usr/bin/env python3
"""Extract behavior for San Diego: derive claims from archived copies in sources/.

San Diego's figures come from five documents and one portal help page:
- The Pavement Management Plan (January 2024): the 2023 condition assessment (network PCI, the share
  of streets by condition band, PCI by street class and by Council District), the converted 2011 and
  2016 scores, the size of the network and the FY2024 paving allocations.
- The FY2026 Pavement Management Plan update (April 2026): FY2025 lane miles maintained and
  rehabilitated, in-house paving output and cost, FY2026 goals and funding, the PCI targets and the
  10-year funding scenarios, and the pothole response notes.
- The Independent Budget Analyst's review of the FY2025 update (IBA 25-16): the share of the network
  in each PCI category at the 2023 assessment, and the PCI of streets in communities with equity needs.
- The City Auditor's street maintenance audit (OCA-24-07): the deferred maintenance backlog,
  unimproved streets and alleys, and how much of its funding and mileage goals the program met.
- The City Auditor's pothole repair re-review (OCA-24-11): FY2023 pothole requests, potholes filled
  a year, the pothole budget, liability payouts, the crew goal and patch truck availability.
- The Get It Done data tips page: total reports since launch, all request types.

The two open data dataset pages (pavement condition assessments, pothole repair requests) describe
files that were not archived; they hold no aggregate figure and are used in prose only. Each archive
must still name San Diego, so a misfiled document stops the run.

Run with: python3 -I scripts/extract_san_diego.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "san-diego"
PMP = "sd-pmp-report-2024"
UPD = "sd-pmp-fy2026"
IBA = "sd-iba-pmp-fy2025-review"
AUD = "sd-auditor-street-maintenance-2024"
REV = "sd-auditor-pothole-rereview-2024"
PMP_DOC = "the City of San Diego Transportation Department's Pavement Management Plan (January 2024)"
UPD_DOC = "the City of San Diego Transportation Department's Pavement Management Plan FY2026 Update (April 2026)"
IBA_DOC = "the Independent Budget Analyst's Review of the FY 2025 Pavement Management Plan Update (IBA Report 25-16, May 15, 2025)"
AUD_DOC = "the City Auditor's Performance Audit of the City's Street Maintenance Program (OCA-24-07, February 2024)"
REV_DOC = ("the City Auditor's 2024 High Risk Re-Review: Performance Audit of the City's Pothole Repair Operations "
           "(OCA-24-11, April 2024)")
USD_M = "million USD"
USD_B = "billion USD"
SURVEY = ("Collected from February to August 2023 with an automated ARAN vehicle using Laser Crack Measuring System "
          "3D scanning, driven along every street managed by the Transportation Department: one lane for alleys, local "
          "and residential streets, and the outermost lane in each direction for prime, major and collector streets. "
          "Each segment's PCI follows ASTM D6433 (distress only, no roughness); network figures are weighted by street "
          "area, include paved unimproved streets and exclude unpaved ones.")
SCALE = ("0 (failed) to 100 (best), in seven categories: Good 85-100, Satisfactory 70-84, Fair 55-69, Poor 40-54, Very "
         "Poor 25-39, Serious 10-24, Failed below 10")


def pci(year, method=SURVEY, share="not stated"):
    return {"name": "Pavement Condition Index (PCI), ASTM D6433", "scale": SCALE, "survey_year": year,
            "network_share_surveyed": share, "survey_method": method}


def names_san_diego(arc, what):
    if "san diego" not in arc.flat.lower():
        raise ExtractError(f"{what} does not name San Diego")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    def add(src, **kw):
        kw.setdefault("confidence", "provisional")
        claims.append(led.base(src, **kw))

    # ---- Pavement Management Plan, January 2024 ------------------------------------------------
    p = led.arc(PMP)
    names_san_diego(p, "pavement management plan")
    p.require(r"City of San Diego Transportation Department Pavement Management Plan", "plan title")
    p.require(r"every street managed by the Transportation Department", "survey coverage")
    p.require(r"Beginning in February 2023, pavement condition data was collected", "survey start")
    p.require(r"based on ASTM \(formerly American Society for Testing and Materials\) D6433", "ASTM standard")
    p.require(r"excluded unpaved unimproved streets, and are weighted based on street area", "weighting")
    net = num(p.get(r"The City.s overall network PCI score was (\d+) at the time of the survey", "2023 network PCI"))
    if net != num(p.get(r"weighted average PCI of (\d+)", "weighted average PCI")):
        raise ExtractError("the two statements of the 2023 network PCI differ")
    add(PMP, id="sd-network-pci-2023",
        statement=f"San Diego's 2023 pavement condition assessment gave its street network an area-weighted average PCI of {net}, "
                  "in the Fair category.",
        value=net, unit="PCI (0-100)", period="2023", kind="measured_condition",
        method=f"Read from the executive summary and section 2.2.1 of {PMP_DOC}, which agree.",
        caveats="A network average weighted by street area; it hides the spread of segment scores shown in the condition "
                "bands. The survey is the baseline for the plan and its updates until a new assessment is funded.",
        condition_index=pci(2023))
    p11, p16 = (num(x) for x in p.groups(r"in 2011 the City.s overall PCI was (\d+) and in 2016 it had increased to (\d+)",
                                          "converted 2011 and 2016 PCI"))
    p.require(r"covered over 97% of the street network", "2011 and 2016 coverage")
    p.require(r"was converted to PCI by taking the recorded PCI scores at face value", "conversion method")
    old = ("Semi-automated surveys by a vehicle with video equipment and a laser profiler (Mission Geographic in 2011, "
           "Cartegraph in 2016). They reported an Overall Condition Index (60 percent PCI, 40 percent ride index); the plan "
           "converted them by taking the PCI component at face value.")
    for year, value in (("2011", p11), ("2016", p16)):
        add(PMP, id=f"sd-network-pci-{year}",
            statement=f"San Diego's Pavement Management Plan restates its {year} street condition survey as a network PCI of {value}.",
            value=value, unit="PCI (0-100)", period=year, kind="measured_condition",
            method=f"Read from section 2.2 of {PMP_DOC} (historic PCI data).",
            caveats="Converted from the Overall Condition Index the city then used, so it rests on a different survey method "
                    "from the 2023 figure; the plan treats the scores as comparable, but the conversion is the city's own.",
            condition_index=pci(int(year), method=old, share=97))
    poor, good = (num(x) for x in p.groups(
        r"nearly (\d+)% of the City's street network has a PCI of 54 \(Poor\) or lower while only (\d+)% has a PCI of 85",
        "poor-or-worse and good shares"))
    add(PMP, id="sd-share-poor-or-worse-2023",
        statement=f"Nearly {poor} percent of San Diego's street network had a PCI of 54 or lower (Poor or worse) in the 2023 "
                  "assessment.",
        value=poor, unit="percent of the street network", period="2023", kind="measured_condition",
        method=f"Read from section 2.2.1 of {PMP_DOC}.",
        caveats="Shares are weighted by street area. The plan says nearly, and the IBA's rounded bands sum to 31 percent.",
        condition_index=pci(2023))
    classes = dict(zip(("prime", "major", "collector", "local", "residential", "alley"), (num(x) for x in p.groups(
        r"Prime (\d+) Major (\d+) Collector (\d+) Local (\d+) Residential (\d+) Alley (\d+)", "Table 2-1 PCI by class"))))
    for key, value in classes.items():
        label = {"alley": "alleys"}.get(key, f"{key} streets")
        add(PMP, id=f"sd-pci-{key}-2023",
            statement=f"San Diego's {label} had an average PCI of {value} in the 2023 assessment.",
            value=value, unit="PCI (0-100)", period="2023", kind="measured_condition",
            method=f"Read from Table 2-1 (PCI scores by street classification) of {PMP_DOC}.",
            caveats="Street classes differ in width, traffic and loading, so the class averages describe the network's "
                    "make-up, not a ranking of how well each class is kept.",
            condition_index=pci(2023))
    lo, hi = (num(x) for x in p.groups(r"ranged from a PCI of (\d+) \(CD 2\) to (\d+) \(CD 5\)", "district range"))
    for key, value, cd in (("lowest", lo, 2), ("highest", hi, 5)):
        add(PMP, id=f"sd-district-pci-{key}-2023",
            statement=f"In the 2023 assessment the {key} Council District average PCI in San Diego was {value}, in District {cd}.",
            value=value, unit="PCI (0-100)", period="2023", kind="measured_condition",
            method=f"Read from section 2.2 of {PMP_DOC} (average area-weighted PCI by Council District).",
            caveats="All nine districts fell in the Fair category, which the plan reads as no significant disparity.",
            condition_index=pci(2023))
    lanes = num(p.get(r"The ([\d,]+) lane miles of roadway in the City", "network lane miles"))
    add(PMP, id="sd-network-lane-miles",
        statement=f"San Diego's Pavement Management Plan counts {lanes:,} lane miles of roadway in the city's network, as of 2024.",
        value=lanes, unit="lane miles", period="2024", kind="policy",
        method=f"Read from the street network appendix of {PMP_DOC}; elsewhere it says over 6,600 lane miles of streets and alleys.",
        caveats="The network the Transportation Department manages; the street maintenance audit describes the same network "
                "as about 3,000 miles of streets (centreline, not lane miles).")
    m24, r24 = (float(x) for x in p.groups(r"allocated \$([\d.]+)M and \$([\d.]+)M for roadway maintenance and rehabilitation",
                                            "FY2024 allocations"))
    p.require(r"In FY 2024, the City allocated", "FY2024 allocation year")
    for key, label, value in (("maintenance", "maintenance", m24), ("rehabilitation", "rehabilitation", r24)):
        add(PMP, id=f"sd-{key}-allocation-fy2024",
            statement=f"San Diego allocated {value} million dollars for roadway {label} in fiscal year 2024.",
            value=value, unit=USD_M, period="FY2024", kind="spending",
            method=f"Read from the Council District pages of {PMP_DOC}.",
            caveats="An allocation, not money spent; the street maintenance audit found the program spent 79 percent of its "
                    "allocations over six years.")

    # ---- FY2026 update, April 2026 --------------------------------------------------------------
    u = led.arc(UPD)
    names_san_diego(u, "FY2026 plan update")
    u.require(r"Pavement Management Plan Annual Update Fiscal Year 2026 \(FY26\) April 2026", "update title")
    tot, mnt, reh = (num(x) for x in u.groups(
        r"with (\d+) lane miles of pavement maintenance and rehabilitation completed \((\d+) lane miles of maintenance and "
        r"(\d+) lane miles of rehabilitation\)", "FY2025 lane miles"))
    if mnt + reh != tot:
        raise ExtractError("FY2025 maintenance and rehabilitation do not add to the total")
    u.require(r"year.s initial goal of 300 lane miles of maintenance", "maintenance goal")
    u.require(r"year.s initial goal of 125 lane miles", "rehabilitation goal")
    for key, label, value, note in (
            ("total", "pavement maintenance and rehabilitation", tot, "The update calls it the fourth highest mileage of the last decade."),
            ("maintenance", "pavement maintenance (surface seals)", mnt, "Against an initial goal of 300 lane miles."),
            ("rehabilitation", "pavement rehabilitation (overlay or reconstruction)", reh, "Against an initial goal of 125 lane miles.")):
        add(UPD, id=f"sd-{key}-lane-miles-fy2025",
            statement=f"San Diego completed {value} lane miles of {label} in fiscal year 2025.",
            value=value, unit="lane miles", period="FY2025", kind="program_output",
            method=f"Read from section 2.1 of {UPD_DOC}; maintenance and rehabilitation add to the total.",
            caveats="Lane miles treated measure work done, not the condition of the network. " + note)
    ih = num(u.get(r"completed approximately (\d+) lane miles of curb-to-curb", "in-house lane miles"))
    add(UPD, id="sd-inhouse-rehab-lane-miles-fy2025",
        statement=f"San Diego's in-house paving teams completed about {ih} lane miles of rehabilitation in fiscal year 2025, "
                  "their first full year.",
        value=ih, unit="lane miles", period="FY2025", kind="program_output",
        method=f"Read from section 2.2 of {UPD_DOC}.",
        caveats="Part of the rehabilitation total, against a goal of 20 lane miles. The IBA noted that only two of three "
                "budgeted mill and pave teams ran for the whole year because of a hiring freeze.")
    c_in, c_out = (float(x) for x in u.groups(
        r"approximately \$([\d.]+) million per mile, compared to approximately \$([\d.]+) million per mile", "cost per lane mile"))
    for key, who, value in (("inhouse", "in-house paving teams", c_in), ("contractor", "contractor-delivered overlay projects", c_out)):
        add(UPD, id=f"sd-{key}-cost-per-lane-mile-fy2025",
            statement=f"San Diego reports an average cost of about {value} million dollars per lane mile for {who} in fiscal year 2025.",
            value=value, unit="million USD per lane mile", period="FY2025", kind="spending",
            method=f"Read from section 2.2 of {UPD_DOC}.",
            caveats="Reported averages; the update does not show how costs were counted, and the IBA had asked for a like-for-like "
                    "comparison including CIP reimbursement rates.")
    g_m = num(u.get(r"FY26 goals include the completion of (\d+) lane", "FY2026 maintenance goal"))
    g_r, g_i, goal = (num(x) for x in u.groups(
        r"miles of pavement maintenance and (\d+) lane miles of pavement rehabilitation via contractors, and (\d+) lane miles "
        r"completed via the City in-?\s*house crews for a total target of (\d+) lane miles", "FY2026 goal parts"))
    if g_m + g_r + g_i != goal:
        raise ExtractError("FY2026 goal parts do not add to the total")
    add(UPD, id="sd-lane-mile-goal-fy2026",
        statement=f"San Diego's paving goal for fiscal year 2026 is {goal} lane miles: {g_m} of maintenance, {g_r} of contracted "
                  f"rehabilitation and {g_i} by in-house crews.",
        value=goal, unit="lane miles", period="FY2026", kind="policy",
        method=f"Read from section 3.1 of {UPD_DOC}.",
        caveats="A target set to the adopted budget, well below the 816 lane miles the original plan scheduled for that year.")
    target = num(u.get(r"shifted to a more financially attainable goal of maintaining an average PCI of (\d+)", "PCI 65 goal"))
    orig = num(u.get(r"maintain an average\s+citywide Pavement Condition Index \(PCI\) of (\d+)", "original PCI goal"))
    add(UPD, id="sd-pci-goal-current",
        statement=f"San Diego's current pavement goal, set in the FY2025 update and kept in the FY2026 update, is to maintain an "
                  f"average network PCI of {target}.",
        value=target, unit="PCI (0-100)", period="FY2026", kind="policy",
        method=f"Read from section 4.1 of {UPD_DOC}.",
        caveats="A goal, not a measurement. The update projects the network to slip below it at current funding.")
    add(UPD, id="sd-pci-goal-original",
        statement=f"San Diego's original 2024 Pavement Management Plan aimed for an average citywide PCI of {orig}.",
        value=orig, unit="PCI (0-100)", period="2024", kind="policy",
        method=f"Read from the introduction of {UPD_DOC}.",
        caveats="Replaced by the lower goal because of funding shortfalls; a goal, not a measurement.")
    fm, fr, ft = (num(x) for x in u.groups(
        r"allocated \$(\d+) million for pavement maintenance and \$(\d+) million for rehabilitation, a total of \$(\d+) million",
        "FY2026 funding"))
    if fm + fr != ft:
        raise ExtractError("FY2026 funding parts do not add up")
    for key, label, value in (("total", "pavement maintenance and rehabilitation", ft), ("maintenance", "pavement maintenance", fm),
                              ("rehabilitation", "pavement rehabilitation", fr)):
        add(UPD, id=f"sd-paving-funding-{key}-fy2026",
            statement=f"San Diego allocated {value} million dollars for {label} in fiscal year 2026.",
            value=value, unit=USD_M, period="FY2026", kind="spending",
            method=f"Read from section 4.1 of {UPD_DOC}; maintenance and rehabilitation add to the total.",
            caveats="An allocation, not money spent.")
    need = num(u.get(r"annual funding level required was approximately \$(\d+) million", "annual need"))
    share26 = num(u.get(r"represents (\d+)% of the annual amount", "FY2026 share of need"))
    share25 = num(u.get(r"FY25: The City allocated only (\d+)% of the funding needed", "FY2025 share of need"))
    add(UPD, id="sd-annual-need-pci70-fy2026",
        statement=f"San Diego's 2024 plan put the annual funding needed in fiscal year 2026, to reach a PCI of 70, at about "
                  f"{need} million dollars.",
        value=need, unit=USD_M, period="FY2026", kind="spending",
        method=f"Read from section 4.1 of {UPD_DOC}.",
        caveats="Funding needed under the original plan's model, in 2024 dollars; not money spent.")
    for key, value, fy in (("fy2026", share26, "FY2026"), ("fy2025", share25, "FY2025")):
        add(UPD, id=f"sd-funding-share-of-need-{key}",
            statement=f"San Diego's {fy} paving funding was {value} percent of what the original plan called for.",
            value=value, unit="percent of needed dollars", period=fy, kind="spending",
            method=f"Read from section 4 of {UPD_DOC}.",
            caveats="Measured against the original plan's route to a PCI of 70 in ten years.")
    n65, g65 = (float(x) for x in u.groups(r"the 10-year financial need is \$([\d.]+)B, with a\s+funding gap of \$([\d.]+)B",
                                            "PCI 65 scenario"))
    n70, g70 = (float(x) for x in u.groups(r"financial need is \$([\d.]+)B, with a funding gap of \$([\d.]+)B to reach a PCI\s+of 70",
                                            "PCI 70 scenario"))
    known = float(u.get(r"10-year Funding \$([\d.]+)B", "known funding"))
    scen = "A planning scenario for FY2027 to FY2036, in 2026 dollars, to be revised as funding is identified."
    add(UPD, id="sd-known-funding-10yr-fy2027-2036",
        statement=f"San Diego's known funding sources are expected to provide about {known} billion dollars for paving over the "
                  "ten years from FY2027 to FY2036.",
        value=known, unit=USD_B, period="FY2027-FY2036", kind="spending",
        method=f"Read from Tables 4-1 to 4-3 of {UPD_DOC}.",
        caveats=scen + " The update projects this funding would let the network PCI fall to 52 (Poor) by FY2036.")
    for key, n, g, goal_s in (("pci65", n65, g65, "maintain a PCI of 65"), ("pci70", n70, g70, "reach a PCI of 70")):
        add(UPD, id=f"sd-need-10yr-{key}",
            statement=f"San Diego estimates it needs {n} billion dollars over FY2027 to FY2036 to {goal_s}.",
            value=n, unit=USD_B, period="FY2027-FY2036", kind="spending",
            method=f"Read from section 4 of {UPD_DOC}.", caveats=scen + " Needed, not funded.")
        add(UPD, id=f"sd-gap-10yr-{key}",
            statement=f"San Diego's ten-year paving funding gap to {goal_s} is {g} billion dollars over FY2027 to FY2036.",
            value=g, unit=USD_B, period="FY2027-FY2036", kind="backlog",
            method=f"Read from section 4 of {UPD_DOC}.",
            caveats=scen + " The gap is the need minus known funding; it is not a survey of the pavement.")
    eq_goal = num(u.get(r"goal of allocating at least (\d+)% of annual paving work", "equity goal"))
    eq_sel = num(u.get(r"In FY25, (\d+)% of streets were selected within communities", "equity selection"))
    add(UPD, id="sd-equity-paving-goal",
        statement=f"San Diego aims to select at least {eq_goal} percent of streets for paving within communities with equity needs, "
                  "a goal set in fiscal year 2025.",
        value=eq_goal, unit="percent of streets selected", period="FY2025-FY2026", kind="policy",
        method=f"Read from sections 2.3 and 3.3 of {UPD_DOC}.",
        caveats="The IBA reports that about 43 percent of the street network lies in these communities. The metric covers slurry "
                "seal and overlay selection only.")
    add(UPD, id="sd-equity-streets-selected-fy2025",
        statement=f"In fiscal year 2025, {eq_sel} percent of the streets San Diego selected for FY2026 paving were in communities "
                  "with equity needs.",
        value=eq_sel, unit="percent of streets selected", period="FY2025", kind="program_output",
        method=f"Read from section 2.3 of {UPD_DOC}.",
        caveats="A share of streets selected, not of lane miles paved or dollars spent.")
    resp = num(u.get(r"responds to (\d+)% of Get It Done \(GID\) pothole reports", "pothole response policy"))
    add(UPD, id="sd-pothole-reports-responded",
        statement=f"San Diego's Transportation Department says it responds to {resp} percent of Get It Done pothole reports, as of 2026.",
        value=resp, unit="percent of pothole reports", period="2026", kind="policy",
        method=f"Read from section 3.3 of {UPD_DOC}.",
        caveats="A statement of practice, not a measured completion rate or a repair time; no response time is given.")
    pro = num(u.get(r"approximately (\d+)% of pothole repairs were proactively generated", "proactive share"))
    add(UPD, id="sd-pothole-repairs-proactive-oct-2025",
        statement=f"During October 2025 dry-weather operations, about {pro} percent of San Diego's pothole repairs were found by "
                  "in-house crews rather than reported.",
        value=pro, unit="percent of pothole repairs", period="October 2025", kind="program_output",
        method=f"Read from section 3.3 of {UPD_DOC}.",
        caveats="One month, chosen by the city as a period of reduced backlog; not a yearly figure.")
    cwen = num(u.get(r"approximately (\d+)% of completed pothole service notifications", "completed notifications share"))
    add(UPD, id="sd-pothole-completions-equity-q1-fy2026",
        statement=f"From July through September 2025, about {cwen} percent of San Diego's completed pothole service notifications "
                  "were in communities with equity needs.",
        value=cwen, unit="percent of completed pothole notifications", period="July-September 2025", kind="program_output",
        method=f"Read from section 3.3 of {UPD_DOC}.",
        caveats="A share of completed work over one quarter; it reflects where requests and proactive repairs occurred.")
    cyc = u.get(r"typically conducted on a (four|\d+)-year cycle", "assessment cycle")
    cyc_n = {"four": 4}.get(cyc) or num(cyc)
    u.require(r"requested funding in the FY27 budget process for a new assessment", "FY27 assessment request")
    add(UPD, id="sd-assessment-cycle-years",
        statement=f"San Diego's pavement plan says condition assessments are typically run on a {cyc_n}-year cycle, as of 2026.",
        value=cyc_n, unit="years", period="2026", kind="policy",
        method=f"Read from section 1.4 of {UPD_DOC} (the text says four).",
        caveats="The city surveyed in 2016 and 2023, not every four years; a new assessment has been requested for FY2027.")
    unimp = u.get(r"requesting funding to improve (two|\d+) unimproved streets per year", "unimproved streets goal")
    unimp_n = {"two": 2}.get(unimp) or num(unimp)
    add(UPD, id="sd-unimproved-streets-goal",
        statement=f"San Diego's goal is to request funding to improve {unimp_n} unimproved streets each year, as of fiscal year 2026.",
        value=unimp_n, unit="streets per year", period="FY2026", kind="policy",
        method=f"Read from section 3.4 of {UPD_DOC}.",
        caveats="A goal to request funding, not to build; no construction funding was allocated in FY2025.")

    # ---- IBA review of the FY2025 update -------------------------------------------------------
    b = led.arc(IBA)
    names_san_diego(b, "IBA review")
    b.require(r"IBA Report Number: 25-16", "report number")
    b.require(r"Category Good Satisfactory Fair Poor Very Poor Serious Failed PCI 100-85 84-70 69-55 54-40 39-25 24-10 <10",
              "category heads")
    bands = b.groups(r"Condition Assessment (\d+)% (\d+)% (\d+)% (\d+)% (\d+)% (\d+)% (\d+)%", "assessment bands")
    names = (("good", "Good", "85 to 100"), ("satisfactory", "Satisfactory", "70 to 84"), ("fair", "Fair", "55 to 69"),
             ("poor", "Poor", "40 to 54"), ("very-poor", "Very Poor", "25 to 39"), ("serious", "Serious", "10 to 24"),
             ("failed", "Failed", "below 10"))
    total = sum(num(x) for x in bands)
    if abs(total - 100) > 2:
        raise ExtractError(f"condition bands sum to {total}")
    for (key, label, rng), value in zip(names, (num(x) for x in bands)):
        add(IBA, id=f"sd-share-{key}-2023",
            statement=f"{value} percent of San Diego's street network was in the {label} category (PCI {rng}) at the 2023 "
                      "condition assessment.",
            value=value, unit="percent of the street network", period="2023", kind="measured_condition",
            method=f"Read from the Citywide Pavement Condition Index Changes table of {IBA_DOC} (condition assessment row).",
            caveats="Rounded shares supplied to the IBA by the Transportation Department; they sum to 100. The plan's own figure "
                    "gives one decimal for some bands (Serious 6.7 percent). The IBA's projected end-of-FY2025 row is a model "
                    "estimate and is not used.",
            condition_index=pci(2023))
    eqp = num(b.get(r"the PCI for roads in this category was (\d+) in the condition assessment", "equity communities PCI"))
    add(IBA, id="sd-pci-equity-communities-2023",
        statement=f"Streets in San Diego's communities with equity needs had an average PCI of {eqp} at the 2023 assessment, the "
                  "same as the city as a whole.",
        value=eqp, unit="PCI (0-100)", period="2023", kind="measured_condition",
        method=f"Read from {IBA_DOC}, which reports the Transportation Department's confirmation.",
        caveats="About 43 percent of the network lies in these communities, defined by the Climate Equity Index, CDBG "
                "eligibility or the Promise Zone.",
        condition_index=pci(2023))

    # ---- Street maintenance audit, February 2024 -----------------------------------------------
    a = led.arc(AUD)
    names_san_diego(a, "street maintenance audit")
    a.require(r"Performance Audit of the City.s Street Maintenance Program", "audit title")
    a.require(r"FEBRUARY 2024 \| OCA-24-07", "audit number")
    bl = float(a.get(r"backlog that is estimated at over \$([\d.]+) billion", "deferred maintenance backlog"))
    add(AUD, id="sd-deferred-maintenance-backlog-2024",
        statement=f"The City Auditor put San Diego's street deferred maintenance backlog at over {bl} billion dollars in 2024.",
        value=bl, unit=USD_B, period="2024", kind="backlog",
        method=f"Read from the report highlights of {AUD_DOC}.",
        caveats="A lower bound (over), matching the 2024 plan's ten-year funding gap to reach a PCI of 70; not a survey measure.")
    us, ua = (num(x) for x in a.groups(r"The City currently has (\d+) miles of unimproved streets and (\d+) miles of unimproved alleys",
                                        "unimproved mileage"))
    for key, label, value in (("streets", "unimproved streets", us), ("alleys", "unimproved alleys", ua)):
        add(AUD, id=f"sd-unimproved-{key}-miles-2024",
            statement=f"San Diego had {value} miles of {label}, never built to city standards, according to the City Auditor in 2024.",
            value=value, unit="miles", period="2024", kind="backlog",
            method=f"Read from finding 2 in the report highlights of {AUD_DOC}.",
            caveats="Unimproved streets need grading, drainage and utilities before paving, so they sit outside the regular "
                    "paving programme; unpaved ones are not in the condition survey.")
    spent = num(a.get(r"program only spent (\d+) percent of the funds", "share of funds spent"))
    add(AUD, id="sd-share-allocated-funds-spent",
        statement=f"Over the six years before the 2024 audit, San Diego's street maintenance program spent only {spent} percent of "
                  "the funds allocated to it.",
        value=spent, unit="percent of allocated dollars", period="six fiscal years to 2024", kind="spending",
        method=f"Read from finding 5 in the report highlights of {AUD_DOC}.",
        caveats="The audit ties this to limited capacity, not to a lack of need.")
    miles = num(a.get(r"the program only completed (\d+) percent or less of the street repair mileage goals", "mileage goal share"))
    add(AUD, id="sd-repair-mileage-goal-share-max",
        statement=f"In each of the five years before the 2024 audit, San Diego's street maintenance program completed {miles} "
                  "percent or less of its street repair mileage goals.",
        value=miles, unit="percent of mileage goals, at most", period="five fiscal years to 2024", kind="program_output",
        method=f"Read from finding 5 in the report highlights of {AUD_DOC}.",
        caveats="An upper bound across five years; the yearly shares are in the audit's body, not extracted here. The FY2026 "
                "update reports that FY2025 surpassed its goals.")
    asmt = num(a.get(r"requested \$([\d,]+) for a condition assessment in FY2020", "assessment request"))
    a.require(r"but it was\s+not provided until FY2023", "assessment funding delay")
    add(AUD, id="sd-condition-assessment-request-fy2020",
        statement=f"San Diego's Transportation Department requested {asmt:,} dollars for a pavement condition assessment in "
                  "FY2020, which was not funded until FY2023.",
        value=asmt, unit="USD", period="FY2020", kind="spending",
        method=f"Read from finding 3 in the report highlights of {AUD_DOC}.",
        caveats="A budget request, not the assessment's final cost. The audit found that the city went more than seven years "
                "without an assessment.")

    # ---- Pothole repair re-review, April 2024 --------------------------------------------------
    r = led.arc(REV)
    names_san_diego(r, "pothole re-review")
    r.require(r"Performance Audit of the City.s Pothole Repair Operations", "re-review title")
    r.require(r"APRIL 2024 \| OCA-24-11", "re-review number")
    req = num(r.get(r"individuals submitted over ([\d,]+) Get It Done requests for pothole repairs", "FY2023 requests"))
    r.require(r"In fiscal year \(FY\) 2023, individuals submitted over", "FY2023 request year")
    add(REV, id="sd-pothole-requests-fy2023",
        statement=f"Residents submitted over {req:,} Get It Done requests for pothole repairs in San Diego in fiscal year 2023.",
        value=req, unit="requests", period="FY2023", kind="reported_demand",
        method=f"Read from the background section of {REV_DOC}.",
        caveats="Counts of requests measure how much residents report, which depends on app use, trust and who lives where; "
                "they do not measure road condition. FY2023 had unusually heavy winter rain. Duplicate requests are not said "
                "to be removed.")
    lo_f, hi_f = r.groups(r"filling an average of ([\d,]+).([\d,]+) potholes annually", "potholes filled a year")
    filled = f"{lo_f}-{hi_f}"
    add(REV, id="sd-potholes-filled-per-year",
        statement=f"San Diego's Transportation Department has reported filling an average of {filled} potholes a year, as cited "
                  "in the 2024 re-review.",
        value=filled, unit="potholes a year", period="as reported by 2024", kind="program_output",
        method=f"Read from the background section of {REV_DOC}.",
        caveats="A range the department reported, not an audited count; the re-review found that crews did not consistently "
                "record proactively repaired potholes, so reports leave some repairs out.")
    bud = float(r.get(r"program.s \$([\d.]+) million budget", "pothole budget"))
    add(REV, id="sd-pothole-program-budget",
        statement=f"San Diego's pothole repair program had a budget of {bud} million dollars at the time of the 2024 re-review.",
        value=bud, unit=USD_M, period="as of 2024", kind="spending",
        method=f"Read from the report highlights of {REV_DOC}.",
        caveats="The fiscal year is not stated; the re-review's cost analysis used FY2023 expenditures.")
    pay = num(r.get(r"vehicles caused by potholes or road defects .{0,120}?totaled approximately \$(\d+) million", "liability payouts"))
    add(REV, id="sd-pothole-liability-payouts-since-2018",
        statement=f"San Diego's public liability payouts for injuries or vehicle damage from potholes or road defects totaled about "
                  f"{pay} million dollars from 2018 to the 2024 re-review.",
        value=pay, unit=USD_M, period="2018 to 2024", kind="spending",
        method=f"Read from the background section of {REV_DOC}.",
        caveats="Road defects include deteriorated or missing asphalt, sunken trenches and gaps at the curb, not potholes alone.")
    crew = num(r.get(r"internal crew goal to respond to (\d+) pothole requests per workday", "crew goal"))
    add(REV, id="sd-pothole-crew-goal-per-workday",
        statement=f"San Diego's internal goal is for each pothole crew to respond to {crew} pothole requests per workday, as of 2024.",
        value=crew, unit="requests per crew per workday", period="2024", kind="policy",
        method=f"Read from Topic 3 of {REV_DOC}.",
        caveats="The re-review found the department does not formally monitor the number actually responded to.")
    avail, days = (num(x) for x in r.groups(r"all nine patch trucks available for only (\d+) out of (\d+)\s+workdays",
                                            "patch truck availability"))
    add(REV, id="sd-patch-trucks-all-available-workdays",
        statement=f"The City Auditor found that all nine of San Diego's patch trucks were available on only {avail} of {days} "
                  "workdays in a fiscal year.",
        value=avail, unit=f"workdays of {days}", period="15-month test period to 2024", kind="program_output",
        method=f"Read from Topic 1 of {REV_DOC}, based on fleet maintenance records.",
        caveats="When a truck is out, its crew assists others rather than repairing potholes on its own. The audit estimated a "
                "backup truck would let crews respond to 11 percent more requests.")

    # ---- Get It Done data tips -------------------------------------------------------------------
    t = led.arc("sd-gid-tips")
    names_san_diego(t, "Get It Done tips page")
    mil, since = t.groups(r"received and processed more than (\d+) million reports since it launched in (\d+)", "total reports")
    add("sd-gid-tips", id="sd-gid-reports-since-launch",
        statement=f"San Diego's Get It Done program has received and processed more than {mil} million reports (service requests) of all types since it "
                  f"launched in {since}, as of the 2026 retrieval.",
        value=num(mil), unit="million reports", period=f"{since}-2026", kind="reported_demand",
        method="Read from the City of San Diego open data portal article Tips for working with Get It Done data.",
        caveats="All report types (over a thousand), not potholes alone. The page warns that reports are not a comprehensive "
                "list of problems, that some areas under- or over-report, and that a closed report does not mean work was "
                "done. Counts of reports do not measure road condition.")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

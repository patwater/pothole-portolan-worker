#!/usr/bin/env python3
"""Extract behavior for Albuquerque: derive claims from archived copies in sources/.

Seven archived records carry numbers, and most of the condition evidence is old.
- The Department of Municipal Development's June 2008 briefing to the city's 21st Century Transportation Task
  Force gives the quarter-cent street programme's promise and funding, lane miles rehabilitated and maintained
  since 2000 (the treatments sum to the total), lane miles in each rating group on the Surface Defect Index and
  the maintenance need by group (which sum to the stated total within rounding).
- The 2004 Albuquerque Progress Report's street conditions indicator gives lane miles by condition for arterial
  and residential streets in the 1996 and 1999 ratings and a 2004 estimate; the 1999 actual rows are used.
- The New Mexico section of the American Society of Civil Engineers' 2012 report card cites a 2011 Albuquerque
  roads survey and the lane miles in poor and very poor condition with their mill-and-inlay cost; secondhand.
- The 2025 street bond question and the 2025 capital request summary give the bond total, its major paving
  rehabilitation line (in both documents) and the streets division's 2025 request.
- The Mayor's 2024 Year in Review gives potholes repaired.
- The 311 performance reports page gives November 2026 calls by department.

Not written: the Office of Internal Audit's asset management audit (23-101) is about capital asset accounting,
and its FY2025 annual report lists audits with no street figures; the Municipal Development home page, its FAQ
and the street repair request page describe how to report potholes and give no repair target.

Run with: python3 -I scripts/extract_albuquerque.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "albuquerque"
DMD08 = "abq-dmd-street-maintenance-2008"
PR04 = "abq-progress-report-streets-2004"
ASCE = "abq-asce-nm-roads"
BONDS = "abq-street-bonds-2025"
CIP = "abq-cip-request-summary-2025"
YIR = "abq-mayor-year-in-review-2024"
P311 = "abq-311-performance-reports"

SDI = "Surface Defect Index (the department's rating, 1999-2007)"
OLD = "A 2008 department briefing; its ratings span 1999 to 2007 and are far older than this dossier."


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- DMD briefing, June 2008 ----
    d = led.arc(DMD08)
    d.require(r"Presentation to 21st Century Taskforce June 11, 2008", "date")
    prog = num(d.get(r"TOTAL PROGRAM IS \$(\d+) MILLION", "program total"))
    maint, rehab = (num(x) for x in d.groups(r"Implement \$(\d+) million per year on Street Maintenance.*?Implement "
                                             r"\$(\d+) million per year on Street Rehabilitation", "promise"))
    claims.append(led.base(
        DMD08, id="abq-street-program-annual-2008",
        statement=f"The Department of Municipal Development's 2008 briefing put Albuquerque's street maintenance "
                  f"and rehabilitation programme at ${prog} million a year, mostly from a quarter-cent tax, which had "
                  f"promised ${maint} million a year for maintenance and ${rehab} million a year for rehabilitation.",
        value=prog, unit="million USD per year", period="as of June 2008", kind="spending",
        method="Read from the 'What is the FUNDING' slide (total programme) and the 'What was PROMISED' slide; the "
               "funding chart adds general obligation bonds to the two quarter-cent amounts.",
        confidence="provisional", caveats=OLD + " A programme size from slides, not audited spending."))
    miles, mi, hr, sl, mc, inv = (num(x) for x in d.groups(
        r"Total Lane Miles Maintained = (\d+) (\d+) Mill & Inlay, (\d+) Heater Repave, (\d+) Slurry, (\d+) Micro "
        r"Total Investment \(00-07\)=\$(\d+) mil", "lane miles maintained"))
    if mi + hr + sl + mc != miles:
        raise ExtractError(f"treatments {mi}+{hr}+{sl}+{mc} != {miles}")
    rehab_txt = num(d.get(r"the City has used the funding to rehabilitate (\d+) lane miles", "rehab text"))
    claims.append(led.base(
        DMD08, id="abq-lane-miles-maintained-2000-2007",
        statement=f"Albuquerque maintained or rehabilitated {miles:,} lane miles of streets from 2000 to 2007 under its "
                  f"quarter-cent programme ({mi} mill and inlay, {hr} heater repave, {sl} slurry seal, {mc} micro seal), "
                  "according to the department's 2008 briefing.",
        value=miles, unit="lane miles treated", period="2000-2007", kind="program_output",
        method=f"Read from the 'Roadway Lanes Maintained' slide; the four treatments sum to the total. An earlier slide "
               f"gives {rehab_txt:,} lane miles rehabilitated since 2000.",
        confidence="provisional", caveats=OLD + " Includes surface seals as well as rehabilitation."))
    claims.append(led.base(
        DMD08, id="abq-street-investment-2000-2007",
        statement=f"The department's 2008 briefing gives a total investment of ${inv} million in street maintenance and "
                  "rehabilitation from 2000 to 2007.",
        value=inv, unit="million USD", period="2000-2007", kind="spending",
        method="Read from the 'Roadway Lanes Maintained' slide ('Total Investment (00-07)').",
        confidence="provisional", caveats=OLD + " Not adjusted for inflation; no breakdown by year."))
    poor_lm, tot_lm = (num(x) for x in d.groups(r"will need a rehabilitation in the next two to three years \((\d+) out "
                                                r"of (\d+) lane miles\)", "poor lane miles"))
    groups = [num(x) for x in d.groups(
        r"New and \"excellent\" rated roadways = (\d+) lane miles.*?\"Good\" rated roadways = (\d+) lane miles.*?"
        r"\"Fair\" rated roadways = (\d+) lane miles.*?\"Poor\" and \"Very Poor\" rated roadways = (\d+) lane miles",
        "groups")]
    if groups[3] != poor_lm or abs(sum(groups) - tot_lm) > 5:
        raise ExtractError(f"rating groups {groups} do not match {poor_lm} of {tot_lm}")
    claims.append(led.base(
        DMD08, id="abq-poor-lane-miles-2008",
        statement=f"The department's 2008 briefing counted {poor_lm} of Albuquerque's {tot_lm:,} lane miles rated poor or "
                  "very poor, all needing rehabilitation within two to three years.",
        value=poor_lm, unit="lane miles rated poor or very poor", period="2008 briefing (ratings 1999-2007)",
        kind="measured_condition",
        condition_index=dict(name=SDI, scale="five ratings: excellent, good, fair, poor, very poor; numeric ranges not "
                                             "stated", survey_year="not stated (ratings 1999-2007)",
                             network_share_surveyed="not stated", survey_method="not stated"),
        method=f"Read from the 'Pavement Maintenance Plan' slides; the four rating groups ({', '.join(map(str, groups))} "
               f"lane miles) sum to about the {tot_lm:,} total.",
        confidence="provisional",
        caveats=OLD + " The briefing does not say when each street was rated or how the index is computed; a chart "
                      "footnote says ratings are based on the Surface Defect Index from 1999 to 2007."))
    need = num(d.get(r"Total Maintenance need \$(\d+) Million", "need"))
    parts = [float(x) for x in d.groups(r"maintenance cycle needed \$([\d.]+) Million.*?rehabilitation cycle needed "
                                        r"\$([\d.]+) Million.*?rehabilitation cycle needed \$([\d.]+) Million", "parts")]
    if abs(sum(parts) - need) > 1:
        raise ExtractError(f"need parts {parts} do not sum to {need}")
    claims.append(led.base(
        DMD08, id="abq-maintenance-need-2008",
        statement=f"The department's 2008 briefing put the total maintenance and rehabilitation need for Albuquerque's "
                  f"streets at ${need} million.",
        value=need, unit="million USD", period="as of June 2008", kind="backlog",
        method=f"Read from the 'Pavement Maintenance Plan Summary' slide; the good, fair and poor groups' needs "
               f"(${parts[0]}, ${parts[1]} and ${parts[2]} million) sum to the total within rounding.",
        confidence="provisional", caveats=OLD + " A planning estimate; the dollar year is not stated."))

    # ---- 2004 Progress Report, 1999 ratings ----
    p = led.arc(PR04)
    p.require(r"Indicator: Street Conditions", "indicator")
    poor = [int(x) for x in p.groups(r"Poor (\d+)--[\d.]+% (\d+)--[\d.]+% (\d+)--[\d.]+% (\d+)--[\d.]+% (\d+)--[\d.]+% "
                                     r"(\d+)--[\d.]+%", "poor row")]
    vpoor = [int(x) for x in p.groups(r"Very Poor (\d+)--[\d.]+% (\d+)--[\d.]+% (\d+)--[\d.]+% (\d+)--[\d.]+% "
                                      r"(\d+)--[\d.]+% (\d+)--[\d.]+%", "very poor row")]
    rows = {}
    for band in ("Excellent", "Good", "Fair"):
        rows[band] = [int(x) for x in p.groups(rf"{band} (\d+)--[\d.]+% (\d+)--[\d.]+% (\d+)--[\d.]+% (\d+)--[\d.]+% "
                                               r"(\d+)--[\d.]+% (\d+)--[\d.]+%", band)]
    rows["Poor"], rows["Very Poor"] = poor, vpoor
    # Column order: arterial 1996, 1999, 2004 est.; residential 1996, 1999, 2004 est.
    for cls, col in (("arterial", 1), ("residential", 4)):
        total = sum(r[col] for r in rows.values())
        bad = rows["Poor"][col] + rows["Very Poor"][col]
        share = round(bad / total * 100, 1)
        claims.append(led.base(
            PR04, id=f"abq-{cls}-poor-share-1999",
            statement=f"In Albuquerque's 1999 street ratings, {share} percent of {cls} lane miles ({bad:,} of {total:,}) "
                      "were rated poor or very poor, according to the 2004 Albuquerque Progress Report.",
            value=share, unit=f"percent of {cls} lane miles", period=1999, kind="measured_condition",
            condition_index=dict(name="Street condition ratings (excellent, good, fair, poor, very poor), described as "
                                      "a standard measurement system used by many governments",
                                 scale="five ratings; numeric ranges not stated", survey_year=1999,
                                 network_share_surveyed="not stated", survey_method="not stated"),
            method=f"Computed from the 1999 column for {cls} streets in the indicator's table of lane miles by rating: "
                   f"poor ({rows['Poor'][col]}) plus very poor ({rows['Very Poor'][col]}) over the five ratings' total.",
            confidence="provisional",
            caveats="Old ratings. The same report says streets had not been rated since 1999 and gives 2004 figures "
                    "only as estimates from the 1999 ratings plus completed work, which are not used here."))

    # ---- ASCE New Mexico report card ----
    a = led.arc(ASCE)
    a.require(r"Report Card 2012", "report card year")
    a.require(r"Table 2: Condition of Roads in Albuquerque in 2011 \(Albuquerque Roads Survey\)", "table title")
    vg, g, f, pr, vp = (float(x) for x in a.groups(r"([\d.]+)% ([\d.]+)% ([\d.]+)% ([\d.]+)% ([\d.]+)%", "table row"))
    if abs(vg + g + f + pr + vp - 100) > 0.2:
        raise ExtractError("ASCE shares do not sum to 100")
    bad = round(pr + vp, 1)
    secondhand = ("A professional society's report card citing the city's survey, not the survey itself; the report "
                  "does not describe the rating method.")
    claims.append(led.base(
        ASCE, id="abq-poor-share-2011",
        statement=f"The ASCE New Mexico section's 2012 report card, citing a 2011 Albuquerque roads survey, puts {bad} "
                  f"percent of the city's roads in poor or very poor condition ({pr} percent poor, {vp} very poor).",
        value=bad, unit="percent of roads", period=2011, kind="measured_condition",
        condition_index=dict(name="Albuquerque Roads Survey ratings, as cited", scale="five ratings, very good to very "
                                                                                     "poor; numeric ranges not stated",
                             survey_year=2011, network_share_surveyed="not stated", survey_method="not stated"),
        method="Sum of the poor and very poor shares in Table 2; the five shares sum to 100 within rounding.",
        confidence="provisional", caveats=secondhand + " Whether the shares are by lane miles or by segments is not "
                                                       "stated."))
    lm, cost = (num(x) for x in a.groups(r"Albuquerque has ([\d,]+) lane miles in poor and very poor condition, which "
                                         r"would take \$(\d+) million to mill and inlay", "poor lane miles"))
    claims.append(led.base(
        ASCE, id="abq-mill-inlay-need-2012",
        statement=f"The ASCE New Mexico section's 2012 report card says Albuquerque has {lm:,} lane miles in poor and "
                  f"very poor condition, which would take ${cost} million to mill and inlay.",
        value=cost, unit="million USD", period="2012 report card", kind="backlog",
        method="Read from the report card's continued condition section.",
        confidence="provisional", caveats=secondhand + " The year of the lane-mile count is not stated."))

    # ---- 2025 bonds and capital request ----
    b = led.arc(BONDS)
    tot = num(b.get(r"Shall the City of Albuquerque issue \$([\d,]+) of its general obligation bonds", "bond question"))
    if num(b.get(r"Total Street Bonds \$([\d,]+)", "bond total")) != tot:
        raise ExtractError("bond total differs from the question")
    claims.append(led.base(
        BONDS, id="abq-street-bonds-2025",
        statement=f"Albuquerque's 2025 bond question asked voters to approve ${tot:,} of general obligation bonds for "
                  "streets, trails, sidewalks and related work.",
        value=tot, unit="USD", period="2025 bond cycle", kind="spending",
        method="Read from the bond question; the document's 'Total Street Bonds' line gives the same figure.",
        confidence="provisional",
        caveats="An authorisation put to voters, not spending; most of it is for projects other than repaving."))
    pave = num(b.get(r"Major Paving Rehabilitation \$([\d,]+)", "major paving"))
    c = led.arc(CIP)
    if num(c.get(r"Major Paving Rehabilitation \$([\d,]+)\.00", "CIP major paving")) != pave:
        raise ExtractError("major paving differs between bond list and CIP summary")
    c.require(r"inventory of over 4,600 lane miles of roads", "lane mile inventory")
    claims.append(led.base(
        BONDS, id="abq-major-paving-rehab-2025",
        statement=f"The 2025 street bonds include ${pave:,} for major paving rehabilitation, to repave streets at or near "
                  "the end of their life expectancy.",
        value=pave, unit="USD", period="2025 bond cycle", kind="spending",
        method="Read from the bond project list; the 2025 capital request summary gives the same amount and describes "
               "it as ongoing, based on a 20-year asphalt life and over 4,600 lane miles of roads.",
        confidence="provisional", caveats="A bond allocation for a two-year cycle, not annual spending."))
    req = c.groups(r"DMD/Streets Total \$([\d,]+) \$([\d,]+) \$([\d,]+) \$([\d,]+) \$([\d,]+) \$([\d,]+)", "streets row")
    first = num(req[0])
    claims.append(led.base(
        CIP, id="abq-streets-request-2025",
        statement=f"The 2025 capital request summary lists ${first:,} of general obligation bond funding for the "
                  "Municipal Development streets division in the 2025 cycle.",
        value=first, unit="USD", period="2025 bond cycle", kind="spending",
        method="Read from the first column of the 'DMD/Streets Total' row of the G.O. Bond Summary Totals table.",
        confidence="provisional",
        caveats="An initial request summary, not the final bond package; it differs from the street bond total put to "
                "voters, which covers more than the streets division. The table's own total column does not equal the "
                "sum of its five cycles for this row, so the planned later cycles are not used."))

    # ---- Year in Review 2024 ----
    y = led.arc(YIR)
    y.require(r"YEAR IN REVIEW 2024", "title")
    ph = num(y.get(r"Municipal Development: Repaired ([\d,]+) potholes", "potholes"))
    claims.append(led.base(
        YIR, id="abq-potholes-repaired-2024",
        statement=f"Albuquerque's Department of Municipal Development repaired {ph:,} potholes in 2024, according to the "
                  "Mayor's Year in Review.",
        value=ph, unit="potholes repaired", period=2024, kind="program_output",
        method="Read from the Year in Review's Municipal Development entry; the 'By the numbers' panel gives the same "
               "figure.",
        confidence="provisional",
        caveats="A rounded figure in a promotional summary; the archived file's name marks it as a draft."))

    # ---- 311 performance page ----
    t = led.arc(P311)
    t.require(r"Top 10 reasons for Nov\. 2026 calls to 311 Community Contact Center", "month")
    calls = num(t.get(r"Municipal Development: ([\d,]+)", "DMD calls"))
    claims.append(led.base(
        P311, id="abq-311-municipal-development-calls-nov-2026",
        statement=f"Albuquerque's 311 Community Contact Center received {calls:,} calls (requests and inquiries) about "
                  "Municipal Development in November 2026, according to its performance reports page.",
        value=calls, unit="311 calls", period="2026-11", kind="reported_demand",
        method="Read from the page's list of the top 10 reasons for November 2026 calls, by department.",
        confidence="provisional",
        caveats="A count of calls for the whole department, which also handles traffic signals, parking, storm drainage "
                "and construction; it is not a count of pothole reports, and it does not measure the streets."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

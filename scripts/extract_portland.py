#!/usr/bin/env python3
"""Extract behavior for Portland, Oregon: derive claims from archived copies in sources/.

Seven archived records carry numbers.
- The Portland Bureau of Transportation's citywide pavement map, "Pavement Condition, 2024" (map updated
  February 2025), gives the average Pavement Condition Index for busy streets, local streets and the city,
  with lane miles for each class; the lane-mile weighted average of the two classes reproduces the citywide
  figure.
- The bureau's March 2024 news release on its "March Madness" pothole campaign gives potholes filled, a count
  of pothole reports received, the 30-day repair goal, the index in 2008 and at the time of writing, annual
  paving maintenance funding and the cost of a pothole repair.
- The Fixing Our Streets 2025 annual report (marked a revised draft, September 2026) gives the annual pavement
  need, lane miles paved with the fund in 2025, and the pothole allocation and spending to the end of 2025.
- The 2021 Citywide Asset Management Report gives the pavement unmet need by street class (June 30, 2021),
  which sums to the paving total in its text, and pavement repair spending from the first Fixing Our Streets
  cycle.
- The 2018 Citywide Assets Report gives the share of improved pavement in poor or very poor condition, early
  Fixing Our Streets outputs and the bureau's repair, rehabilitation and replacement gap for all its assets.
- The City Auditor's 2013 audit of transportation funding gives a reduction in contract paving.
- ODOT's 2025 infrastructure condition report lists Portland's city-reported federal-aid road miles by
  condition band; the bands sum to the listed total.

Not written: the asset management page lists documents and asset quantities; the two audit news releases
(2019 and 2025) describe findings, the 2019 one with project counts kept in prose only, the 2025 one with
citywide (not pavement) funding gaps; the FY 2024-25 road maintenance page lists individual street segments,
which are not aggregated here; the report-a-pothole page says repair times vary and states no target.

Run with: python3 -I scripts/extract_portland.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num, run  # noqa: E402

SLUG = "portland"
MAP = "pdx-citywide-pavement-map"
NEWS = "pdx-march-madness-2024"
FOS = "pdx-fos-annual-report-2025"
AM21 = "pdx-asset-mgmt-2021"
AM18 = "pdx-assets-2018"
AUD13 = "pdx-audit-transport-funding-2013"
ODOT = "pdx-odot-condition-2025"

PCI = "Pavement Condition Index (PCI)"
PCI_SCALE = "0 (lowest) to 100 (highest); 0-25 Very Poor, 26-50 Poor"
DRAFT = ("The report is marked 'Revised Draft - September 8, 2026', so its figures could change in the final "
         "version.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Citywide pavement map, 2024 ----
    mp = led.arc(MAP)
    mp.require(r"Pavement (?:Gravel street )?Condition, 2024", "map title year")
    mp.require(r"Map updated 2/6/2025", "map date")
    mp.require(r"Pavement Condition Index \(PCI\) is scored from 0 \(lowest\) to 100 \(highest\)", "PCI scale")
    busy_mi, busy = (num(x) for x in mp.groups(r"Busy streets ([\d,]+) (\d+)", "busy streets row"))
    local_mi, local = (num(x) for x in mp.groups(r"Local streets ([\d,]+) (\d+)", "local streets row"))
    city = num(mp.get(r"CITYWIDE AVERAGE PCI (\d+)", "citywide average PCI"))
    weighted = (busy_mi * busy + local_mi * local) / (busy_mi + local_mi)
    if round(weighted) != city:
        raise ExtractError(f"lane-mile weighted PCI {weighted:.2f} does not round to citywide {city}")
    mp.require(r"over half of our lane miles are in poor or very poor condition", "over half poor")
    idx = dict(name=PCI, scale=PCI_SCALE, survey_year=2024, network_share_surveyed=NOT_STATED,
               survey_method=NOT_STATED)
    map_caveat = ("The map gives no survey method or share of the network surveyed. It is dated 'Pavement "
                  "Condition, 2024' and was updated February 6, 2025; whether every street was rated in 2024 or "
                  "older ratings were carried forward is not stated.")
    claims.append(led.base(
        MAP, id="pdx-pci-citywide-2024",
        statement=f"The Portland Bureau of Transportation's citywide pavement map gives an average Pavement "
                  f"Condition Index of {city} for the city's paved streets in 2024.",
        value=city, unit="PCI points", period=2024, kind="measured_condition", condition_index=idx,
        method=f"Read from the 'Citywide average PCI' box on the map. The average of the busy-street ({busy}) and "
               f"local-street ({local}) figures weighted by their lane miles ({busy_mi:,} and {local_mi:,}) is "
               f"{weighted:.1f}, which rounds to the citywide figure.",
        confidence="provisional", caveats=map_caveat))
    for cls, mi, v in (("busy", busy_mi, busy), ("local", local_mi, local)):
        claims.append(led.base(
            MAP, id=f"pdx-pci-{cls}-streets-2024",
            statement=f"The Portland Bureau of Transportation's citywide pavement map gives an average Pavement "
                      f"Condition Index of {v} for its {mi:,} lane miles of {cls} streets in 2024.",
            value=v, unit="PCI points", period=2024, kind="measured_condition", condition_index=dict(idx),
            method=f"Read from the '{cls.capitalize()} streets' row of the map's table (total miles, average PCI).",
            confidence="provisional",
            caveats=map_caveat + " The map says busier streets have been prioritised for investment."))

    # ---- March 2024 news release ----
    nw = led.arc(NEWS)
    nw.require(r"\(March 21, 2024\)", "release date")
    filled = num(nw.get(r"crews with the Portland Bureau of Transportation \(PBOT\) filled ([\d,]+) potholes",
                        "March Madness potholes"))
    nw.require(r"From March 4 to 15", "campaign dates")
    claims.append(led.base(
        NEWS, id="pdx-potholes-filled-march-2024",
        statement=f"Portland Bureau of Transportation crews filled {filled:,} potholes in a two-week campaign from "
                  "March 4 to 15, 2024, according to the bureau's news release.",
        value=filled, unit="potholes filled", period="2024-03-04 to 2024-03-15", kind="program_output",
        method="Read from the release's first paragraph; the campaign dates are given later in the release.",
        confidence="provisional",
        caveats="The bureau's own announcement of a special campaign, which diverted crews from other work; not a "
                "normal two weeks. Four of the seven crews swept streets east of 82nd Avenue rather than responding "
                "to reports."))
    winter = num(nw.get(r"Between Jan\. 24 .{0,60}? and Feb\. 26, PBOT crews filled almost ([\d,]+) potholes",
                        "winter potholes"))
    claims.append(led.base(
        NEWS, id="pdx-potholes-filled-winter-2024",
        statement=f"Between January 24 and February 26, 2024, Portland Bureau of Transportation crews filled almost "
                  f"{winter:,} potholes across the city, according to the bureau's news release.",
        value=winter, unit="potholes filled (approximate)", period="2024-01-24 to 2024-02-26", kind="program_output",
        method="Read from the release's paragraph on the January winter storm.",
        confidence="provisional", caveats="The release says 'almost', so the figure is rounded."))
    reports = num(nw.get(r"with ([\d,]+) reports received in two weeks", "pothole reports"))
    nw.require(r"pothole report call volumes rose to triple the normal volume", "triple normal volume")
    claims.append(led.base(
        NEWS, id="pdx-pothole-reports-two-weeks-2024",
        statement=f"The Portland Bureau of Transportation received {reports:,} pothole reports (requests for repair) "
                  "from the public in two weeks in early 2024, after asking the public to report potholes; the bureau said report "
                  "volumes were triple the normal level.",
        value=reports, unit="pothole reports", period="two weeks in early 2024 (dates not stated)",
        kind="reported_demand",
        method="Read from the release's paragraph on the public call for reports.",
        confidence="provisional",
        caveats="A count of reports, which measures how much residents reported after a public appeal, not the "
                "state of the streets. The exact two weeks are not given. The release says the city receives "
                "fewer reports east of 82nd Avenue, where crews found many potholes without reports."))
    goal = num(nw.get(r"Crews have a goal of filling potholes within (\d+) days of them being reported", "goal"))
    claims.append(led.base(
        NEWS, id="pdx-pothole-repair-goal-days",
        statement=f"The Portland Bureau of Transportation's crews have a goal of filling potholes within {goal} days "
                  "of a report, according to the bureau's March 2024 news release.",
        value=goal, unit="days (goal from report to repair)", period="stated March 2024", kind="policy",
        method="Read from the release, which states the goal twice.",
        confidence="provisional",
        caveats="A goal, not a measured repair time. No record of how often it is met was found. The bureau's "
                "report-a-pothole page says only that repair times vary."))
    pci08 = num(nw.get(r"When PBOT began tracking the city's pavement condition in 2008, the citywide pavement "
                       r"network had a pavement condition index \(PCI\) rating of (\d+) \(out of 100\)", "PCI 2008"))
    claims.append(led.base(
        NEWS, id="pdx-pci-2008",
        statement=f"The Portland Bureau of Transportation says the citywide pavement network had a Pavement "
                  f"Condition Index of {pci08} out of 100 in 2008, when it began tracking pavement condition.",
        value=pci08, unit="PCI points", period=2008, kind="measured_condition",
        condition_index=dict(name=PCI, scale="out of 100", survey_year=2008, network_share_surveyed=NOT_STATED,
                             survey_method=NOT_STATED),
        method="Read from the release's paragraph on pavement condition and funding.",
        confidence="provisional",
        caveats="Stated in a news release, not a survey report; the release does not describe the 2008 survey."))
    pci_now = num(nw.get(r"Today Portland's network pavement condition index is at (\d+)", "PCI 2024 release"))
    claims.append(led.base(
        NEWS, id="pdx-pci-network-march-2024",
        statement=f"The Portland Bureau of Transportation's March 2024 news release puts the city's network "
                  f"Pavement Condition Index at {pci_now}, which it describes as on the cusp of poor.",
        value=pci_now, unit="PCI points", period="stated March 2024", kind="measured_condition",
        condition_index=dict(name=PCI, scale="out of 100", survey_year="not stated (release dated March 2024)",
                             network_share_surveyed=NOT_STATED, survey_method=NOT_STATED),
        method="Read from the release's paragraph on pavement condition and funding.",
        confidence="provisional",
        caveats="A news release figure with no survey year. It differs by one point from the 2024 citywide map, "
                "which may reflect a newer rating or rounding; neither source explains the difference."))
    fund = num(nw.get(r"funding allocated to paving maintenance in Portland between 2008-2024 has hovered around "
                      r"\$(\d+) million a year", "paving funding"))
    need100 = num(nw.get(r"annual investment of approximately \$(\d+) million", "needed investment"))
    claims.append(led.base(
        NEWS, id="pdx-paving-maintenance-funding-2008-2024",
        statement=f"The Portland Bureau of Transportation says funding for paving maintenance between 2008 and 2024 "
                  f"hovered around ${fund} million a year, against about ${need100} million a year it says would have "
                  "kept the network in good condition.",
        value=fund, unit="million USD per year (approximate)", period="2008-2024", kind="spending",
        method="Read from the release's paragraph on pavement condition and funding; the comparison figure is in the "
               "preceding sentence.",
        confidence="provisional",
        caveats="A rounded figure in a news release, not a budget or audited spending series."))
    cost = num(nw.get(r"cost about \$(\d+) each to repair", "pothole cost"))
    claims.append(led.base(
        NEWS, id="pdx-pothole-repair-unit-cost",
        statement=f"The Portland Bureau of Transportation says a pothole, averaging around one square foot, costs "
                  f"about ${cost} to repair.",
        value=cost, unit="USD per pothole (approximate)", period="stated March 2024", kind="spending",
        method="Read from the release's paragraph on pavement condition and funding.",
        confidence="provisional",
        caveats="An approximate unit cost stated by the bureau; the release does not say how it was computed."))

    # ---- Fixing Our Streets 2025 annual report (revised draft) ----
    fo = led.arc(FOS)
    fo.require(r"Revised Draft - September 8, 2026", "draft marking")
    fo.require(r"Fixing Our Streets Annual Report 2025", "title")
    need = num(fo.get(r"the current pavement funding needed to reach an overall state of good repair is "
                      r"\$(\d+) million annually for the next ten years", "pavement need"))
    claims.append(led.base(
        FOS, id="pdx-pavement-need-annual-2025",
        statement=f"The Fixing Our Streets 2025 annual report says Portland needs ${need} million a year for the next "
                  "ten years to bring its pavement to an overall state of good repair.",
        value=need, unit="million USD per year", period="2025 report, next ten years", kind="backlog",
        method="Read from the report's background section.",
        confidence="provisional",
        caveats=DRAFT + " A need estimate, not money spent or budgeted; the report does not show how it was "
                        "computed."))
    lo, hi = fo.groups(r"roughly \$(\d+)-(\d+) million allocated annually for all pavement activities", "allocation")
    claims.append(led.base(
        FOS, id="pdx-pavement-allocation-annual-2025",
        statement=f"The Fixing Our Streets 2025 annual report says roughly ${lo}-{hi} million a year is allocated "
                  "across all of the bureau's funding to pavement activities, including pothole filling, base repair, "
                  "preservation and full reconstruction.",
        value=f"{lo}-{hi}", unit="million USD per year", period="2025 report", kind="spending",
        method="Read from the report's background section, the sentence after the pavement need.",
        confidence="provisional",
        caveats=DRAFT + " A rounded range stated in prose, not a budget line."))
    lm_text = fo.get(r"In 2025, PBOT Maintenance Operations crews paved (\w+) lane-miles with these funds", "lane miles")
    lm = num(fo.get(r"Lane-miles paved in 2025 [\d.]+ [\d.]+ [\d.]+ [\d.]+ ([\d.]+)", "lane miles table"))
    parts = [num(x) for x in fo.groups(r"Lane-miles paved in 2025 ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)", "districts")]
    if abs(sum(parts) - lm) > 0.05 or lm_text != "sixteen":
        raise ExtractError(f"lane miles by district {parts} do not sum to {lm}, or text says {lm_text}")
    claims.append(led.base(
        FOS, id="pdx-fos-lane-miles-paved-2025",
        statement=f"Portland paved {lm} lane-miles of busy streets and neighborhood greenways with Fixing Our Streets "
                  "funds in 2025, according to the programme's 2025 annual report.",
        value=lm, unit="lane-miles paved", period=2025, kind="program_output",
        method=f"Read from the 'Lane-miles paved in 2025' row of the Smoother Streets table; the four district "
               f"figures ({', '.join(str(p) for p in parts)}) sum to the total, and the text rounds it to sixteen.",
        confidence="provisional",
        caveats=DRAFT + " Fund-paid paving only; paving from other funding is not counted here."))
    bud, spent = (num(x) for x in fo.groups(r"Potholes \$([\d,]+) \$([\d,]+) \$[\d,]+ Generally funded 50/50",
                                            "pothole row"))
    fo.require(r"Potholes \(\$5\.5 million\)", "pothole allocation in text")
    claims.append(led.base(
        FOS, id="pdx-fos-pothole-budget-2024-2028",
        statement=f"The 2024-2028 Fixing Our Streets programme budgets ${bud:,} for a crew to address potholes, "
                  "according to its 2025 annual report.",
        value=bud, unit="USD", period="2024-2028", kind="spending",
        method="Read from the Potholes row of the Community Street Services project table; the text gives the "
               "same allocation as $5.5 million.",
        confidence="provisional",
        caveats=DRAFT + " A four-year allocation, not annual spending. The table says the pothole work is generally "
                        "funded half from this programme and half from other transportation revenue."))
    claims.append(led.base(
        FOS, id="pdx-fos-pothole-spent-2025",
        statement=f"By December 31, 2025, the Fixing Our Streets programme had spent ${spent:,} on potholes, "
                  "according to its 2025 annual report.",
        value=spent, unit="USD", period="through 2025-12-31", kind="spending",
        method="Read from the 'FOS Funds Spent (12/31/25)' column of the Potholes row.",
        confidence="provisional",
        caveats=DRAFT + " Spending from this programme only; the other half of pothole funding is not shown."))

    # ---- 2021 Citywide Asset Management Report ----
    a21 = led.arc(AM21)
    a21.require(r"Unmet Need by Asset Class \(June 30, 2021\)", "unmet need table")
    busy_need = num(a21.get(r"Pavement [–-] Busy Streets \$([\d,]+) M", "busy need"))
    local_need = num(a21.get(r"Pavement [–-] Local Streets \$([\d,]+) M", "local need"))
    paving = float(a21.get(r"three major asset classes of paving \(\$(\d+\.\d+)B\)", "paving total"))
    if abs((busy_need + local_need) / 1000 - paving) > 0.005:
        raise ExtractError(f"busy {busy_need} + local {local_need} does not give {paving}B")
    for cls, v in (("busy", busy_need), ("local", local_need)):
        claims.append(led.base(
            AM21, id=f"pdx-pavement-unmet-need-{cls}-2021",
            statement=f"Portland's 2021 Citywide Asset Management Report puts the unmet need for pavement on {cls} "
                      f"streets at ${v:,} million as of June 30, 2021.",
            value=v, unit="million USD", period="as of 2021-06-30", kind="backlog",
            method=f"Read from the 'Pavement - {cls.capitalize()} Streets' row of the 'Unmet Need by Asset Class' "
                   f"table; the busy and local rows sum to the ${paving} billion the text gives for paving.",
            confidence="provisional",
            caveats="An unmet need estimated by the bureau: the cost to bring assets to its target condition. The "
                    "report says confidence in funding gap estimates varies by bureau and asset class."))
    fos1 = num(a21.get(r"During the initial funding \(2016-2020\), PBOT addressed \$(\d+)M for pavement repair",
                       "FOS 2016-2020 repair"))
    claims.append(led.base(
        AM21, id="pdx-fos-pavement-repair-2016-2020",
        statement=f"Portland's 2021 Citywide Asset Management Report says the bureau addressed ${fos1} million of "
                  "pavement repair with the first Fixing Our Streets funding, from 2016 to 2020.",
        value=fos1, unit="million USD", period="2016-2020", kind="spending",
        method="Read from the paragraph below the unmet need table.",
        confidence="provisional",
        caveats="A rounded figure in prose; the report does not say whether it is spending or the value of repair "
                "addressed."))

    # ---- 2018 Citywide Assets Report ----
    a18 = led.arc(AM18)
    a18.require(r"2018 Citywide Assets Report", "title")
    poor = num(a18.get(r"The majority of PBOT's pavement \(improved streets; does not include unpaved streets\) are "
                       r"in poor or very poor condition \((\d+) percent", "poor share"))
    claims.append(led.base(
        AM18, id="pdx-pavement-poor-share-2018",
        statement=f"Portland's 2018 Citywide Assets Report says {poor} percent of the bureau's improved pavement was in "
                  "poor or very poor condition.",
        value=poor, unit="percent of improved pavement", period="2018 report", kind="measured_condition",
        condition_index=dict(name="Condition rating bands (very good, good, fair, poor, very poor)",
                             scale="five bands; band limits not stated in this report",
                             survey_year="not stated (2018 report)", network_share_surveyed=NOT_STATED,
                             survey_method=NOT_STATED),
        method="Read from the 'Current Asset Value and Condition' paragraph of the Transportation section.",
        confidence="provisional",
        caveats="The report does not say whether the share is by lane miles or by value, nor when the streets were "
                "rated. The appendix that breaks it out by street class is a chart without printed figures."))
    lm18, base18 = (num(x) for x in a18.groups(
        r"FOS has delivered more than (\d+) lane-miles of pavement improvements and (\d+) base repair projects",
        "FOS 2018 outputs"))
    claims.append(led.base(
        AM18, id="pdx-fos-lane-miles-to-2018",
        statement=f"Portland's 2018 Citywide Assets Report says Fixing Our Streets had delivered more than {lm18} "
                  f"lane-miles of pavement improvements and {base18} base repair projects since 2016.",
        value=lm18, unit="lane-miles of pavement improvements (more than)", period="2016 to 2018 report",
        kind="program_output",
        method="Read from the 'New Funding Sources' paragraph of the Transportation section.",
        confidence="provisional", caveats="A lower bound ('more than') stated in prose."))
    gap18 = float(a18.get(r"The asset repair, rehabilitation, and replacement \(R/R/R\) gap to reach this goal is "
                          r"\$(\d+\.\d) million per year over 10 years", "RRR gap"))
    claims.append(led.base(
        AM18, id="pdx-rrr-gap-2018",
        statement=f"Portland's 2018 Citywide Assets Report puts the bureau's repair, rehabilitation and replacement "
                  f"gap at ${gap18} million a year over 10 years, to bring its assets to fair or better.",
        value=gap18, unit="million USD per year", period="2018 report, over 10 years", kind="backlog",
        method="Read from the 'Annual Funding Gap' paragraph of the Transportation section.",
        confidence="provisional",
        caveats="Covers all transportation assets, not pavement alone."))

    # ---- 2013 audit ----
    au = led.arc(AUD13)
    au.require(r"Revenues up, spending on maintenance down", "title")
    cut = float(au.get(r"this includes a \$(\d+\.\d) million reduction in contract paving work", "paving cut"))
    claims.append(led.base(
        AUD13, id="pdx-audit-contract-paving-cut-2013",
        statement=f"The City Auditor's 2013 audit found that the bureau's FY 2012-13 budget included a ${cut} million "
                  "reduction in contract paving work compared with FY 2008-09.",
        value=cut, unit="million USD (2012 dollars)", period="FY 2008-09 to FY 2012-13", kind="spending",
        method="Read from the audit section 'Despite increased revenue, spending for many services reduced', which "
               "compares budgeted spending in the two years.",
        confidence="provisional",
        caveats="Budgeted, not actual, spending. The audit's figures for this comparison are in 2012 dollars; the "
                "sentence itself does not restate the base."))

    # ---- ODOT 2025 condition report ----
    od = led.arc(ODOT)
    od.require(r"City Reported Pavement Conditions", "city table")
    g, f, p, t = (num(x) for x in od.groups(r"\bPortland (\d+) (\d+) (\d+) (\d+) Prairie City", "Portland row"))
    if g + f + p != t:
        raise ExtractError(f"Portland row does not sum: {g}+{f}+{p} != {t}")
    od.require(r"based solely on data submitted by local jurisdictions as of February 2025", "data basis")
    claims.append(led.base(
        ODOT, id="pdx-odot-federal-aid-poor-miles-2025",
        statement=f"In ODOT's 2025 Oregon Transportation Infrastructure Condition Report, Portland reported {p} of its "
                  f"{t} miles of paved federal-aid system roads in poor condition, {f} fair and {g} good.",
        value=p, unit="road miles in poor condition", period="data as of February 2025", kind="measured_condition",
        condition_index=dict(name="Oregon Transportation Commission uniform condition standard (good, fair, poor)",
                             scale="three bands: good, fair, poor",
                             survey_year="not stated (city data as of February 2025)",
                             network_share_surveyed=NOT_STATED,
                             survey_method="the city's own system, converted to the state's reporting format"),
        method="Read from Portland's row of the City Reported Pavement Conditions table; good, fair and poor sum to "
               "the listed total.",
        confidence="provisional",
        caveats="Federal-aid system roads only, the busier part of the network. The report says city figures were "
                "submitted by the cities and not tested or verified by ODOT, and larger agencies converted their own "
                "ratings to the three bands."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

#!/usr/bin/env python3
"""Extract behavior for Salt Lake City: derive claims from archived copies in sources/.

Five archived records carry numbers.
- The 2017 Pavement Condition Report, prepared for the city by Data Transfer Solutions, gives the Overall
  Condition Index (OCI) from an automated survey in June and July 2017: the share of centerline miles rated, the
  network average of segment values, averages by surface type and for arterial and collector roads, the share of
  the network in each condition band (which sum to 100), the share of asphalt with pothole distress, and the
  budget a five-year scenario would need to raise the index.
- The FY2026 Capital Improvement Program book gives the Mayor's recommended funding for the annual street
  reconstruction and overlay programmes; the council staff overview of the FY2026 budget lists the same two
  totals (the reconstruction total equals the sum of its funding sources in the book), an added pothole repair
  allocation and the size of the 2018 streets bond.
- The Deseret News (April 2025) and KUTV (April 2023) report potholes filled during the city's spring repair
  weeks and a repair goal, quoting city staff; press, last resort.

Not written: seven city pages and documents (the council's survey item, three six-year plans, the bond
close-out announcement, the road maintenance page and the 2023 Pothole Palooza announcement) were refused with
HTTP 403 at fetch, so nothing could be read from them.

Run with: python3 -I scripts/extract_salt_lake_city.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "salt-lake-city"
PCR = "salt-lake-city-pavement-condition-report-2017"
CIP = "salt-lake-city-cip-book-fy26"
STAFF = "salt-lake-city-council-staff-report-fy26-budget"
KUTV = "salt-lake-city-kutv-pothole-patrol"
DES = "salt-lake-city-deseret-palooza-2025"

OCI = "Overall Condition Index (OCI), computed in Cartegraph from a Pavement Condition Index and the International Roughness Index"
METHOD = ("automated survey by a Mobile Asset Collection vehicle recording pavement and right-of-way images, June-July "
          "2017; distresses rated from the images and roughness normalised to 0-100, combined into the OCI")
CONSULTANT = ("A consultant's report prepared for the city (Data Transfer Solutions), hosted on the city's document "
              "site. The survey is from 2017; no newer survey was readable in this run.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- 2017 Pavement Condition Report ----
    r = led.arc(PCR)
    r.require(r"2017 Pavement Management Services Pavement Condition Report", "title")
    r.require(r"pavement condition assessment performed throughout June and July of 2017", "survey dates")
    r.require(r"normalize based on a 0 to 100 rating scale where 0 represents a failed roadway condition and 100 "
              r"represent an excellent roadway condition", "scale")
    with_oci, share = r.groups(r"TOTAL WITH OCI ([\d.]+) ([\d.]+)%", "coverage")
    total = num(r.get(r"Total ([\d.]+) 100%", "network miles"))
    with_oci, share = num(with_oci), num(share)
    if abs(with_oci / total * 100 - share) > 0.01:
        raise ExtractError(f"coverage {with_oci}/{total} does not give {share}%")
    lane_mi = num(r.get(r"on ([\d,]+) lane miles of the City's street network", "lane miles surveyed"))
    bands = [num(x) for x in r.groups(r"All ([\d.]+)% ([\d.]+)% ([\d.]+)% ([\d.]+)% ([\d.]+)% ([\d.]+)% ([\d.]+)%",
                                      "bands")]
    if abs(sum(bands) - 100) > 0.02:
        raise ExtractError(f"bands do not sum to 100: {bands}")
    r.require(r"86-100 Good 1\.60% 71-85 Satisfactory 8\.89% 56-70 Fair 25\.84% 41-55 Poor 36\.61% 26-40 Very Poor "
              r"21\.31% 11-25 Serious 5\.41% 0-10 Failed 0\.34%", "band ranges")
    scale = ("0-100, 0 failed and 100 excellent; bands Good 86-100, Satisfactory 71-85, Fair 56-70, Poor 41-55, "
             "Very Poor 26-40, Serious 11-25, Failed 0-10")

    def idx():
        return dict(name=OCI, scale=scale, survey_year=2017, network_share_surveyed=share, survey_method=METHOD)

    avg = num(r.get(r"The average of the road segment OCI values for the collected roads was calculated to be ([\d.]+) "
                    r"at the time of collection", "segment average"))
    claims.append(led.base(
        PCR, id="slc-oci-network-2017",
        statement=f"The average Overall Condition Index of Salt Lake City's surveyed road segments was {avg} in the "
                  "2017 Pavement Condition Report, which the report describes as generally poor.",
        value=avg, unit="OCI points", period=2017, kind="measured_condition", condition_index=idx(),
        method=f"Read from the executive summary and section 6.4. The survey rated {with_oci} of {total} centerline "
               f"miles ({share} percent, {lane_mi:,} lane miles); the rest did not exist, was inaccessible or was "
               "unsurfaced.",
        confidence="provisional",
        caveats=CONSULTANT + " This is a plain average of segment values, not weighted by length; section 7.2 gives a "
                             "different network figure for budgeting (see the surface-type averages)."))
    asph, conc = (num(x) for x in r.groups(
        r"average network overall condition index \(OCI\) for the City's network was ([\d.]+) and ([\d.]+) for asphalt "
        r"and concrete roads respectively", "surface averages"))
    both = num(r.get(r"with an overall of ([\d.]+) for all roadway", "budget network average"))
    if abs((asph + conc) / 2 - both) > 0.01:
        raise ExtractError(f"surface averages {asph}, {conc} do not average to {both}")
    for surf, v in (("asphalt", asph), ("concrete", conc)):
        claims.append(led.base(
            PCR, id=f"slc-oci-{surf}-2017",
            statement=f"Salt Lake City's {surf} roads had an average Overall Condition Index of {v} at the July 2017 "
                      "inspection, according to the 2017 Pavement Condition Report.",
            value=v, unit="OCI points", period=2017, kind="measured_condition", condition_index=idx(),
            method=f"Read from section 7.2, which also gives {both} as the simple average of the asphalt and concrete "
                   "figures used for budgeting; the two figures average to it.",
            confidence="provisional",
            caveats=CONSULTANT + " By the report's own table, asphalt is about 91 percent of the surveyed centerline "
                                 "miles and concrete about 8 percent, so the budgeting average of the two is not a "
                                 "network average."))
    ac = num(r.get(r"The overall condition index for both Arterial and Collector roads was calculated to be ([\d.]+)",
                   "arterial and collector"))
    claims.append(led.base(
        PCR, id="slc-oci-arterial-collector-2017",
        statement=f"The 2017 Pavement Condition Report calculated an Overall Condition Index of {ac} for Salt Lake City's "
                  "arterial and collector roads together.",
        value=ac, unit="OCI points", period=2017, kind="measured_condition", condition_index=idx(),
        method="Read from section 7.3, which also gives asphalt and concrete averages for arterials and collectors.",
        confidence="provisional",
        caveats=CONSULTANT + " Calculated in the budgeting software; the report does not say whether it is weighted "
                             "by length or a simple average of the surface-type figures."))
    poor = round(sum(bands[3:]), 2)
    claims.append(led.base(
        PCR, id="slc-poor-or-worse-share-2017",
        statement=f"The 2017 Pavement Condition Report rated {poor} percent of Salt Lake City's surveyed network Poor or "
                  f"worse on the Overall Condition Index ({bands[3]} percent Poor, {bands[4]} Very Poor, {bands[5]} "
                  f"Serious and {bands[6]} Failed).",
        value=poor, unit="percent of the surveyed network", period=2017, kind="measured_condition",
        condition_index=idx(),
        method="Sum of the Poor, Very Poor, Serious and Failed shares in the 'All' row of the surface-type table; the "
               "seven shares in that row sum to 100 within rounding and match the OCI range table.",
        confidence="provisional",
        caveats=CONSULTANT + " The report does not say whether the shares are by length or by area."))
    ph = [num(x.rstrip("%")) for x in r.groups(r"AC Potholes ([\d.]+%) ([\d.]+%) ([\d.]+%)", "pothole distress")]
    ph_total = round(sum(ph), 3)
    claims.append(led.base(
        PCR, id="slc-asphalt-pothole-distress-2017",
        statement=f"Potholes made up {ph_total} percent of asphalt distress recorded in the 2017 Pavement Condition "
                  f"Report ({ph[0]} percent low, {ph[1]} medium and {ph[2]} high severity).",
        value=ph_total, unit="percent (asphalt distress breakdown)", period=2017, kind="measured_condition",
        condition_index=dict(name="Asphalt distress breakdown by type and severity (input to the PCI)",
                             scale="percent by severity (low, medium, high); the base of the percentages is not stated",
                             survey_year=2017, network_share_surveyed=share, survey_method=METHOD),
        method="Sum of the low, medium and high severity shares in the 'AC Potholes' row of the asphalt distress "
               "breakdown table.",
        confidence="provisional",
        caveats=CONSULTANT + " The table does not say what the percentages are shares of (distress area, pavement "
                             "area or segments), so the figure should be read only as small relative to cracking and "
                             "raveling in the same table."))
    rows = r.groups(r"5-Year Increase Current OCI Year Avg\. OCI Budget Required "
                    r"2018 ([\d.]+) \$([\d,.]+) 2019 ([\d.]+) \$([\d,.]+) 2020 ([\d.]+) \$([\d,.]+) "
                    r"2021 ([\d.]+) \$([\d,.]+) 2022 ([\d.]+) \$([\d,.]+)", "five-year scenario")
    budgets = [num(x) for x in rows[1::2]]
    five = round(sum(budgets))
    claims.append(led.base(
        PCR, id="slc-five-year-scenario-budget-2018-2022",
        statement=f"The 2017 Pavement Condition Report's scenario for raising the network's Overall Condition Index over "
                  f"five years required ${five:,} in 2018 through 2022, about ${round(budgets[0]):,} in the first year.",
        value=five, unit="USD (modelled, five years)", period="2018-2022", kind="backlog",
        method="Sum of the five yearly 'Budget Required' figures in the 5-Year Increase Current OCI scenario table "
               "(Figure 8), rounded to the dollar.",
        confidence="provisional",
        caveats=CONSULTANT + " A software scenario with an unlimited budget that treats the best roads first, not a "
                             "city budget or a cost to fix every street. The report says no annual maintenance "
                             "budget was provided to the consultant."))

    # ---- FY2026 CIP book and council staff overview ----
    c = led.arc(CIP)
    c.require(r"Street Reconstruction 2026", "reconstruction project")
    c.require(r"This annual program funds the vital reconstruction of deteriorated City streets", "description")
    m = c.match(r"Street Reconstruction 2026 Project Address: Citywide .*?Class C Funds \$([\d,]+) \$([\d,]+) Impact Fee "
                r"Funds FOF Streets \$([\d,]+) \$([\d,]+) 5th 5th Tax \$([\d,]+)", "reconstruction funding")
    mayor_recon = num(m.group(2)) + num(m.group(4)) + num(m.group(5))
    s = led.arc(STAFF)
    recon = num(s.get(r"Street Reconstruction 2026 \$([\d,]+)", "staff reconstruction"))
    if recon != mayor_recon:
        raise ExtractError(f"staff report {recon} differs from CIP sources sum {mayor_recon}")
    claims.append(led.base(
        STAFF, id="slc-street-reconstruction-fy26",
        statement=f"The Mayor recommended ${recon:,} for Salt Lake City's annual street reconstruction programme in the "
                  "FY2026 budget, according to the council staff overview.",
        value=recon, unit="USD", period="FY2026 (recommended)", kind="spending",
        method="Read from the list of Mayor-recommended projects in the council staff overview. The FY2026 Capital "
               f"Improvement Program book's funding table for the project gives Mayor-column amounts of "
               f"${num(m.group(2)):,} (Class C), ${num(m.group(4)):,} (Funding our Future streets) and "
               f"${num(m.group(5)):,} (a further tax source), which sum to the same total.",
        confidence="provisional",
        caveats="A recommendation, not the adopted budget or spending; the council's column in the book is blank."))
    over = num(s.get(r"Street Overlays 2026 \$([\d,]+)", "staff overlays"))
    m2 = c.match(r"Street Overlays 2026 Project Address: Citywide .*?1/4 Cent \$([\d,]+) \$([\d,]+)", "overlay funding")
    if num(m2.group(2)) != over:
        raise ExtractError(f"overlay {over} differs from CIP {m2.group(2)}")
    claims.append(led.base(
        STAFF, id="slc-street-overlays-fy26",
        statement=f"The Mayor recommended ${over:,} for Salt Lake City's annual street overlay programme in the FY2026 "
                  "budget, according to the council staff overview.",
        value=over, unit="USD", period="FY2026 (recommended)", kind="spending",
        method="Read from the list of Mayor-recommended projects in the council staff overview; the FY2026 Capital "
               "Improvement Program book gives the same amount from the county quarter-cent transportation tax.",
        confidence="provisional",
        caveats="A recommendation, not the adopted budget or spending."))
    pot = num(s.get(r"Additional Street maintenance \(potholes\) - \$([\d,]+)", "pothole addition"))
    s.require(r"Transportation Fund \(allocated to pothole repair\) \$ ?([\d,]+)", "pothole one-time source")
    claims.append(led.base(
        STAFF, id="slc-pothole-maintenance-addition-fy26",
        statement=f"The FY2026 budget proposal added ${pot:,} for street maintenance on potholes, according to the "
                  "council staff overview.",
        value=pot, unit="USD", period="FY2026 (proposed)", kind="spending",
        method="Read from the list of expense items under 'Taking care of existing City assets'; the overview's list of "
               "one-time revenue sources shows the same amount from the Transportation Fund allocated to pothole "
               "repair.",
        confidence="provisional",
        caveats="An addition funded from one-time revenue, not the Streets Division's whole pothole budget, which is "
                "not given."))
    bond = num(s.get(r"the voter-approved \$(\d+) million Streets Reconstruction Bond", "bond"))
    claims.append(led.base(
        STAFF, id="slc-streets-reconstruction-bond",
        statement=f"Salt Lake City voters approved an ${bond} million Streets Reconstruction Bond, which the council staff "
                  "overview of the FY2026 budget mentions.",
        value=bond, unit="million USD", period="bond authorised by voters (year not stated in this source)",
        kind="spending",
        method="Read from the overview's section on Funding our Future.",
        confidence="provisional",
        caveats="An authorisation, not spending. The overview does not give the year of the vote or what the bond "
                "delivered; the city's close-out announcement was refused at fetch."))

    # ---- Press ----
    d = led.arc(DES)
    d.require(r"This week marks Salt Lake City's third annual \"Pothole Palooza", "third palooza")
    mark = num(d.get(r"hope to match or break last year's mark of ([\d,]+)", "2024 palooza"))
    claims.append(led.base(
        DES, id="slc-palooza-potholes-2024",
        statement=f"Salt Lake City's spring Pothole Palooza week filled {mark:,} potholes in 2024, according to a Deseret "
                  "News report on the 2025 edition.",
        value=mark, unit="potholes filled in one week", period=2024, kind="program_output",
        method="Read from the report's paragraph on the third annual Palooza ('last year's mark').",
        confidence="provisional",
        caveats="A press report, last resort; the city's own announcement was not readable. A special week in which "
                "the Streets Division puts all its resources on potholes."))
    yr = num(d.get(r"The city ended up repairing more than ([\d,]+) problem areas in 2024", "2024 repairs"))
    claims.append(led.base(
        DES, id="slc-repairs-2024",
        statement=f"Salt Lake City repaired more than {yr:,} problem areas on its roads in 2024, according to a Deseret "
                  "News report.",
        value=yr, unit="problem areas repaired (more than)", period=2024, kind="program_output",
        method="Read from the report's paragraph on the rest of the year.",
        confidence="provisional",
        caveats="A press report, last resort. 'Problem areas' is the report's phrase; it is not stated that each is a "
                "pothole."))
    lo, hi = d.groups(r"We have a goal that between (\d+) and (\d+) hours, that pothole gets filled", "goal")
    claims.append(led.base(
        DES, id="slc-pothole-repair-goal-hours",
        statement=f"Salt Lake City's Public Services director told the Deseret News in April 2025 that the city's goal is "
                  f"to fill a pothole within {lo}-{hi} hours.",
        value=f"{lo}-{hi}", unit="hours (repair goal)", period="stated April 2025", kind="policy",
        method="Read from a quotation in the report.",
        confidence="provisional",
        caveats="A goal quoted in the press, not a published standard or a measured repair time. A 2023 KUTV report "
                "quotes a 24-hour figure; the city's own road maintenance page was refused at fetch."))
    k = led.arc(KUTV)
    k.require(r"Thu, April 20, 2023", "date")
    k63 = num(k.get(r"Within five days, we filled over ([\d,]+) potholes", "63k"))
    claims.append(led.base(
        KUTV, id="slc-potholes-five-days-2023",
        statement=f"A Salt Lake City Streets Department spokesperson told KUTV in April 2023 that crews filled over "
                  f"{k63:,} potholes within five days, after a record winter.",
        value=k63, unit="potholes filled (more than)", period="five days in April 2023", kind="program_output",
        method="Read from a quotation in the report.",
        confidence="provisional",
        caveats="A press report, last resort. The figure is far above the 2024 Palooza week's count reported by the "
                "Deseret News, and no source reconciles the two; it may count something other than single potholes."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

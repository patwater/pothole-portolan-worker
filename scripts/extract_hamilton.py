#!/usr/bin/env python3
"""Extract behavior for Hamilton: derive claims from archived copies in sources/.

- The June 2022 transportation asset management plan (Appendix "B" to Report PW22048): the average Overall
  Condition Index (OCI) by road class and for the network (Table 5, a lane-length-weighted average from the 2019
  assessment deteriorated to the end of 2021), checked against the plan's level of service table and against a
  length-weighted average of the class rows; the OCI target; the inspection cycles; the share of potholes
  repaired to the provincial Minimum Maintenance Standards; the yearly pothole repair budget; the backlog of
  deferred renewal; and the replacement value of road pavement.
- The 2025 summary of assets: the roads portfolio's ten-year funding gap, per year and in total.
- The City Auditor's July 2021 release on the Roads Value for Money audit: five-year rehabilitation and
  reconstruction spending and the implied renewal cycle.
- The road and sidewalk maintenance page, checked against the March 2025 freeze-thaw release: road repairs a year.
- The 2025 budget and financing plan: lane kilometres of roadway.
- The 2021 MBNCanada performance report (a copy published by the City of Windsor): Hamilton's share of paved lane
  km rated good to very good and its total cost per paved lane km. Only Hamilton's column is read; the report's
  other members are not compared.

Not written: the corporate asset management overview repeats the plan's approach without road figures; the 2026
budget book describes pothole repair in words; the 2018 freeze-thaw release, the supplementary audit release and
the audit reports list carry no pothole figures. No count of pothole reports was archived.

Run with: python3 -I scripts/extract_hamilton.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "hamilton"
TAMP = "hamilton-tamp-2022"
SUM = "hamilton-summary-of-assets-2025"
VFM = "hamilton-auditor-roads-vfm"
PAGE = "hamilton-road-sidewalk-maintenance"
FT25 = "hamilton-freeze-thaw-repairs-news"
B25 = "hamilton-budget-2025-financing-plan"
MBN = "hamilton-mbncanada-2021"
CLASSES = (("Expressway", "expressway"), ("Urban Arterial Major", "urban-arterial-major"),
           ("Urban Arterial Minor", "urban-arterial-minor"), ("Urban Collector", "urban-collector"),
           ("Urban Local", "urban-local"), ("Rural Arterial", "rural-arterial"),
           ("Rural Collector", "rural-collector"), ("Rural Local", "rural-local"))
OCI_NAME = "Overall Condition Index (OCI), a weighted calculation of a Roughness Index and a Surface Condition Index"
OCI_SCALE = ("0-100; the plan's draft intervention table bands it 86-100 Very Good, 71-85 Good, 56-70 Fair, 41-55 Poor, "
             "0-40 Very Poor")
OCI_METHOD = ("calculated Roughness Index (pavement roughness) and Surface Condition Index (distresses), weighted into "
              "the OCI; expressways and arterials on a two-year inspection cycle, collectors and locals on four")
OCI_PERIOD = "2019 assessment, deteriorated to the end of 2021"
TAMP_DOC = "the City of Hamilton's June 2022 transportation asset management plan"
CAD = "Canadian dollars"


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Transportation asset management plan, June 2022 -----------------------------------------------
    tp = led.arc(TAMP)
    tp.require(r"The average Overall Condition Index \(OCI\) was calculated from the last 2019 assessment to encompass "
               r"maintenance improvements and are deteriorated to the end of 2021\. The average OCI is weighted by lane "
               r"length", "OCI basis")
    tp.require(r"86 - 100 71 - 85 56 - 70 41 - 55 0 - 40", "OCI bands")
    rows = {}
    for label, slug in CLASSES:
        km, oci, band, word = tp.groups(rf"\b{label} ([\d,]+\.\d\d) km \$[\d.]+ [MB] (?:\d+ years \(\d+%\)|No data) "
                                        rf"(\d+\.\d\d) (\d)-(\w+)", f"Table 5 row {label}")
        rows[slug] = (num(km), num(oci), f"{band}-{word}")
    sub_km, sub_rv, sub_oci = tp.groups(r"SUBTOTAL ([\d,]+) km \$(\d+\.\d+) B 28 years \(21%\) (\d+\.\d\d)\* 3-Fair\*",
                                        "Table 5 subtotal")
    sub_km, sub_rv, sub_oci = num(sub_km), num(sub_rv), num(sub_oci)
    if abs(sum(r[0] for r in rows.values()) + 30 - sub_km) > 1:
        raise ExtractError("class lengths plus alleyways do not sum to the subtotal")
    weighted = sum(r[0] * r[1] for r in rows.values()) / sum(r[0] for r in rows.values())
    if abs(weighted - sub_oci) > 0.1:
        raise ExtractError(f"length-weighted class OCI {weighted:.2f} is far from the subtotal {sub_oci}")
    los_oci, target = tp.groups(r"Overall Road OCI (\d+\.\d\d) (\d+) \d+", "level of service OCI")
    if num(los_oci) != sub_oci:
        raise ExtractError("level of service table OCI differs from Table 5")
    ci = lambda: dict(name=OCI_NAME, scale=OCI_SCALE, survey_year=OCI_PERIOD, network_share_surveyed="not stated",
                      survey_method=OCI_METHOD)
    caveat = ("The plan rates its own data confidence for road pavement condition as medium, because the City was "
              "reviewing the OCI method after the 2021 Roads Value for Money audit recommended it; values from the "
              "2019 assessment were deteriorated to the end of 2021 rather than measured then. The OCI is Hamilton's "
              "own index and is not comparable with other cities' indices.")
    claims.append(led.base(
        TAMP, id="hamilton-oci-network-2021",
        statement=f"The average Overall Condition Index of Hamilton's road pavement was {sub_oci} out of 100, weighted "
                  f"by lane length, in {TAMP_DOC} (2019 assessment, deteriorated to the end of 2021).",
        value=sub_oci, unit="OCI points (0-100)", period=OCI_PERIOD, kind="measured_condition", condition_index=ci(),
        method=f"Read from the subtotal row of Table 5 ({sub_oci}, rated 3-Fair) and repeated as 'Overall Road OCI' in "
               f"the technical levels of service table; the length-weighted average of the eight class rows is "
               f"{weighted:.2f}.",
        confidence="provisional", caveats=caveat))
    for label, slug in CLASSES:
        km, oci, band = rows[slug]
        claims.append(led.base(
            TAMP, id=f"hamilton-oci-{slug}-2021",
            statement=f"The average Overall Condition Index of Hamilton's {label.lower()} roads ({km:,} km) was {oci} out "
                      f"of 100, rated {band}, in {TAMP_DOC}.",
            value=oci, unit="OCI points (0-100)", period=OCI_PERIOD, kind="measured_condition", condition_index=ci(),
            method=f"Read from the {label} row of Table 5, Detailed Summary of Assets for Road Linear Service Area.",
            confidence="provisional", caveats=caveat + " A class average hides the spread within the class."))
    claims.append(led.base(
        TAMP, id="hamilton-oci-target",
        statement=f"Hamilton's internal target for the overall road Overall Condition Index is {target}, against current "
                  f"performance of {sub_oci}, in {TAMP_DOC}.",
        value=int(target), unit="OCI points (0-100), target", period="stated June 2022", kind="policy",
        method="Read from the 'Overall Road OCI' row of Table 21, Technical Levels of Service, column Target "
               "(marked 'Current internal target').",
        confidence="provisional", caveats="A target, not a measurement."))
    art, loc = tp.groups(r"Expressways & Arterial (\d)-year cycle Roads 2019 Overall Condition Index \(OCI\) Collector & "
                         r"(\d)-year cycle Local Roads", "inspection cycles")
    claims.append(led.base(
        TAMP, id="hamilton-inspection-cycle-arterial",
        statement=f"Hamilton inspects expressway and arterial road pavement on a {art}-year cycle and collector and "
                  f"local roads on a {loc}-year cycle, according to {TAMP_DOC}.",
        value=int(art), unit="years between inspections (expressways and arterials)", period="stated June 2022",
        kind="policy",
        method="Read from Table 7, Inspection and Condition Information, which also gives 2019 as the last inspection.",
        confidence="provisional",
        caveats="A stated cycle. The plan says a condition assessment of the entire network was to run from 2022 into "
                "2023; no later result was archived."))
    mms, approx = tp.groups(r"% potholes repaired to MMS standards (\d+\.\d\d)% 100% 100%.*?the City repaired "
                            r"approximately (\d+)% of potholes per the MMS size and depth within the required timeframe",
                            "potholes repaired to MMS")
    if round(num(mms)) != int(approx):
        raise ExtractError("table and text disagree on potholes repaired to MMS")
    claims.append(led.base(
        TAMP, id="hamilton-potholes-repaired-to-mms",
        statement=f"Hamilton repaired {mms} percent of potholes within the time the provincial Minimum Maintenance "
                  f"Standards set for their size, depth and road class, against a target of 100 percent, according to "
                  f"{TAMP_DOC}.",
        value=num(mms), unit="percent of potholes repaired within the standard's time", period="current performance stated June 2022",
        kind="response_time",
        method=f"Read from Table 21, Technical Levels of Service ('% potholes repaired to MMS standards {mms}%', target "
               f"100%); the plan's text says 'approximately {approx}% of potholes per the MMS size and depth within the "
               "required timeframe based on the functional class'.",
        confidence="provisional",
        caveats="The plan does not give the year or the number of potholes behind the share. The standards set a "
                "minimum; the plan notes that residents surveyed expected faster repair."))
    pr = num(tp.get(r"Maintenance Pothole Repair Per MMS \$([\d,]+)", "pothole repair budget"))
    claims.append(led.base(
        TAMP, id="hamilton-pothole-repair-budget",
        statement=f"Hamilton's transportation asset management plan of June 2022 lists pothole repair, done to the "
                  f"provincial Minimum Maintenance Standards, at {pr:,} Canadian dollars a year.",
        value=pr, unit=f"{CAD} a year", period="stated June 2022", kind="spending",
        method="Read from the road row 'Maintenance, Pothole Repair, Per MMS' of the plan's table of operations and "
               "maintenance activities and their yearly cost.",
        confidence="provisional", caveats="A planned yearly cost in the plan, not audited spending."))
    bl = num(tp.get(r"This back ?log represents nearly.{0,200}?\$([\d,]+) of deferred works that have accumulated over "
                    r"multiple decades", "backlog"))
    claims.append(led.base(
        TAMP, id="hamilton-renewal-backlog-2022",
        statement=f"Hamilton's transportation asset management plan of June 2022 puts the backlog of deferred road "
                  f"renewal work at nearly {bl:,} Canadian dollars.",
        value=bl, unit=CAD, period="2022", kind="backlog",
        method=f"Read from 'This back log represents nearly ${bl:,} of deferred works that have accumulated over "
               "multiple decades', describing the 2022 bar of the renewal forecast chart.",
        confidence="provisional",
        caveats="Identified from estimated condition or from age where condition was not available. A need estimate, "
                "not money budgeted or spent; the plan says it covers the road linear service area."))
    claims.append(led.base(
        TAMP, id="hamilton-road-pavement-replacement-value",
        statement=f"Hamilton's transportation asset management plan of June 2022 puts the replacement value of its road "
                  f"pavement, including curbs, at {sub_rv} billion Canadian dollars.",
        value=sub_rv, unit="billion Canadian dollars", period="inventory as of January 2022", kind="policy",
        method="Read from the road pavement subtotal row of Table 5.",
        confidence="provisional", caveats="A valuation, not spending; the plan rates its confidence in the replacement "
                                          "values as low."))

    # ---- Summary of assets, 2025 -------------------------------------------------------------------------
    sm = led.arc(SUM)
    rv, per_year, total = sm.groups(r"\$([\d.]+)B \d+ \d+% \d+% \d+% \$([\d.]+)M \$([\d.]+)B Transportation- Roads",
                                    "roads row")
    if abs(num(per_year) * 10 / 1000 - num(total)) > 0.05:
        raise ExtractError("per-year gap times ten does not give the ten-year gap")
    claims.append(led.base(
        SUM, id="hamilton-roads-funding-gap-per-year-2025",
        statement=f"Hamilton's 2025 summary of assets puts the funding gap for its roads at {per_year} million Canadian "
                  f"dollars a year, or {total} billion over ten years.",
        value=num(per_year), unit="million Canadian dollars a year", period="ten years from 2025", kind="backlog",
        method=f"Read from the 'Transportation- Roads' row (replacement value ${rv}B; funding gap per year "
               f"${per_year}M; over ten years ${total}B); ten times the yearly gap gives the ten-year figure.",
        confidence="provisional",
        caveats="The summary rates its data confidence for the roads figures as low. A gap between need and planned "
                "funding, not money spent. The summary's average condition column did not come through as text."))

    # ---- City Auditor's Roads Value for Money audit release, July 2021 -----------------------------------
    vf = led.arc(VFM)
    vf.require(r"Published July 08, 2021", "release date")
    spent = vf.get(r"\$(\d+\.\d) million has been spent on rehabilitation and reconstruction of City road "
                   r"infrastructure in the past five years", "five-year spend")
    years = int(vf.get(r"At its current rate, it would take (\d+) years to recycle the roads network through the "
                       r"current reconstruction approach", "recycle years"))
    aud = "From the City's release on the Office of the City Auditor's Roads Value for Money audit (July 2021); the full report was not archived."
    claims.append(led.base(
        VFM, id="hamilton-road-rehab-spend-five-years-2021",
        statement=f"Hamilton spent {spent} million Canadian dollars on rehabilitating and reconstructing city roads in "
                  "the five years before the City Auditor's July 2021 roads audit.",
        value=num(spent), unit="million Canadian dollars", period="five years to 2021", kind="spending",
        method=f"Read from the release's quick facts: '${spent} million has been spent on rehabilitation and "
               "reconstruction of City road infrastructure in the past five years'.",
        confidence="provisional", caveats=aud + " The release does not name the five years."))
    claims.append(led.base(
        VFM, id="hamilton-road-renewal-cycle-2021",
        statement=f"At its 2021 rate of reconstruction, Hamilton would take {years} years to renew its whole road "
                  "network, according to the City Auditor's roads audit.",
        value=years, unit="years to renew the network at the current rate", period="2021", kind="backlog",
        method=f"Read from the release's quick facts: 'it would take {years} years to recycle the roads network "
               "through the current reconstruction approach'.",
        confidence="provisional", caveats=aud + " An implied renewal cycle, not a measured backlog."))

    # ---- Road and sidewalk maintenance page; March 2025 release -------------------------------------------
    pg = led.arc(PAGE)
    lo, hi = pg.groups(r"On average, the City responds to between ([\d,]+) and ([\d,]+) road repairs each year", "repairs")
    ft = led.arc(FT25)
    ft.require(r"Published March 14, 2025", "release date")
    ft.require(rf"Each year, crews typically complete between {lo} and {hi} road repairs", "release repeats the range")
    claims.append(led.base(
        PAGE, id="hamilton-road-repairs-per-year",
        statement=f"Hamilton's road crews complete between {lo} and {hi} road repairs a year on average, according to "
                  "the city's road and sidewalk maintenance page.",
        value=f"{lo} to {hi}", unit="road repairs a year", period="stated December 2026 (also March 2025)",
        kind="program_output",
        method=f"Read from 'On average, the City responds to between {lo} and {hi} road repairs each year'; the City's "
               "March 2025 release on freeze-thaw damage gives the same range.",
        confidence="provisional",
        caveats="A rounded range, not a yearly count, and road repairs include more than potholes. A count of work "
                "done, not of requests or of road condition."))

    # ---- 2025 budget and financing plan -------------------------------------------------------------------
    b5 = led.arc(B25)
    lane = num(b5.get(r"Hamilton's right-of-way infrastructure is approximately ([\d,]+\.\d+) lane kms of roadway",
                      "lane km"))
    claims.append(led.base(
        B25, id="hamilton-lane-km-2025",
        statement=f"Hamilton's 2025 budget and financing plan describes its right-of-way infrastructure as "
                  f"approximately {lane} lane kilometres of roadway.",
        value=lane, unit="lane km of roadway", period=2025, kind="policy",
        method="Read from the Transportation Division's description in the 2025 budget and financing plan.",
        confidence="provisional",
        caveats="The road and sidewalk maintenance page rounds the same network to 6,500 lane km; the asset plan's "
                "Table 5 gives a similar total in km without saying whether it counts lanes."))

    # ---- MBNCanada 2021 performance report (copy published by the City of Windsor) ------------------------
    mb = led.arc(MBN)
    mb.require(r"ROAD405 - Percent of Paved Lane Km Where the Condition is Rated as Good to Very Good", "ROAD405")
    blk = mb.get(r"ROAD405 - Percent of Paved Lane Km Where the Condition is Rated as Good to Very Good(.{0,900}?)"
                 r"MBN Canada Performance Report", "ROAD405 block")
    head = re.search(r"CAL DUR HAL HAM LON NIAG REG SUD WAT WIND WINN YORK MEDIAN", blk)
    r21 = re.search(r"2021 ((?:\d+% ){12}\d+%)", blk)
    if not head or not r21:
        raise ExtractError("ROAD405 table not found")
    cols = head.group(0).split()
    good = int(r21.group(1).split()[cols.index("HAM")].rstrip("%"))
    mbn = ("From the Municipal Benchmarking Network Canada's 2021 performance report, in a copy published by the "
           "City of Windsor; the network compiles each member's own figures.")
    claims.append(led.base(
        MBN, id="hamilton-mbn-good-share-2021",
        statement=f"Hamilton rated {good} percent of its paved lane kilometres good to very good in 2021, as reported "
                  "to the Municipal Benchmarking Network Canada.",
        value=good, unit="percent of paved lane km rated good to very good", period=2021, kind="measured_condition",
        condition_index=dict(name="MBNCanada ROAD405, percent of paved lane km where the condition is rated good to "
                                  "very good", scale="percent of paved lane km",
                             survey_year="2021 (as reported; the underlying survey year is not stated)",
                             network_share_surveyed="not stated",
                             survey_method="each municipality's own rating; the report says municipalities may use "
                                           "different approaches"),
        method="Read from the HAM column of the 2021 row of the ROAD405 table.",
        confidence="provisional",
        caveats=mbn + " Good to very good means no action needed beyond minor surface maintenance. The report warns "
                      "that municipalities rate roads differently, so the share is not comparable across members; "
                      "the same table gives Hamilton the same share in 2019 and 2020."))
    cblk = mb.get(r"ROAD307T - Total Cost for Paved Roads per Paved Lane Km \(Hard Top\)(.{0,1500}?)MBN Canada "
                  r"Performance Report", "ROAD307T block")
    ch = re.search(r"CAL HAM LON REG SUD WIND WINN MEDIAN", cblk)
    c21 = re.search(r"2021 ((?:\$[\d,]+ ){7}\$[\d,]+)", cblk)
    if not ch or not c21:
        raise ExtractError("ROAD307T table not found")
    cost = num(c21.group(1).split()[ch.group(0).split().index("HAM")])
    claims.append(led.base(
        MBN, id="hamilton-mbn-paved-cost-per-lane-km-2021",
        statement=f"Hamilton's total cost for paved roads was {cost:,} Canadian dollars per paved lane kilometre in "
                  "2021, as reported to the Municipal Benchmarking Network Canada.",
        value=cost, unit="Canadian dollars per paved lane km", period=2021, kind="spending",
        method="Read from the HAM column of the 2021 row of the single-tier ROAD307T table.",
        confidence="provisional",
        caveats=mbn + " Includes operating costs and amortization of capital for paved road maintenance, excluding "
                      "traffic management, bridges, roadside and winter maintenance; the report notes that "
                      "Hamilton's figure includes laneways."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

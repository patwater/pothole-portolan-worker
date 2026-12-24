#!/usr/bin/env python3
"""Extract behavior for Melbourne: derive claims from archived copies in sources/.

The City of Melbourne's own sources (its road management plan and the council page for it) and the
statewide Local Government Performance Reporting Framework dataset could not be fetched: the council's
hosts answered 403 and data.gov.au disallows this bot in robots.txt. What is archived is the Victorian
Auditor-General's Office (VAGO), in two audits.

Maintaining State-Controlled Roadways (tabled 22 June 2017) covers the arterial roads VicRoads manages,
which carry most traffic through the city. It gives each of VicRoads' seven regions the change in
cracking, roughness and rutting between 2005-06 and 2015-16, and the 2015-16 pavement funding per
region; two of the seven regions are metropolitan (Metropolitan North West and Metropolitan South East).
It also reproduces VicRoads' hazard table, which sets the size at which a pothole must be repaired.

Maintaining Local Roads (March 2021) audited five councils, none of them the City of Melbourne. It gives
one statewide condition figure from the reporting framework (the average share of councils' sealed roads
above their intervention level) and one note on the City of Melbourne's reported spending, which is a
percentage of expected costs rather than money and so is kept in notes, not the ledger.

The VAGO dashboard page carries only the report's summary text and yields no claim.

A second fetch (2026-12-17) archived two dataset pages from the Victorian government data directory:
the performance reporting framework dataset and the City of Melbourne's customer service requests
dataset. Both are catalogue pages that describe a downloadable file (an XLSX of the framework's
2021-26 data; a CSV, JSON and XLS of the council's requests); neither holds a figure, and the files
themselves were not archived. They are read here only to confirm what they describe, and they inform
the dossier's account of the data regime.

Run with: python3 -I scripts/extract_melbourne.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, run  # noqa: E402

SLUG = "melbourne"
AUD = "million Australian dollars"
REGIONS = ("Metropolitan North West", "Metropolitan South East")
REGION_SCOPE = ("Covers the arterial roads VicRoads manages in this region, not council-managed local roads. "
                "The audit does not list which council areas each metropolitan region covers, so the figure "
                "describes part of metropolitan Melbourne's state network, not the City of Melbourne alone.")


def slugify(region):
    return "metro-nw" if region.endswith("North West") else "metro-se"


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Maintaining State-Controlled Roadways (VAGO, 2017) --------------------------------------
    s = led.arc("vago-state-roadways")
    s.require(r"Maintaining State-Controlled Roadways Tabled: 22 June 2017", "title and tabling date")
    s.require(r"VicRoads collects information on road pavement condition through a pavement condition survey "
              r"\(PCS\)\. The key indicators the PCS measures are road surface roughness, rutting, and cracking\. "
              r"It surveys the entire network every two years\.", "survey description")
    s.require(r"collects data using laser technology", "survey method")
    s.require(r"The two metropolitan regions have had a considerable decline in road pavement conditions since 2015",
              "metropolitan decline")
    table = (r"Region Cracking \(per cent\) Roughness \(per cent\) Rutting \(per cent\) Eastern 118 23 –17 "
             r"Northern 79 31 50 North Eastern 73 11 0 South Western 143 36 80 Western 42 29 0 "
             r"Metropolitan North West (–?\d+) (–?\d+) (–?\d+) Metropolitan South East (–?\d+) (–?\d+) (–?\d+) "
             r"Statewide 86 43 25")
    nw_c, nw_r, nw_u, se_c, se_r, se_u = (int(x.replace("–", "-")) for x in s.groups(table, "condition change table"))
    s.require(r"change from 2005–06 to 2015–16 Region Cracking", "table period")
    change = {REGIONS[0]: (nw_c, nw_r), REGIONS[1]: (se_c, se_r)}
    rutting = {REGIONS[0]: nw_u, REGIONS[1]: se_u}
    for region in REGIONS:
        cracking, roughness = change[region]
        for metric, value in (("cracking", cracking), ("roughness", roughness)):
            claims.append(led.base(
                "vago-state-roadways", id=f"vic-{slugify(region)}-{metric}-change-2006-2016",
                statement=f"On VicRoads' arterial roads in its {region} region, {metric} changed by {value} per cent "
                          "between 2005-06 and 2015-16, according to the Victorian Auditor-General.",
                value=value, unit="per cent change", period="2005-06 to 2015-16", kind="measured_condition",
                condition_index=dict(
                    name=f"VicRoads pavement condition survey, {metric}",
                    scale=f"percentage change in the {metric} measure between 2005-06 and 2015-16; the audit does "
                          "not state the base measure or how the regional figure is averaged",
                    survey_year="2005-06 to 2015-16",
                    network_share_surveyed=100,
                    survey_method="VicRoads' contracted laser survey of roughness, rutting and cracking, covering "
                                  "the whole VicRoads network every two years"),
                method="Read from the audit's table of percentage change in cracking, roughness and rutting from "
                       "2005-06 to 2015-16 by VicRoads region (\"Source: VAGO, using data provided by VicRoads\").",
                confidence="provisional",
                caveats=REGION_SCOPE + f" A positive change is a worsening. Rutting changed by {rutting[region]} "
                        "per cent in the same region over the same period."))

    s.require(r"Potholes in traffic lane of a sealed pavement greater than 300 mm in diameter and greater than "
              r"100 mm deep", "pothole hazard threshold")
    claims.append(led.base(
        "vago-state-roadways", id="vicroads-pothole-hazard-size-2017",
        statement="VicRoads' road management plan, as reproduced in the 2017 audit, treats a pothole in the traffic "
                  "lane of a sealed road as a hazard needing a set response once it is more than 300 mm across and "
                  "more than 100 mm deep.",
        value=300, unit="millimetres in diameter", period="2017", kind="policy",
        method="Read from the audit's reproduction of VicRoads' hazard and response table, row \"Potholes in traffic "
               "lane of a sealed pavement greater than 300 mm in diameter and greater than 100 mm deep\".",
        confidence="provisional",
        caveats="Applies to VicRoads' arterial roads, not to the City of Melbourne's local roads, whose own road "
                "management plan could not be fetched. Response times in the table vary by road category; the "
                "plan may have been revised since 2017."))

    total = s.get(r"VicRoads maintenance expenditure by category, 2015–16 Asset type 2015–16 \$'000 Proportion of "
                  r"expenditure \(per cent\) Pavements (\d+ \d+) 56", "pavement maintenance spend")
    pav = int(total.replace(" ", "")) / 1000
    claims.append(led.base(
        "vago-state-roadways", id="vicroads-pavement-maintenance-2015-16",
        statement=f"VicRoads spent about {round(pav, 3)} million Australian dollars maintaining road pavements statewide "
                  "in 2015-16, 56 per cent of its road maintenance spending.",
        value=round(pav, 3), unit=AUD, period="2015-16", kind="spending",
        method="Read from the audit's table of VicRoads maintenance expenditure by category, 2015-16, row "
               "\"Pavements\", given in thousands of dollars.",
        confidence="provisional",
        caveats="Statewide, across all seven VicRoads regions; nominal dollars. The audit says maintenance funding "
                "fell by almost 60 per cent in real terms from 2010-11."))

    fund = s.groups(r"Value of road pavement by region 2015–16 Regions Funding \(\$'000s\) Written-down value "
                    r"\(\$'000s\) Funding as a proportion of written‑down value \(per cent\) Metropolitan North West "
                    r"(\d+ \d+) \d+ \d+ \d+ [\d.]+ Metropolitan South East (\d+ \d+) ", "regional pavement funding")
    for region, raw in zip(REGIONS, fund):
        v = int(raw.replace(" ", "")) / 1000
        claims.append(led.base(
            "vago-state-roadways", id=f"vic-{slugify(region)}-pavement-funding-2015-16",
            statement=f"VicRoads funded about {round(v, 3)} million Australian dollars of pavement maintenance in its "
                      f"{region} region in 2015-16.",
            value=round(v, 3), unit=AUD, period="2015-16", kind="spending",
            method="Read from the audit's table of value of road pavement by region, 2015-16, column \"Funding "
                   "($'000s)\".",
            confidence="provisional",
            caveats=REGION_SCOPE + " Nominal dollars."))

    # ---- Maintaining Local Roads (VAGO, 2021) -------------------------------------------------------
    lr = led.arc("vago-local-roads-2021")
    lr.require(r"Maintaining Local Roads", "title")
    lr.require(r"Victoria has over 132 000 kilometres of local roads, making up 87 per cent of the state's total "
               r"road network", "network context")
    avg = int(lr.get(r"LGPRF data from 2014–15 to 2019–20 shows that, on average, councils had (\d+) per cent of their "
                     r"sealed roads above intervention level", "statewide average above intervention"))
    lr.require(r"The renewal intervention level is the road condition when resealing is required", "definition")
    claims.append(led.base(
        "vago-local-roads-2021", id="vic-councils-sealed-above-intervention-2015-2020",
        statement=f"From 2014-15 to 2019-20, Victorian councils on average had {avg} per cent of their sealed local "
                  "roads above the intervention level at which they set renewal, according to the Auditor-General's "
                  "reading of the statewide performance reporting data.",
        value=avg, unit="per cent of sealed local roads", period="2014-15 to 2019-20", kind="measured_condition",
        condition_index=dict(
            name="LGPRF sealed local roads maintained to condition standards (share above renewal intervention level)",
            scale="per cent of a council's sealed local roads above its own renewal intervention level",
            survey_year="2014-15 to 2019-20",
            network_share_surveyed="not stated",
            survey_method="each council's own condition data against an intervention level each council sets"),
        method="Read from the audit's statement on LGPRF data (\"on average, councils had 4 per cent of their sealed "
               "roads above intervention level\").",
        confidence="provisional",
        caveats="An average across all Victorian councils, not the City of Melbourne's figure. Each council sets its "
                "own intervention level, so shares are not comparable between councils."))

    # ---- Data directory pages (2026-12-17): catalogue entries only, no figures ---------------------
    kyc = led.arc("lgprf-dataset-data-vic")
    kyc.require(r"The Local Government Performance Reporting Framework \(LGPRF\) is a mandatory system of performance "
                r"reporting for all Victorian councils", "framework description")
    kyc.require(r"Local Government Performance Reporting - Full Data Set 2021-26", "framework data file")
    csr = led.arc("com-customer-service-requests")
    csr.require(r"Organisation City of Melbourne", "requests dataset publisher")
    csr.require(r"This dataset only contains a subset of the received requests as it is extracted from one of several "
                r"customer requests systems", "requests dataset scope")

    if not lr.match(r"Melbourne City Council, which spent 492 per cent more than total expected network costs",
                    "City of Melbourne spending note"):
        raise ExtractError("the City of Melbourne note on spending is missing")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

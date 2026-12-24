#!/usr/bin/env python3
"""Extract behavior for Johannesburg: derive claims from archived copies in sources/.

Only two of Johannesburg's eleven listed sources were archived. The Johannesburg Roads Agency's
(JRA) integrated reports, performance reports and State of Joburg's Road Network paper could not be
fetched (robots.txt unreadable on three attempts), and the city's annual report, citizens' version,
oversight report and financial statements returned 404. So the figures here come from one source:
a Daily Maverick article of 17 March 2026, produced by Our City News, which quotes the JRA and its
spokesperson. Every claim is provisional.

The other archived source, the Auditor-General's briefing to Parliament's SCOPA on the city's
2024-25 audit outcome (29 May 2026), describes the city's audit outcomes and names the JRA among
the municipal entities, but its text gives no road, pothole or JRA figure: the entity outcomes are
shown by colour, which pdftotext does not carry. It is used in the dossier's prose only.

The JRA's budget figures are in rand, which the kind_units check does not yet read as a currency
(proposal 2026-12-13-001); they are built here and held back by extract_common.

Run with: python3 -I scripts/extract_johannesburg.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "johannesburg"
DM = "dm-hole-story-2026"
DOC = "a Daily Maverick article of 17 March 2026 (produced by Our City News) quoting the Johannesburg Roads Agency"
ZAR = "million rand"
PRESS = "Reported by the press from the JRA's own figures; no JRA report was archived. "


def build(root):
    led = Ledger(root, SLUG)
    claims = []
    d = led.arc(DM)
    d.require(r"The hole story: The facts and figures of Joburg's pothole problem", "article title")

    per_week = num(d.get(r"In Johannesburg the JRA says more than ([\d,]+) potholes are reported per week through its various "
                         r"reporting channels", "reports per week"))
    claims.append(led.base(
        DM, id="jhb-pothole-reports-per-week-2026",
        statement=f"The Johannesburg Roads Agency says it receives more than {per_week:,} pothole reports (requests) a week "
                  "through its reporting channels, as reported in 2026.",
        value=per_week, unit="pothole reports a week", period="2026", kind="reported_demand",
        method=f"Read from {DOC} ('the JRA says more than 980 potholes are reported per week through its various reporting "
               "channels').",
        confidence="provisional",
        caveats=PRESS + "A lower bound ('more than') with no period stated for the average. A count of what residents report, "
                "which depends on how readily they use the JRA's channels; it is not a measure of the roads."))

    reported, fixed = (num(x) for x in d.groups(
        r"Figures from July to December last year show that ([\d,]+) potholes were reported to the JRA, with ([\d,]+) fixed",
        "July to December figures"))
    d.require(r"These figures do not include the potholes reported on the Discovery app and fixed by the Pothole Patrol teams",
              "Pothole Patrol exclusion")
    if not fixed < reported:
        raise ExtractError("fixed is not below reported")
    excl = ("The figures exclude potholes reported on the Discovery app and fixed by the Pothole Patrol teams, a separate "
            "privately funded programme. 'Last year' in an article of March 2026 is read as 2025. ")
    claims.append(led.base(
        DM, id="jhb-potholes-reported-jul-dec-2025",
        statement=f"Residents filed {reported:,} pothole reports (requests) with the Johannesburg Roads Agency from July to "
                  "December 2025.",
        value=reported, unit="pothole reports", period="2025-07 to 2025-12", kind="reported_demand",
        method=f"Read from {DOC} ('Figures from July to December last year show that 23,572 potholes were reported to the JRA').",
        confidence="provisional",
        caveats=PRESS + excl + "A count of reports, not of distinct potholes and not a measure of the roads; it depends on how "
                "readily residents report."))
    claims.append(led.base(
        DM, id="jhb-potholes-fixed-jul-dec-2025",
        statement=f"The Johannesburg Roads Agency fixed {fixed:,} potholes from July to December 2025.",
        value=fixed, unit="potholes fixed", period="2025-07 to 2025-12", kind="program_output",
        method=f"Read from {DOC} ('with 20,302 fixed').",
        confidence="provisional",
        caveats=PRESS + excl + "The article does not say whether the potholes fixed are the same ones reported in the period, "
                "or whether a fix is temporary or permanent."))

    total, surfaced, gravel = (num(x) for x in d.groups(
        r"part of the City's ([\d,]+)km road network, of which ([\d,]+)km are surfaced and ([\d,]+)km are gravel roads",
        "road network"))
    if surfaced + gravel != total:
        raise ExtractError(f"surfaced {surfaced} + gravel {gravel} is not {total}")
    for key, value, label in (("total", total, "a road network of"), ("surfaced", surfaced, "surfaced roads totalling"),
                              ("gravel", gravel, "gravel roads totalling")):
        claims.append(led.base(
            DM, id=f"jhb-road-network-{key}-km",
            statement=f"The Johannesburg Roads Agency maintains {label} {value:,} kilometres, as reported in 2026.",
            value=value, unit="kilometres of road", period="2026", kind="policy",
            method=f"Read from {DOC} ('the City's 13,599km road network, of which 12,431km are surfaced and 1,168km are gravel "
                   "roads'); surfaced and gravel sum to the total.",
            confidence="provisional",
            caveats=PRESS + "The size of the network the JRA is responsible for, not a measure of its condition. National "
                    "roads, which Sanral maintains, are not included."))

    years = d.get(r"conducts a Visual Road Condition Index \(VCI\) every (three|\d+) years", "VCI interval")
    years_n = {"three": 3}.get(years) or num(years)
    claims.append(led.base(
        DM, id="jhb-vci-interval-years",
        statement=f"Johannesburg assesses its roads and bridges by a Visual Road Condition Index (VCI) every {years_n} years, the "
                  "JRA's spokesperson said in 2026.",
        value=years_n, unit="years between condition assessments", period="2026", kind="policy",
        method=f"Read from {DOC}, quoting the JRA's spokesperson ('the City conducts a Visual Road Condition Index (VCI) every "
               "three years').",
        confidence="provisional",
        caveats=PRESS + "No VCI result, scale or survey year was archived."))
    life = num(d.get(r"in general South African roads have a (\d+)-year lifespan", "road lifespan"))
    claims.append(led.base(
        DM, id="jhb-road-lifespan-years",
        statement=f"The Johannesburg Roads Agency says South African roads generally have a {life}-year lifespan with regular "
                  "maintenance, as reported in 2026.",
        value=life, unit="years", period="2026", kind="policy",
        method=f"Read from {DOC} ('The JRA says that in general South African roads have a 25-year lifespan').",
        confidence="provisional", caveats=PRESS + "A general design life, not a measure of Johannesburg's roads."))

    budget, pothole = (float(x) for x in d.groups(
        r"The JRA has a budget of R([\d.]+)-million in the 2025/26 financial year for ageing road infrastructure, of which "
        r"R([\d.]+)-million is dedicated to pothole repairs", "JRA budget"))
    for key, value, what in (("ageing-infrastructure", budget, "for ageing road infrastructure"),
                             ("pothole-repairs", pothole, "for pothole repairs")):
        value = int(value) if value == int(value) else value
        claims.append(led.base(
            DM, id=f"jhb-jra-budget-{key}-2025-26",
            statement=f"The Johannesburg Roads Agency has a budget of {value} million rand {what} in the 2025/26 financial year.",
            value=value, unit=ZAR, period="2025/26", kind="spending",
            method=f"Read from {DOC} ('a budget of R912.8-million ... of which R149-million is dedicated to pothole repairs').",
            confidence="provisional", caveats=PRESS + "A budget, not money spent. Rand; no conversion."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

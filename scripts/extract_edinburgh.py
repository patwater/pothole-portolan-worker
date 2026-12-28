#!/usr/bin/env python3
"""Extract behavior for Edinburgh: derive claims from archived copies in sources/.

The City of Edinburgh Council is the roads authority for the city's local network. Its committee papers
(the transport asset management plan, the road asset management plan, the capital delivery priorities
reports and the annual performance report) could not be fetched, because the council's democracy site
refused the robots.txt request. Four council documents were archived: the April 2025 news release on the
2025/26 roads capital programme, which also gives the area of carriageway and footway treated in 2024/25;
the road and pavement problem page, which gives the inspection and repair categories; the 2026-36 capital
strategy; and the council's LGBF environment bulletin for 2024/25, whose road condition figures are in
charts with no extractable numbers. The 2016 Audit Scotland and Accounts Commission follow-up report
gives the national survey's coverage and Scotland-wide condition shares, not Edinburgh's.

Not written: the LGBF bulletin says only, in words, that road condition declined for A, B and C roads and
improved for unclassified roads in 2024/25; the news release says the council's Road Condition Indicator
improved in 2024/25 without a figure; the 2016 audit supplement and the 2018 impact report give no
Edinburgh figure (the impact report notes that the council had not considered the 2016 report at
committee).

Run with: python3 -I scripts/extract_edinburgh.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num, run  # noqa: E402

SLUG = "edinburgh"
NEWS = "edinburgh-investing-millions-news"
PAGE = "edinburgh-report-road-problem"
CAP = "edinburgh-capital-strategy-2026-36"
AUD = "edinburgh-audit-scotland-roads-2016"


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Council news release, 4 April 2025: capital delivery priorities for 2025/26 -----------------
    n = led.arc(NEWS)
    n.require(r"Published: April 4th 2025", "publication date")
    total = num(n.get(r"Capital Delivery Priorities for 2025/26 spreads the capital budget of £(\d+\.\d+)m across six "
                      r"different work streams", "capital budget"))
    parts = {}
    for key, pat in (("cw_fw", r"Carriageways and footways will receive £(\d+\.\d+)m"),
                     ("lighting", r"Street lighting and traffic signals have £(\d+\.\d+)m"),
                     ("structures", r"Road structures take £(\d+\.\d+)m"),
                     ("operations", r"Our road operations will get £(\d+\.\d+)m"),
                     ("other", r"Other asset management and miscellaneous spending amounts to £(\d+(?:\.\d+)?)m")):
        parts[key] = num(n.get(pat, key))
    if abs(sum(parts.values()) - total) > 0.0015:
        raise ExtractError(f"work streams {parts} do not sum to {total}")
    claims.append(led.base(
        NEWS, id="edi-roads-capital-budget-2025-26",
        statement=f"The City of Edinburgh Council's roads and infrastructure capital budget for 2025-26 is £{total} million, "
                  "spread across its work streams.",
        value=total, unit="million GBP", period="2025-26 (financial year)", kind="spending",
        method=f"Read from the council's news release of 4 April 2025: 'spreads the capital budget of £{total}m across six "
               "different work streams'; the five work stream figures in the release sum to it.",
        confidence="provisional",
        caveats="A budget agreed by committee, not money spent. The release counts six work streams but gives five figures."))
    claims.append(led.base(
        NEWS, id="edi-carriageway-footway-capital-2025-26",
        statement=f"The City of Edinburgh Council allocated £{parts['cw_fw']} million of its 2025-26 roads capital budget to "
                  "carriageways and footways.",
        value=parts["cw_fw"], unit="million GBP", period="2025-26 (financial year)", kind="spending",
        method=f"Read from the news release: 'Carriageways and footways will receive £{parts['cw_fw']}m'.",
        confidence="provisional", caveats="A budget allocation, not money spent; carriageways and footways together."))
    cw_area, fw_area = (num(x) for x in n.groups(
        r"An extra £12\.5m of funding was also agreed last year, with a record ([\d,]+)m2 of carriageways and ([\d,]+)m2 of "
        r"footways receiving treatment in that period", "area treated"))
    for cid, v, label in (("edi-carriageway-area-treated-2024-25", cw_area, "carriageway"),
                          ("edi-footway-area-treated-2024-25", fw_area, "footway")):
        claims.append(led.base(
            NEWS, id=cid,
            statement=f"The City of Edinburgh Council treated {v:,} square metres of {label} in 2024-25, according to its "
                      "April 2025 news release.",
            value=v, unit=f"square metres of {label} treated", period="2024-25 (financial year, as 'last year' in the release)",
            kind="program_output",
            method=f"Read from the news release: 'a record {cw_area:,}m2 of carriageways and {fw_area:,}m2 of footways receiving "
                   "treatment in that period', the period being the year in which an extra £12.5m was agreed.",
            confidence="provisional",
            caveats="The release does not say which treatments (strengthening, resurfacing or surface treatment) make up the "
                    "area, and 'last year' is read as the 2024-25 financial year."))

    # ---- Council page: report damage to a road or pavement ----------------------------------------
    p = led.arc(PAGE)
    p.require(r"Report damage to a road or pavement", "page title")
    p.require(r"Most pothole repairs will be made with a temporary or semi-permanent material", "repair material")
    words = {"five": 5}
    insp = p.get(r"an inspector will visit the location to assess it within (\w+) working days", "inspection time")
    if insp not in words:
        raise ExtractError(f"inspection time {insp!r} not a known number word")
    claims.append(led.base(
        PAGE, id="edi-inspection-target-working-days",
        statement=f"The City of Edinburgh Council says an inspector will assess a reported road or pavement problem within "
                  f"{words[insp]} working days.",
        value=words[insp], unit="working days", period="stated December 2026", kind="policy",
        method=f"Read from the council's report page: 'an inspector will visit the location to assess it within {insp} working "
               "days, excluding public holidays'.",
        confidence="provisional",
        caveats="A stated timescale, not a measured one. The page says inspections and repairs may take longer at busy times."))
    c1 = int(p.get(r"Category 1 . critical risk, repaired within (\d+) hours", "category 1"))
    c2 = p.get(r"Category 2 . high risk, repaired within (\w+) working days", "category 2")
    c3 = int(p.get(r"Category 3 . medium risk\. It can take up to (\d+) working days for a repair during busy periods", "category 3"))
    p.require(r"Category 4 . low risk, no specific timescale for repair", "category 4")
    if c2 not in words:
        raise ExtractError(f"category 2 time {c2!r} not a known number word")
    for cid, v, unit, text in (
            ("edi-category-1-repair-hours", c1, "hours", f"Category 1 defects, a critical risk, within {c1} hours"),
            ("edi-category-2-repair-working-days", words[c2], "working days",
             f"Category 2 defects, a high risk, within {words[c2]} working days"),
            ("edi-category-3-repair-working-days", c3, "working days",
             f"Category 3 defects, a medium risk, within up to {c3} working days during busy periods")):
        claims.append(led.base(
            PAGE, id=cid,
            statement=f"The City of Edinburgh Council says it repairs {text}.",
            value=v, unit=unit, period="stated December 2026", kind="policy",
            method="Read from the list of risk categories on the council's report page (Category 1 critical, repaired within "
                   f"{c1} hours; Category 2 high, within {c2} working days; Category 3 medium, up to {c3} working days in busy "
                   "periods; Category 4 low, no timescale; Category 5 no action).",
            confidence="provisional",
            caveats="A stated timescale, not a measured repair time. Most pothole repairs are temporary or semi-permanent until "
                    "a permanent repair, which depends on budget."))

    # ---- Capital strategy 2026-36 ---------------------------------------------------------------
    k = led.arc(CAP)
    k.require(r"THE CAPITAL STRATEGY 2026-36", "title")
    roads = num(k.get(r"Investment in Roads and Transport Infrastructure \(including Tram Lifecycle renewals\) - £(\d+)m",
                      "roads and transport line"))
    claims.append(led.base(
        CAP, id="edi-roads-transport-capital-2026-36",
        statement=f"The City of Edinburgh Council's capital strategy includes £{roads} million for roads and transport "
                  "infrastructure, tram lifecycle renewals included, over 2026-36.",
        value=roads, unit="million GBP over ten years", period="2026-36", kind="spending",
        method=f"Read from paragraph 7.2 of the capital strategy: 'Investment in Roads and Transport Infrastructure (including "
               f"Tram Lifecycle renewals) - £{roads}m'.",
        confidence="provisional",
        caveats="A ten-year capital plan, not money spent, and it includes tram renewals and other transport assets."))

    # ---- Audit Scotland and the Accounts Commission, 2016: the national survey --------------------------
    a = led.arc(AUD)
    a.require(r"The Scottish Road Maintenance Condition Survey uses a traffic speed machine based survey", "survey method")
    a_share, bc_share, u_share = (int(x) for x in a.groups(
        r"(\d+) per cent of A class roads with the direction of travel changed in alternate years .*? (\d+) per cent of B and C "
        r"class roads with the remaining 50 per cent surveyed the following year.*? (\d+) per cent of unclassified roads are "
        r"surveyed in one direction each year", "survey coverage"))
    claims.append(led.base(
        AUD, id="edi-srmcs-unclassified-share-surveyed",
        statement=f"The Scottish Road Maintenance Condition Survey covers {u_share} percent of unclassified roads each year, "
                  f"against {a_share} percent of A roads and {bc_share} percent of B and C roads, according to Audit Scotland's 2016 report.",
        value=u_share, unit="percent of unclassified road length surveyed per year", period="2016 report", kind="policy",
        method=f"Read from paragraph 15 of the 2016 follow-up report: the survey covers '{a_share} per cent of A class roads', "
               f"'{bc_share} per cent of B and C class roads' and '{u_share} per cent of unclassified roads' each year.",
        confidence="provisional",
        caveats="The national survey design as Audit Scotland described it in 2016; Edinburgh's own coverage was not found, and "
                "the design may have changed since."))
    acc, scot = (int(x) for x in a.groups(
        r"declined slightly from \d+ per cent in acceptable condition in 2011/12 to (\d+) per cent in acceptable condition in "
        r"2014/15.*?the overall condition of council-maintained roads has remained stable at around (\d+) per cent", "national shares"))
    idx = {"name": "Scottish Road Maintenance Condition Survey, share of local road length in the green (acceptable) category",
           "scale": "green, acceptable; amber, some deterioration, to be investigated; red, to be considered for maintenance",
           "survey_year": "2014-15", "network_share_surveyed": NOT_STATED,
           "survey_method": f"SCANNER traffic-speed machine survey, run for councils by a contractor appointed by SCOTS, "
                            f"covering {a_share} percent of A roads, {bc_share} percent of B and C roads and {u_share} percent "
                            "of unclassified roads each year; the share of the network behind the figure is not stated"}
    nat = "A figure for all of Scotland's council roads, not for Edinburgh. Higher is better on this measure, the reverse of a red share. "
    claims.append(led.base(
        AUD, id="edi-scotland-unclassified-acceptable-2014-15",
        statement=f"Audit Scotland's 2016 report put {acc} percent of Scotland's unclassified council roads in acceptable "
                  "condition in 2014-15.",
        value=acc, unit="percent of road length", period="2014-15 (financial year)", kind="measured_condition",
        method=f"Read from paragraph 21: unclassified roads 'declined slightly from 62 per cent in acceptable condition in 2011/12 "
               f"to {acc} per cent in acceptable condition in 2014/15'.",
        confidence="provisional", caveats=nat + "Survey data compiled by SCOTS.", condition_index=idx))
    claims.append(led.base(
        AUD, id="edi-scotland-council-roads-acceptable-2014-15",
        statement=f"Audit Scotland's 2016 report put the share of Scotland's council-maintained roads in acceptable condition "
                  f"at around {scot} percent over 2011-12 to 2014-15.",
        value=scot, unit="percent of road length", period="2011-12 to 2014-15", kind="measured_condition",
        method=f"Read from paragraph 22: 'the overall condition of council-maintained roads has remained stable at around {scot} "
               "per cent over the period 2011/12 to 2014/15'.",
        confidence="provisional",
        caveats=nat + "An approximate figure for a four-year span. The report says councils ranged widely in 2014-15, and "
                      "Edinburgh's own bar in its chart could not be read from the archive.",
        condition_index=dict(idx, survey_year="2011-12 to 2014-15")))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

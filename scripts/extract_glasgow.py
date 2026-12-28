#!/usr/bin/env python3
"""Extract behavior for Glasgow: derive claims from archived copies in sources/.

Glasgow City Council is the roads authority for the local network. None of the council's own pages
could be fetched (its site refused the robots.txt request), so this version rests on three STV News
reports, which quote the council's annual road infrastructure condition report, a freedom of
information release on pothole reports and the council's 2026 investment announcement, and on two
national sources: Transport Scotland's 2023 statistics chapter on the road network, which gives the
Road Condition Indicator for Scotland's local authority roads as a whole, and the Audit Scotland and
Accounts Commission audits of 2011 and 2016, which name Glasgow only in passing. Every press figure
stays provisional: it is a reporter's account of a council document that was not archived.

Not written: the Transport Scotland EIR release covers trunk roads in the city centre and points to an
annex that was not archived; the 2011 audit's Glasgow figure is a winter maintenance overspend in
percent, not a pothole or pavement figure; the 2016 audit and its supplement give no Glasgow figure.

Run with: python3 -I scripts/extract_glasgow.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num, run  # noqa: E402

SLUG = "glasgow"
SHORT = "gla-stv-investment-shortfall"
COMPL = "gla-stv-17000-complaints"
INV = "gla-stv-119m-investment"
STS = "gla-scottish-transport-statistics-2023-ch4"
PRESS = ("A press report of a council document that was not archived; the figure is the reporter's account "
         "of it, not the council's own publication. ")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- STV News, 19 November 2023: the council's annual road infrastructure condition report ----------
    s = led.arc(SHORT)
    s.require(r"Investment in Glasgow's roads .falls short. by £11m, report finds", "headline")
    s.require(r"19 Nov 2023", "publication date")
    s.require(r"road infrastructure condition report", "report named")
    current = num(s.get(r"currently £(\d+(?:\.\d+)?)m is spent", "current spend"))
    rec, cw_now = (num(x) for x in s.groups(
        r"Officials recommend an annual investment of £(\d+(?:\.\d+)?)m in carriageways over five years, up from £(\d+(?:\.\d+)?)m",
        "carriageway recommendation"))
    steady = num(s.get(r"Spending £(\d+(?:\.\d+)?)m would maintain a .steady state.", "carriageway steady state"))
    if not cw_now < steady < rec:
        raise ExtractError(f"carriageway figures out of order: now {cw_now}, steady {steady}, recommended {rec}")
    claims.append(led.base(
        SHORT, id="gla-carriageway-steady-state-need-2023",
        statement=f"Glasgow's 2023 road infrastructure condition report, as reported by STV News, puts the annual carriageway "
                  f"investment needed to hold the network in a steady state at £{steady:g} million.",
        value=steady, unit="million GBP per year", period="2023 report (published November 2023)", kind="backlog",
        method=f"Read from the STV News report of 19 November 2023: 'Spending £{steady:g}m would maintain a steady state', in the "
               f"paragraph on carriageways that also gives the current £{cw_now:g}m and the recommended £{rec:g}m a year.",
        confidence="provisional",
        caveats=PRESS + "An annual need, not a backlog total. Carriageways only; the article's larger figures cover all road "
                        "infrastructure, including lighting, signals, structures and the Clyde Tunnel."))
    claims.append(led.base(
        SHORT, id="gla-carriageway-investment-2023",
        statement=f"Glasgow invested £{cw_now:g} million a year in carriageways at the time of its 2023 road infrastructure "
                  f"condition report, as reported by STV News.",
        value=cw_now, unit="million GBP per year", period="2023 report (published November 2023)", kind="spending",
        method=f"Read from the STV News report: officials recommend £{rec:g}m a year in carriageways 'up from £{cw_now:g}m'.",
        confidence="provisional", caveats=PRESS + "The article does not say which financial year the current figure is for."))
    claims.append(led.base(
        SHORT, id="gla-road-infrastructure-investment-2023",
        statement=f"Glasgow spent £{current:g} million a year on road infrastructure at the time of its 2023 condition report, "
                  "as reported by STV News.",
        value=current, unit="million GBP per year", period="2023 report (published November 2023)", kind="spending",
        method=f"Read from the STV News report: 'Almost £31m per year would be required to maintain a steady state ... but "
               f"currently £{current:g}m is spent'.",
        confidence="provisional",
        caveats=PRESS + "Covers all road infrastructure (carriageways, footways, lighting, signals, structures), not carriageways alone."))
    major, minor = (num(x) for x in s.groups(
        r"while (\d+(?:\.\d+)?)% show .major or structural deterioration. and (\d+(?:\.\d+)?)% have .minor deterioration",
        "footway condition"))
    s.require(r"over 81% of footways are in .good or fair condition", "footway good or fair share")
    if not 99 <= 81 + major + minor <= 100.5:
        raise ExtractError(f"footway shares do not come close to 100: 81+, {major}, {minor}")
    fw_index = {"name": "Footway condition categories in the council's road infrastructure condition report, as reported by STV News",
                "scale": "good or fair; minor deterioration such as cracking; major or structural deterioration",
                "survey_year": "not stated (report published November 2023)",
                "network_share_surveyed": NOT_STATED, "survey_method": NOT_STATED}
    claims.append(led.base(
        SHORT, id="gla-footway-major-deterioration-2023",
        statement=f"Glasgow's 2023 road infrastructure condition report, as reported by STV News, found {major} percent of "
                  "footways showing major or structural deterioration.",
        value=major, unit="percent of footways", period="2023 report (published November 2023)", kind="measured_condition",
        method=f"Read from the STV News report: 'over 81% of footways are in good or fair condition while {major}% show major or "
               f"structural deterioration and {minor}% have minor deterioration'; the three shares come to about 100.",
        confidence="provisional",
        caveats=PRESS + "Footways, not carriageways. The article does not say how or when the footways were surveyed, or "
                        "whether the shares are of length or of sections.",
        condition_index=fw_index))
    claims.append(led.base(
        SHORT, id="gla-footway-minor-deterioration-2023",
        statement=f"Glasgow's 2023 road infrastructure condition report, as reported by STV News, found {minor} percent of "
                  "footways with minor deterioration such as cracking.",
        value=minor, unit="percent of footways", period="2023 report (published November 2023)", kind="measured_condition",
        method=f"Read from the same sentence of the STV News report: '{minor}% have minor deterioration such as cracking'.",
        confidence="provisional", caveats=PRESS + "Footways, not carriageways. Survey method and coverage not stated.",
        condition_index=fw_index))
    over = num(s.get(r"potholes reports were over ([\d,]+)", "pothole reports in the shortfall article"))

    # ---- STV News, 13 June 2024: pothole reports from freedom of information requests --------------------
    c = led.arc(COMPL)
    c.require(r"13 Jun 2024", "publication date")
    c.require(r"Freedom of Information Requests \(FOI\)", "FOI basis")
    y24, y23, y22 = (num(x) for x in c.groups(
        r"Between April 2023 and February 2024, a total of ([\d,]+) pothole-related reports were made to the city council, "
        r"([\d,]+) between 2022 and 2023 and ([\d,]+) between 2021 and 2022", "report counts"))
    if y23 < over:
        raise ExtractError(f"2022-23 count {y23} is below the 'over {over}' in the November 2023 article")
    foi = ("Counts from freedom of information requests by a political party, as reported by STV News; the council's own "
           "release was not archived. Reports measure how much residents report, which depends on how easy reporting is and "
           "on the weather, and are not a measure of the roads. ")
    for cid, v, period, label in (
            ("gla-pothole-reports-2023-24-to-feb", y24, "April 2023 to February 2024", "between April 2023 and February 2024"),
            ("gla-pothole-reports-2022-23", y23, "2022-23 (as reported)", "between 2022 and 2023"),
            ("gla-pothole-reports-2021-22", y22, "2021-22 (as reported)", "between 2021 and 2022")):
        claims.append(led.base(
            COMPL, id=cid,
            statement=f"Glasgow City Council received {v:,} pothole-related reports, which are requests from residents, "
                      f"{label}, according to freedom of information figures reported by STV News.",
            value=v, unit="pothole-related reports", period=period, kind="reported_demand",
            method=f"Read from the STV News report of 13 June 2024: 'Between April 2023 and February 2024, a total of {y24:,} "
                   f"pothole-related reports were made to the city council, {y23:,} between 2022 and 2023 and {y22:,} between "
                   f"2021 and 2022'." + (f" The STV report of November 2023 put pothole reports at 'over {over:,}', consistent "
                                         "with this count." if v == y23 else ""),
            confidence="provisional",
            caveats=foi + ("Covers eleven months, not a full year. " if v == y24 else
                           "The article does not say whether 'between 2022 and 2023' is the April to March financial year. ")))
    budget = num(c.get(r"the carriageway maintenance budget was increased to £(\d+(?:\.\d+)?)m for 2023/24", "2023-24 budget"))
    claims.append(led.base(
        COMPL, id="gla-carriageway-maintenance-budget-2023-24",
        statement=f"Glasgow City Council increased its carriageway maintenance budget to £{budget:g} million for 2023-24, "
                  "a council spokesman told STV News.",
        value=budget, unit="million GBP", period="2023-24 (financial year)", kind="spending",
        method=f"Read from the council spokesman's quotation in the STV News report: 'the carriageway maintenance budget was "
               f"increased to £{budget:g}m for 2023/24'.",
        confidence="provisional", caveats=PRESS + "A budget, not audited spending."))
    projects = int(c.get(r"A total of (\d+) roads resurfacing projects across Glasgow were completed by March this year",
                         "resurfacing projects"))
    claims.append(led.base(
        COMPL, id="gla-resurfacing-projects-2023-24",
        statement=f"Glasgow City Council completed {projects} road resurfacing projects in 2023-24, by March 2024, a council "
                  "spokesman told STV News.",
        value=projects, unit="resurfacing projects", period="2023-24 (financial year, to March 2024)", kind="program_output",
        method=f"Read from the spokesman's quotation: 'A total of {projects} roads resurfacing projects across Glasgow were "
               "completed by March this year', in an article of June 2024.",
        confidence="provisional",
        caveats=PRESS + "A count of projects, not of length or area resurfaced; projects vary in size."))

    # ---- STV News, 20 February 2026: the council's three-year roads investment -------------------------
    i = led.arc(INV)
    i.require(r"Last updated Feb 20th, 2026", "publication date")
    total = num(i.get(r"Glasgow City Council will invest £(\d+)m over the next three years", "three-year total"))
    extra = num(i.get(r"An extra £(\d+)m has been allocated to for road carriageways", "extra for carriageways"))
    if extra >= total:
        raise ExtractError("carriageway extra is not part of the total")
    claims.append(led.base(
        INV, id="gla-roads-investment-three-year-2026",
        statement=f"Glasgow City Council plans to invest £{total:g} million in its road network over three years, including an "
                  f"extra £{extra:g} million for carriageways, as reported by STV News in February 2026.",
        value=total, unit="million GBP over three years", period="three years from 2026-27 (as reported)", kind="spending",
        method=f"Read from the STV News report of 20 February 2026: 'will invest £{total:g}m over the next three years' and "
               f"'An extra £{extra:g}m has been allocated to for road carriageways'.",
        confidence="provisional",
        caveats=PRESS + "A planned programme, not spending. It covers carriageways, footways, street lighting, drainage, "
                        "signals and structures. The article does not name the three financial years."))
    done = int(i.get(r"completed resurfacing work on (\d+) carriageways so far this financial year", "carriageways resurfaced"))
    claims.append(led.base(
        INV, id="gla-carriageways-resurfaced-2025-26-to-feb",
        statement=f"Glasgow City Council had completed resurfacing on {done} carriageways in 2025-26 by February 2026, as "
                  "reported by STV News.",
        value=done, unit="carriageways resurfaced", period="2025-26 (financial year, to 20 February 2026)", kind="program_output",
        method=f"Read from the STV News report: 'The local authority roads team has completed resurfacing work on {done} "
               "carriageways so far this financial year'.",
        confidence="provisional", caveats=PRESS + "Part of a year. A count of carriageways (streets or sections), not of length."))
    km = int(i.get(r"further resurfacing work being completed on around (\d+)km of Glasgow's roads by March 2027", "planned km"))
    claims.append(led.base(
        INV, id="gla-planned-resurfacing-km-to-march-2027",
        statement=f"Glasgow City Council plans further resurfacing on around {km} km of its roads by March 2027, as reported by "
                  "STV News in February 2026.",
        value=km, unit="km of road (planned)", period="to March 2027", kind="policy",
        method=f"Read from the STV News report: 'further resurfacing work being completed on around {km}km of Glasgow's roads by "
               "March 2027'.",
        confidence="provisional", caveats=PRESS + "A plan, not work done."))

    # ---- Transport Scotland, Scottish Transport Statistics 2023, chapter 4 ------------------------------
    t = led.arc(STS)
    t.require(r"Scottish Transport Statistics 2023", "title")
    t.require(r"amber - further investigation should be undertaken to establish if treatment is required\. red - the road has "
              r"deteriorated to the point at which it is likely repairs to prolong its future life should be undertaken", "bands")
    t.require(r"The SPI figures for Scotland in 2004-05 exclude Glasgow", "Glasgow note")
    a_share, all_share = (int(x) for x in t.groups(
        r"In 2022-23 the National Road Condition Indicator \(RCI\) showed (\d+)% of the local authority A road network may, "
        r"following more detailed examination, require some kind of maintenance .*?For the whole of the local authority network "
        r"\(all road categories\), about (\d+)% may similarly require", "national RCI"))
    rci = {"name": "Road Condition Indicator (RCI), the UK standard indicator used for Scotland's statutory road performance "
                   "indicator; share of length in the red and amber categories",
           "scale": "amber: further investigation should establish whether treatment is required; red: repairs to prolong "
                    "the road's life are likely to be needed",
           "survey_year": "2022-23", "network_share_surveyed": NOT_STATED,
           "survey_method": "not stated on the page; the chapter refers to its user guide"}
    scot = ("A figure for all of Scotland's local authority roads, not for Glasgow; the chapter's council-by-council tables "
            "are in a spreadsheet that was not archived. ")
    claims.append(led.base(
        STS, id="gla-scotland-la-a-road-rci-2022-23",
        statement=f"Transport Scotland's statistics put {a_share} percent of Scotland's local authority A road network in 2022-23 "
                  "in the category that may need some kind of maintenance after more detailed examination.",
        value=a_share, unit="percent of road length", period="2022-23 (financial year)", kind="measured_condition",
        method=f"Read from the Road Maintenance paragraph of Scottish Transport Statistics 2023, chapter 4: 'In 2022-23 the "
               f"National Road Condition Indicator (RCI) showed {a_share}% of the local authority A road network may ... require "
               "some kind of maintenance'.",
        confidence="provisional", caveats=scot + "The share counts the red and amber categories together.",
        condition_index=rci))
    claims.append(led.base(
        STS, id="gla-scotland-la-network-rci-2022-23",
        statement=f"Transport Scotland's statistics put about {all_share} percent of Scotland's whole local authority road network "
                  "in 2022-23 in the category that may need some kind of maintenance.",
        value=all_share, unit="percent of road length", period="2022-23 (financial year)", kind="measured_condition",
        method=f"Read from the same paragraph: 'For the whole of the local authority network (all road categories), about "
               f"{all_share}% may similarly require some kind of maintenance'.",
        confidence="provisional",
        caveats=scot + "The chapter says the whole-network RCI cannot be compared with the earlier series because unclassified "
                       "roads lacked cracking data before the change of indicator.",
        condition_index=rci))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

#!/usr/bin/env python3
"""Extract behavior for Indianapolis: derive claims from archived copies in sources/.

No city publication was archived: the indy.gov pages did not come up in Discover, and the MPO's road
conditions deck was refused by robots.txt. Three press reports carry numbers, so every claim here is
secondhand and provisional.

- Indianapolis Business Journal (published March 15, 2022, by the page's own metadata), on a Department of
  Public Works report by the engineering firm HNTB: average PCI for thoroughfares and residential roads, the
  goals, the yearly pavement need (checked against the itemised list at the end of the article), the
  transportation funding gap and capital transportation spending in 2021.
- WRTV, April 15, 2025, quoting the department's spokesperson: potholes filled so far that year and the rise in
  pothole reports over the same point the year before.
- Mirror Indy, September 23, 2025: the department's 2026 budget as presented to the City-County Council and the
  new state road funding available if the city matches it.

Not written: Purdue LTAP's Indiana Local Road and Bridge Report (August 2024) pools Marion County with all
cities and towns, so it gives no Indianapolis figure; the IU Public Policy Institute report (January 2025) is on
rural roads and excludes Marion County; the MPO roadway page links reports without figures.

Run with: python3 -I scripts/extract_indianapolis.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "indianapolis"
IBJ = "indianapolis-ibj-funding-gap-report"
WRTV = "indianapolis-wrtv-157000-potholes"
MIRROR = "indianapolis-mirror-dpw-road-funding-budget"

IBJ_SRC = ("From an Indianapolis Business Journal report of March 2022 on a Department of Public Works report by HNTB, "
           "which was not fetched.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    ibj = led.arc(IBJ)
    # The article's date is in the page's structured data (datePublished), not its visible text.
    if '"datePublished":"2022-03-15' not in ibj.path.read_text(encoding="utf-8", errors="replace"):
        raise ExtractError("IBJ publication date not found")
    ibj.require(r"The report uses the Army Corp\. of Engineer's pavement condition index to evaluate the city's road "
                r"surfaces", "index named")
    g = ibj.groups(r"Thoroughfares had an average of (\d+) \(fair\), while residential roads had an average of (\d+) "
                   r"\(poor\)", "average PCI")
    thor, res = int(g[0]), int(g[1])
    idx = dict(name="Pavement Condition Index (PCI), US Army Corps of Engineers method, as the press report names it",
               scale="not stated in the press report (the report calls 59 fair and 51 poor)",
               survey_year="not stated (the report was released in March 2022)",
               network_share_surveyed="not stated",
               survey_method="not stated in the press report")
    for cid, label, v in (("indianapolis-pci-thoroughfares-hntb", "thoroughfares", thor),
                          ("indianapolis-pci-residential-hntb", "residential roads", res)):
        claims.append(led.base(
            IBJ, id=cid,
            statement=f"A 2022 Department of Public Works report by HNTB gave Indianapolis {label} an average Pavement "
                      f"Condition Index of {v}, according to the Indianapolis Business Journal.",
            value=v, unit="PCI points (average)", period="report released March 2022",
            kind="measured_condition", condition_index=dict(idx),
            method="Read from the IBJ article (Thoroughfares had an average of N (fair), while residential roads had "
                   "an average of M (poor)).",
            confidence="provisional",
            caveats=IBJ_SRC + " The article gives neither the survey year, the share of the network surveyed nor how "
                              "the average is weighted."))

    goals = ibj.groups(r"The report sets scoring goals of (\d+) and (\d+)\. Meeting those targets would take "
                       r"\$(\d+) million and \$(\d+) million per year, respectively", "goals")
    gt, gr, ct, cr = (int(x) for x in goals)
    claims.append(led.base(
        IBJ, id="indianapolis-pci-goal-thoroughfares",
        statement=f"The 2022 HNTB report for the Department of Public Works set a goal of an average PCI of {gt} for "
                  f"Indianapolis thoroughfares and {gr} for residential roads, according to the IBJ.",
        value=gt, unit="PCI points (goal for thoroughfares)", period="report released March 2022",
        kind="policy",
        method="Read from the IBJ article (The report sets scoring goals of N and M), in the order thoroughfares, "
               "residential, as the costs that follow show.",
        confidence="provisional", caveats=IBJ_SRC + " A goal set in a consultant's report, not adopted policy as far "
                                                     "as the article says."))
    total = num(ibj.get(r"improving thoroughfare and residential pavement alone would take \$(\d+) million a year",
                        "pavement need"))
    ibj.require(rf"Thoroughfare pavement: \$\d+ million yearly to maintain current condition \${ct} million yearly to "
                rf"achieve target condition Residential pavement: \$\d+ million yearly to maintain current condition "
                rf"\${cr} million yearly to achieve target condition", "itemised needs")
    if ct + cr != total:
        raise ExtractError(f"{ct} + {cr} does not give {total}")
    claims.append(led.base(
        IBJ, id="indianapolis-pavement-need-annual-hntb",
        statement=f"The 2022 HNTB report for the Department of Public Works estimated that bringing Indianapolis "
                  f"thoroughfare and residential pavement to its goals would take ${total} million a year, according "
                  "to the IBJ.",
        value=total, unit="million USD per year (estimated need)", period="report released March 2022",
        kind="spending",
        method=f"Read from the IBJ article; the itemised list at its end gives {ct} million for thoroughfares and "
               f"{cr} million for residential pavement to reach the target condition, which add up to it.",
        confidence="provisional", caveats=IBJ_SRC + " An estimated need, not a budget or money spent."))

    gap = num(ibj.get(r"faces a \$(\d+\.\d+) billion annual funding gap to improve and maintain its roads, bridges, "
                      r"sidewalks", "funding gap"))
    claims.append(led.base(
        IBJ, id="indianapolis-transportation-funding-gap-hntb",
        statement=f"The 2022 HNTB report for the Department of Public Works put Indianapolis's annual funding gap for "
                  f"roads, bridges, sidewalks and other transportation infrastructure at ${gap} billion, according "
                  "to the IBJ.",
        value=gap, unit="billion USD per year (funding gap)", period="report released March 2022",
        kind="backlog",
        method="Read from the IBJ article's opening sentence.",
        confidence="provisional",
        caveats=IBJ_SRC + " The article says much of the total comes from building sidewalks where there are none; "
                          "it is not a pavement figure."))

    cap = num(ibj.get(r"Indianapolis spent \$(\d+) million on capital transportation projects in 2021, according to "
                      r"DPW's capital plan", "capital 2021"))
    claims.append(led.base(
        IBJ, id="indianapolis-capital-transportation-2021",
        statement=f"Indianapolis spent ${cap} million on capital transportation projects in 2021, according to the "
                  "Department of Public Works capital plan as reported by the IBJ.",
        value=cap, unit="million USD", period="2021",
        kind="spending",
        method="Read from the IBJ article (Indianapolis spent N million on capital transportation projects in 2021, "
               "according to DPW's capital plan).",
        confidence="provisional",
        caveats="Secondhand: the capital plan itself was not fetched. The article says the total includes new bonds "
                "and competitive grants rather than steady funding, and covers all transportation projects, not "
                "only pavement."))

    w = led.arc(WRTV)
    w.require(r"Posted: Apr 15, 2025", "article date")
    filled = num(w.get(r"We've filled about ([\d,]+) holes this year", "potholes filled"))
    more = num(w.get(r"DPW has received about ([\d,]+) more reports of potholes this year compared to this time last "
                     r"year", "more reports"))
    claims.append(led.base(
        WRTV, id="indianapolis-potholes-filled-2025-ytd",
        statement=f"The Indianapolis Department of Public Works said it had filled about {filled:,} potholes in 2025 "
                  "by mid-April, WRTV reported.",
        value=filled, unit="potholes filled (approximate)", period="January 1 to April 15, 2025",
        kind="program_output",
        method="Read from the WRTV report posted April 15, 2025 (the department's spokesperson: We've filled about N "
               "holes this year).",
        confidence="provisional",
        caveats="A spokesperson's approximate figure in a press report. It counts repairs, not requests and not the "
                "state of the streets."))
    claims.append(led.base(
        WRTV, id="indianapolis-pothole-reports-increase-2025",
        statement=f"The Indianapolis Department of Public Works said it had received about {more:,} more pothole "
                  "reports, that is requests from residents, by mid-April 2025 than at the same point in 2024, WRTV "
                  "reported.",
        value=more, unit="more pothole reports than at the same point a year earlier", period="2025 against 2024, to mid-April",
        kind="reported_demand",
        method="Read from the WRTV report posted April 15, 2025 (DPW has received about N more reports of potholes "
               "this year compared to this time last year).",
        confidence="provisional",
        caveats="A spokesperson's approximate figure; neither year's total is given. Reports count how often "
                "residents complain to the Mayor's Action Center, which depends on awareness and trust, and are not "
                "a measure of road condition."))

    mi = led.arc(MIRROR)
    mi.require(r"September 23, 2025", "article date")
    bud = num(mi.get(r"The department's budget is \$(\d+) million in 2026", "DPW budget"))
    claims.append(led.base(
        MIRROR, id="indianapolis-dpw-budget-2026",
        statement=f"Mirror Indy reported that the Indianapolis Department of Public Works budget is ${bud} million in "
                  "2026, as proposed to the City-County Council.",
        value=bud, unit="million USD", period="2026",
        kind="spending",
        method="Read from the Mirror Indy article of September 23, 2025 (The department's budget is N million in "
               "2026), which says the director presented the proposed budget to the council in August.",
        confidence="provisional",
        caveats="Secondhand and proposed, not the adopted budget. It covers the whole department, not only "
                "streets or potholes."))
    match = num(mi.get(r"an additional \$(\d+) million per year in state road funding", "state funding"))
    mi.require(r"so long as the city matches that dollar amount", "match condition")
    claims.append(led.base(
        MIRROR, id="indianapolis-state-road-funding-match",
        statement=f"Mirror Indy reported that state legislation gives Indianapolis access to an additional "
                  f"${match} million per year in state road funding if the city matches it.",
        value=match, unit="million USD per year (available if matched)", period="stated September 2025",
        kind="policy",
        method="Read from the Mirror Indy article of September 23, 2025.",
        confidence="provisional",
        caveats="Secondhand; the legislation was not fetched. Funding made available on a condition, not money "
                "received or spent."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

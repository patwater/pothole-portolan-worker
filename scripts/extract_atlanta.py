#!/usr/bin/env python3
"""Extract behavior for Atlanta: derive claims from archived copies in sources/.

Four archived records carry numbers.

- The asset management appendix of Atlanta's Transportation Plan (posted on the Atlanta Department of
  Transportation site in 2025; the file's own metadata names a final draft of January 2018). It describes the
  pavement management system, a scan of every road, the share of pavement in poor or very poor condition
  (which it calls backlog), the recommended re-scan rate and the annual investment it says is needed. Its
  condition map is titled 2016.
- The department's pothole page, which gives an approximate count of potholes repaired in 2021.
- The City Auditor's November 2017 performance audit of Renew Atlanta roadway resurfacing (a copy posted by a
  local news site), which gives the resurfacing allocation, the number of streets in scope and the number that
  lacked required approvals.
- A WSB-TV report of July 2026 relaying the department's announcement of fewer downtown potholes. Press only.

Not written: the resurfacing dashboard page and the 2026 LMIG resurfacing page carry no usable figure (the
dashboard is an embedded map; the LMIG page shows a placeholder amount of $0); the ASCE Georgia report card
has no figure for Atlanta's streets.

Run with: python3 -I scripts/extract_atlanta.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "atlanta"
AM = "atl-atldot-asset-management"
POT = "atl-potholes"
AUD = "atl-renew-resurfacing-audit-2017"
WSB = "atl-wsb-downtown-potholes"

AM_SRC = ("The asset management appendix of Atlanta's Transportation Plan is undated in its text; the file's "
          "metadata names a final draft of January 2018, and the department posted it in 2025.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    am = led.arc(AM)
    am.require(r"FIGURE 3: EXISTING PAVEMENT CONDITIONS \(2016\)", "2016 condition map title")
    am.require(r"all roads, both pavement and concrete, in the City were scanned", "full-network scan")
    am.require(r"new pavement management system called LUCITY", "pavement management system")
    share = int(am.get(r"approximately (\d+) percent of existing pavement is in poor or very poor condition, "
                       r"which is referred to as backlog", "poor or very poor share"))
    claims.append(led.base(
        AM, id="atl-pavement-poor-share-2016",
        statement=f"Atlanta's Transportation Plan reports that approximately {share} percent of the city's pavement "
                  "was in poor or very poor condition, a share it calls the backlog, from a scan of every road "
                  "mapped as 2016 conditions.",
        value=share, unit="percent of pavement in poor or very poor condition", period="2016 survey",
        kind="measured_condition",
        condition_index=dict(
            name="Pavement condition categories in the city's LUCITY pavement management system "
                 "(share in poor or very poor condition)",
            scale="condition categories from very poor upward; the thresholds and any numeric index are not stated",
            survey_year="2016 (from the title of the condition map)",
            network_share_surveyed=100,
            survey_method="All roads, asphalt and concrete, scanned and spatially referenced for surface data "
                          "such as rutting and cracking, with a sub-grade stress test of structure and materials"),
        method="Read from the Pavement Conditions section of the asset management appendix (approximately N "
               "percent of existing pavement is in poor or very poor condition, which is referred to as backlog); "
               "the survey year is the year in the title of Figure 3.",
        confidence="provisional",
        caveats=AM_SRC + " The share is approximate, the categories' thresholds are not given, and the figure is "
                         "now about a decade old. It is not converted to any other index."))

    resc = int(am.get(r"re-scanning (\d+)% of the City's roads for surface data each year", "re-scan rate"))
    am.require(r"pavement information always being 5 years old or less", "five-year cycle")
    claims.append(led.base(
        AM, id="atl-rescan-share-recommended",
        statement=f"Atlanta's Transportation Plan recommends re-scanning {resc} percent of the city's roads for "
                  "surface data each year, so that no road's pavement data is more than five years old.",
        value=resc, unit="percent of roads re-scanned per year (recommended)", period="plan recommendation",
        kind="policy",
        method="Read from the Pavement Conditions section of the asset management appendix (recommended "
               "maintenance of the LUCITY system).",
        confidence="provisional",
        caveats=AM_SRC + " A recommendation; the sources fetched do not say whether the re-scans were done."))

    need = num(am.get(r"the City will need to invest \$(\d+) million per year in maintenance and re-paving",
                      "annual investment need"))
    claims.append(led.base(
        AM, id="atl-paving-investment-need",
        statement=f"Atlanta's Transportation Plan says the city would need to invest ${need} million per year in "
                  "maintenance and re-paving to keep its pavement at the existing level.",
        value=need, unit="million USD per year (estimated need)", period="plan estimate",
        kind="spending",
        method="Read from the Pavement Conditions section of the asset management appendix (to maintain the "
               "existing quality of pavement, the City will need to invest N million per year).",
        confidence="provisional",
        caveats=AM_SRC + " An estimated need, not a budget or money spent, and no method for the estimate is given."))

    pot = led.arc(POT)
    lane = pot.get(r"maintaining and upgrading more than ([\d,]+) lane miles", "lane miles")
    n = num(pot.get(r"In 2021, nearly ([\d,]+) potholes were repaired throughout the city of Atlanta", "2021 repairs"))
    claims.append(led.base(
        POT, id="atl-potholes-repaired-2021",
        statement=f"The Atlanta Department of Transportation says nearly {n:,} potholes were repaired throughout the "
                  "city in 2021.",
        value=n, unit="potholes repaired (approximate)", period="2021",
        kind="program_output",
        method="Read from the department's pothole page (In 2021, nearly N potholes were repaired throughout the "
               "city of Atlanta).",
        confidence="provisional",
        caveats=f"An approximate count (nearly), with no later year given on the page. It counts repairs, not "
                f"requests and not the state of the streets. The page says the department maintains more than "
                f"{lane} lane miles."))

    aud = led.arc(AUD)
    aud.require(r"Performance Audit: Renew Atlanta Roadway Resurfacing", "audit title")
    aud.require(r"November 6, 2017", "audit letter date")
    alloc = num(aud.get(r"allocated over \$(\d+) million for roadway resurfacing", "resurfacing allocation"))
    bond = num(aud.get(r"the \$(\d+) million Renew Atlanta Infrastructure Bond", "bond size"))
    if not alloc < bond:
        raise ExtractError("resurfacing allocation is not below the bond size")
    aud_src = ("From the City Auditor's November 2017 audit, read in a copy posted by a local news site, not the "
               "auditor's own site.")
    claims.append(led.base(
        AUD, id="atl-renew-resurfacing-allocation",
        statement=f"The City Auditor's November 2017 audit says Atlanta allocated over ${alloc} million of the "
                  f"Renew Atlanta bond's citywide transportation money for roadway resurfacing.",
        value=alloc, unit="million USD (lower bound)", period="Renew Atlanta bond, as of November 2017",
        kind="spending",
        method="Read from the Background section of the audit (Of the citywide money for transportation projects, "
               "the city allocated over N million for roadway resurfacing); checked to be below the bond's total.",
        confidence="provisional",
        caveats=aud_src + f" An allocation and a lower bound (over), not money spent; council members could add "
                          f"local district funds. The bond totalled ${bond} million."))

    streets = int(aud.get(r"The scope of this audit included (\d+) streets resurfaced under two contracts",
                          "streets in scope"))
    aud.require(r"from July 2015 through January 2017", "audit period")
    claims.append(led.base(
        AUD, id="atl-renew-streets-resurfaced-audited",
        statement=f"The City Auditor's November 2017 audit covered {streets} streets resurfaced under two Renew "
                  "Atlanta contracts from July 2015 through January 2017.",
        value=streets, unit="streets resurfaced (in audit scope)", period="July 2015 to January 2017",
        kind="program_output",
        method="Read from the Background section of the audit (The scope of this audit included N streets resurfaced "
               "under two contracts); the period is from the Scope and Methodology section.",
        confidence="provisional",
        caveats=aud_src + " The streets in the audit's scope, not necessarily every street resurfaced in the period."))

    g = aud.groups(r"For (\d+) out of (\d+) streets, the program management officer and project manager never "
                   r"presented required baseline documentation", "missing approvals")
    missing, total = int(g[0]), int(g[1])
    if total != streets:
        raise ExtractError("streets lacking approval are not counted out of the streets in scope")
    if f"({round(100 * missing / total)}%)" not in aud.flat:
        raise ExtractError("percentage of streets lacking approval not found")
    claims.append(led.base(
        AUD, id="atl-renew-streets-missing-approval",
        statement=f"The City Auditor found that {missing} of the {total} audited Renew Atlanta resurfacing streets "
                  "lacked the required approval of baseline budgets and schedules by the Project Control Board.",
        value=missing, unit="streets lacking required approval", period="July 2015 to January 2017",
        kind="policy",
        method="Read from the Findings and Analysis section of the audit (For N out of M streets ... never presented "
               "required baseline documentation); M equals the streets in scope and the summary's percentage "
               "matches.",
        confidence="provisional",
        caveats=aud_src + " An audit finding on project controls, not on the quality of the paving."))

    wsb = led.arc(WSB)
    wsb.require(r"July 16, 2026", "report date")
    pct = int(wsb.get(r"downtown now has (\d+)% fewer potholes than it did in 2024", "downtown reduction"))
    wsb.require(r"used AI and road-scanning technology", "scanning method")
    claims.append(led.base(
        WSB, id="atl-downtown-pothole-reduction-2026",
        statement=f"WSB-TV reported in July 2026 that the Atlanta Department of Transportation announced downtown "
                  f"had {pct} percent fewer potholes than in 2024, after a downtown pavement program that used road "
                  "scanning to find damaged streets.",
        value=pct, unit="percent fewer potholes downtown than in 2024", period="2024 to July 2026",
        kind="measured_condition",
        condition_index=dict(
            name="Count of potholes downtown, as announced by the department",
            scale="percent change in the count against 2024",
            survey_year="2026 (announced July 2026)",
            network_share_surveyed="not stated",
            survey_method="AI and road-scanning technology in the Downtown Pavement Program, as the press report "
                          "describes it"),
        method="Read from the WSB-TV report dated July 16, 2026 (downtown now has N% fewer potholes than it did in "
               "2024).",
        confidence="provisional",
        caveats="A press report of a department announcement; no city document with the counts was fetched. It "
                "covers downtown only, and the report gives neither the counts nor how downtown is bounded."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

# San Jose: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; San Jose is one of them.

## Data regime (appears to be)

A California regime. San Jose appears to publish requests from its San Jose 311 app and to report pavement condition through the regional StreetSaver system, which Bay Area cities use and the regional transportation commission publishes. If that holds, San Jose tests a second Bay Area city beside San Francisco under the same regional index.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition index reported through the regional system | `measured_condition` |
| Demand | San Jose 311 requests with a pothole type | `reported_demand` |
| Backlog | Deferred pavement maintenance | `backlog` |
| Spending | Pavement maintenance, possibly from local measures | `spending` |

## Things to watch for in later behaviors

- **Regional index.** A regional body may publish the city's index; record which body published the figure and over which years it averages.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is the index a single year or a rolling average?
2. Are the 311 requests open data with a pothole type?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

3 sources listed, found by web search only; no page was opened. San Jose runs a large paving program and reports condition to the regional body, but this search returned the department's page and untitled city documents only. A request dataset and the regional condition report are the open questions.

## Extract result (2026-12-26)

No claims written; `claims.yaml` stays empty. Nothing was archived: all three sources Discover listed on 2026-12-15 are on sanjoseca.gov, and Fetch on 2026-12-24 recorded each as unavailable because the host's robots.txt answered HTTP 403. Those three entries are kept as they are. Since the data needed is not archived, twelve new candidate sources were listed by web search under the Discover rules and the stage is back at discovered for Fetch.

Every search for the city's own pavement reports, City Auditor audits, council memos and budget documents returned only sanjoseca.gov document links (`showpublisheddocument`), both with and without `www`. Those were not listed, since the host refused the robots.txt request last time; that is noted here and not worked around. If the city's documents matter, a supervisor may want to check whether the 403 is a bot block or a passing fault before another Discover lists them.

Listed, all `listed`, none opened:

- Condition, regional (6): the Metropolitan Transportation Commission's PCI page, its jurisdiction tables for 2022 and 2021 data, its latest release (apparently 2025), the Vital Signs pavement indicator, and VTA's 2025 monitoring report section on street pavement. These are the strongest leads for a `measured_condition` claim: the regional tables are the same index San Francisco's dossier uses.
- City open data portal, landing pages only (3): the Pavement Conditions Index, 311 Service Request Data and Paving Projects Archive dataset pages on data.sanjoseca.gov. The CSV, resource and map links were left out on purpose: the 311 yearly resources are row-level records (rule 7), and data.sanjoseca.gov is not an aggregate-only host in `fetch_source.py`. The portal is CKAN, not Socrata, so the existing grouped-query guard would not cover it either. A dataset page may show a maintainer contact; if the personal-data check trips on one, drop that entry.
- State (1): the CSAC Local Streets and Roads Needs Assessment page.
- Press (2): two San Jose Spotlight articles, on the worst roads and the maintenance backlog. Leads only.

Open questions: whether data.sanjoseca.gov shares the main site's robots.txt answer (it is a separate host, so it may not); San Jose's index and averaging window in the MTC tables; whether the 311 dataset has a pothole request type, which an aggregate query would need a new registered guard to count; whether any audit or budget figure can be reached from a host other than sanjoseca.gov (sanjose.legistar.com did not appear in search results).

## Extract result (2026-12-28)

13 claims written by `scripts/extract_san_jose.py`, all from archives fetched on 2026-12-28. Every sanjoseca.gov page and every MTC page other than Vital Signs stayed unavailable (robots.txt answered HTTP 403), so no city publication was archived.

- Condition: San Jose's annual network PCI for 2023 and 2024 from Table 1 of the Santa Clara Valley Transportation Authority's 2025 monitoring report (the change column checks against the two years), the regional goal stated there, and the Bay Area 2024 average from Vital Signs for context. Vital Signs names no San Jose figure in its text; its city figures sit in script-drawn charts.
- Demand: the open data portal's 311 dataset page lists the row count of each yearly file. These are requests of every type; the page does not say how many concern potholes. Only the 2025 file's count was written. The files themselves were not fetched (rule 7).
- Press, all provisional: two San Jose Spotlight articles from April and June 2021 restate city figures for the average PCI and goal then, the pavement maintenance backlog, the pavement maintenance budget for the 2012 and 2021 financial years, potholes filled the year before, and the three-year paving plan. The two articles give different three-year mileages (686 and 325) without explaining the gap; the caveat says so.
- Not used: the pavement index and paving archive dataset pages describe the survey (an electronic assessment vehicle every few years, estimates in between) but give no figure; the CSAC page is a landing page with no figures. The articles' count of damage claims against the city was not written; it is neither a request count nor a measure.

## Leads for version 2

- The yearly 311 files on data.sanjoseca.gov, counted by request type through an aggregate-only path, which would need a registered guard for this CKAN-style portal before Fetch could use it.
- The city's own pavement condition report, annual infrastructure backlog report and budget documents, if sanjoseca.gov's robots.txt answer changes.
- MTC's jurisdiction PCI tables (2021 and 2022 data) and its latest release, refused on 2026-12-28 for the same reason.
- The California statewide local streets and roads needs assessment report itself, linked from the CSAC page.

## Assess result (2026-12-28)

`scripts/assess_san_jose.py` re-derived all 13 claims through the HTML parser, line by line. Supported (4): the county report's annual network PCI for 2023 and 2024, the regional goal, and the Bay Area 2024 average. Provisional (9): the 311 row count (rows of every type, and the page does not say a row is one request) and every figure restated by San Jose Spotlight. None demoted.

## Draft result (2026-12-28)

`dossier.md` written from the 13 claims, every number as a claim marker. It leads with the county report's annual network scores, keeps the regional average and goal as context only, puts the 311 row count under residents' reports with the disclaimer, and gives the 2021 press figures in one table marked provisional. The list of what could not be found names the robots.txt refusals on the city's and MTC's sites.

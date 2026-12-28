# Louisville: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for more cities; Louisville is one of a batch of US cities with different state settings. The research unit is Louisville Metro, the merged city and county government.

## Data regime (appears to be)

An open data regime with a performance culture. Louisville Metro appears to publish Metro311 service requests on its open data portal and to have run a city performance programme (LouieStat, later other names) that tracked pothole response times against a target. Metro Public Works appears to run a paving programme with a pavement condition rating used to pick streets, and the Metro Council budget appears to carry a paving line. If that holds, Louisville tests a consolidated city and county with long-running performance reporting.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Metro311 requests with a pothole type | `reported_demand` |
| Response | A pothole repair target and results | `response_time` |
| Condition | A pavement condition rating or index | `measured_condition` |
| Output | Potholes filled and miles paved | `program_output` |
| Spending | Paving in the Metro budget | `spending` |
| Oversight | Metro audit or performance reports | `policy`, `response_time` |

## Things to watch for in later behaviors

- **Merged government.** Louisville Metro roads, state routes inside the county and the separate small cities in the county may be maintained by different bodies; record whose network each figure covers.
- **Performance targets.** A target such as repair within a set number of days is `policy`; the share met is `response_time`. Keep the target's definition as the source states it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address. The portal is not on the fetcher's aggregate-only list, so Discover should list landing pages, not data endpoints.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does Metro Public Works publish a pavement condition figure for the network, and from what survey?
2. Is the pothole response target still reported, and where?
3. Has the Metro auditor or the state auditor reviewed paving or pothole repair?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-27)

12 sources listed, found by web search only; no page was opened. Types: 2 pavement_report, 2 budget, 2 agency_page, 1 open_data_portal, 1 council_document, 2 statistics_body, 2 other (press). The strongest leads are Public Works' own documents: the FY22 three-year paving plan, the 2025 street resurfacing protocol, which may name the condition index and how it is used, and a six-year paving budget update for 2025-26. Metro311 requests are published as yearly datasets; only the Data.gov landing page for 2025 is listed, because the Louisville portal is not on the fetcher's aggregate-only list and a row download is not allowed.

Not found: no Metro audit of paving or pothole repair turned up, and no current report of a pothole response target (the LouieStat programme did not surface). The state Transportation Cabinet reports condition for state routes in the county, which are not Metro streets.

Open after this run: the index, scale and survey year behind the resurfacing protocol; whether any performance report still tracks pothole repair days; whether the 311 portal can be registered for grouped counts in a later fetch policy change (a supervisor decision, not this run's).

## Extract result (2026-12-28)

Eighteen claims. Script: `scripts/extract_louisville.py`.

- **Wrong city in four sources.** The four listed sources on the louisvilleco.gov domain (the 2025 street resurfacing protocol, the six-year paving budget map, the street maintenance page and the report-a-pothole page) are publications of the City of Louisville, Colorado, a small city of a few hundred lane miles, not of Louisville Metro, Kentucky. Discover matched them by name. They are not used, and the dossier says so. The budget map also carries a request not to post it online.
- **2020 condition survey.** Public Works' three-year paving plan for FY22 to FY24 (released October 2021) reports a 2020 survey of all Metro-maintained roads: an automated survey by a consultant to ASTM D6433, with PCI computed in PAVER. It gives a weighted average PCI for each of five road classes (2013, 2015 and 2020 columns), cross-checked against the average row of the table by council district, and the share of local roads above PCI 55. It gives no single network PCI.
- **Goals, budgets and need.** The plan's condition goals, the planning budget of the same amount in each of three years (checked against all three tables), the FY22 lane miles planned (the 26 district rows add to the total), Public Works' estimate of unmet need beside its consultant's much larger model figure, the annual maintenance need for 2022 (checked against the table) and a recommended budget.
- **FY27 allocation.** Metro Council's bulletin of June 26, 2026 gives the paving allocation in the amended FY27 budgets.
- **Press.** Spectrum News 1 (March 2026) relays the Mayor's Office count of potholes filled since January 1; Louisville Public Media (February 2016) gives roads resurfaced in 2015 from city data.
- **State routes.** The Kentucky Transportation Cabinet's FY2023 county supplement gives a potholes feature score for state-maintained roads in Jefferson County, from 2020 to 2022 sample ratings. The scale is not stated, and these are not Metro streets.

Small inconsistencies in the plan, recorded rather than resolved: its text gives about 4,546 lane miles where its inventory table totals 4,563, and for local roads the 0 to 40 band reads 20 percent where the below-40 row reads 19 percent.

Not written: the Metro311 2025 dataset landing page on Data.gov describes an Open311-style dataset updated weekly, with no counts; a count needs a grouped query that the fetcher does not allow for this portal. The Cabinet's pavement data page is a directory. The budgets and financial reports index returned 404.

## Leads for version 2

- A grouped count of pothole service requests from the Metro311 yearly datasets, if the supervisor registers the Louisville portal for aggregate queries.
- A newer Public Works paving plan or pavement survey than the 2020 one (the plan suggested re-surveying arterials and collectors every two or three years).
- The Mayor's Office release behind the March 2026 pothole count, and any Department of Transportation report of potholes filled per year.
- The adopted FY27 capital budget document, for the paving line in detail.

## Assess result (2026-12-28)

Script: `scripts/assess_louisville.py`. Every claim re-derived by a second path (raw table rows, the sum of the consultant's three 2021 unfunded-projects rows for its need figure, the raw total row of Appendix A, the state table read value by value). Eight supported: the five 2020 class PCIs, the arterial and collector goal, the FY22 to FY24 planning budget and the FY27 paving allocation. Ten provisional, each with a reason: the 2013 local PCI (method not given), the local share above 55 (its bands add to 65 percent, not 64), the FY22 planned lane miles (district rows add to 202.3, not the stated 202.13), the two unmet-need estimates, the maintenance need and recommended budget, the two press figures and the state score.
- **Removed 2026-12-28.** The five louisvilleco.gov entries were removed from sources.yaml and their archived copies deleted, so the Louisville, Colorado documents (one of which asks not to be posted online) are not listed or kept.

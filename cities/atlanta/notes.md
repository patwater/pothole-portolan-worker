# Atlanta: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for more cities; Atlanta is one of a batch of US cities with different state settings.

## Data regime (appears to be)

A mixed regime. Atlanta appears to run its 311 service (ATL311) through a city contact centre and to report pothole repair counts and response targets in press releases and performance dashboards rather than as an open record-level feed. The Department of Transportation (ATLDOT) appears to have commissioned a citywide pavement condition survey, and the city's infrastructure bond and sales tax programmes (Renew Atlanta, then MOST and TSPLOST) appear to fund resurfacing. The City Auditor may have looked at street repair. If that holds, Atlanta tests a regime where funding programmes and press figures are richer than open data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | ATL311 requests with a pothole type | `reported_demand` |
| Response | A pothole repair target and results | `response_time` |
| Condition | A pavement condition index from a citywide survey | `measured_condition` |
| Output | Potholes filled and lane miles resurfaced | `program_output` |
| Spending | Resurfacing in bond and sales tax programmes | `spending` |
| Oversight | City Auditor reports | `policy`, `response_time` |

## Things to watch for in later behaviors

- **Programme figures.** Bond and sales tax programme reports may count planned work, awarded work and completed work differently; keep each as the source states it.
- **Press figures.** Mayoral or department announcements of potholes filled are `program_output`, not condition, and need a primary source where one exists.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Has ATLDOT published the results of a citywide pavement condition survey, and in what year?
2. Does Atlanta publish 311 pothole requests on an open data portal, or only in dashboards and releases?
3. Has the City Auditor reviewed street resurfacing or pothole repair?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

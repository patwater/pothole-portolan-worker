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

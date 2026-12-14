# Ottawa: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Ottawa is one of them.

## Data regime (appears to be)

A Canadian open data regime. Ottawa appears to publish 311 service requests, pothole requests among them, as yearly open data files, and Ontario's asset management rules require it to report road condition in an asset management plan. If that holds, Ottawa tests a second Ontario city beside Toronto under the same provincial rules.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Condition | Road condition in the asset management plan | `measured_condition` |
| Repair output | Potholes repaired counts | `program_output` |
| Spending | Road renewal in the budget | `spending` |

## Things to watch for in later behaviors

- **Provincial standards.** Ontario's minimum maintenance standards may set pothole repair times by road class; record the class and the standard as written.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Are the 311 files yearly, and do they carry a pothole type and close dates?
2. What index does the asset management plan use for road condition?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

7 sources listed, found by web search only; no page was opened. Ottawa publishes transportation asset management plans for 2022 and 2025, which Ontario requires, plus road maintenance and pothole pages that may carry its maintenance standards. The 311 data should sit on the city's open data portal; a federal catalog record of a 311 dataset turned up but its publisher is not yet known. Open after this run: the condition index in the plans and the 311 dataset's address.

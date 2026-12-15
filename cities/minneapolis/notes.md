# Minneapolis: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Minneapolis is one of them.

## Data regime (appears to be)

A US open data regime. Minneapolis appears to publish 311 service requests on its open data portal and to report a pavement condition index for city streets in public works reporting. If that holds, Minneapolis tests a hard-winter city with both demand and condition published.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Condition | A pavement condition index for city streets | `measured_condition` |
| Repair output | Potholes repaired or streets resurfaced | `program_output` |
| Spending | Street paving in the capital programme | `spending` |

## Things to watch for in later behaviors

- **Season.** Freeze and thaw drive pothole counts; keep each figure's period exact.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which index and scale does the city use?
2. Does the 311 data carry close dates?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

7 sources listed, found by web search only; no page was opened. Minneapolis has a pavement condition survey with its own project page, an open data portal and yearly 311 datasets. Open questions are the survey's index and year, and the current 311 table.

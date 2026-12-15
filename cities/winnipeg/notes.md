# Winnipeg: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Winnipeg is one of them.

## Data regime (appears to be)

A Canadian open data regime. Winnipeg appears to publish 311 service requests on its open data portal and to report pothole repairs and street renewal in its public works reporting. If that holds, Winnipeg tests a prairie city where potholes are a seasonal civic topic.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Repair output | Potholes repaired counts | `program_output` |
| Condition | Any pavement condition index in asset reporting | `measured_condition` |
| Spending | Street renewal in the budget | `spending` |

## Things to watch for in later behaviors

- **Season.** Freeze and thaw drive pothole counts; keep each figure's period exact.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which 311 types cover potholes?
2. Does the city publish a road condition index?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

7 sources listed, found by web search only; no page was opened. Winnipeg publishes 311 performance data and a ServiceStat measures site, with a street conditions map. Open questions are whether the condition ratings are a published index and what scale they use.

# Baltimore: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Baltimore is one of them.

## Data regime (appears to be)

A US open data regime. Baltimore appears to publish 311 customer service requests, potholes among them, on Open Baltimore, and may report a pothole repair target in its performance reporting. If that holds, Baltimore tests a city where a repair-time promise can be checked against its own request data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Repair performance | Close dates and any published repair target | `response_time` |
| Condition | Any pavement condition survey | `measured_condition` |
| Spending | Street resurfacing in the budget | `spending` |

## Things to watch for in later behaviors

- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the city state a pothole repair target, and in which document?
2. Is any pavement condition survey public?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

9 sources listed, found by web search only; no page was opened. Baltimore exposes its 311 requests as a live ArcGIS layer and older pothole extracts and a repair metric through the federal catalog. The Comptroller has audited the transportation department's performance at least twice, and Repave Baltimore describes the paving plan. Open after this run: whether the paving plan publishes a condition index, and the pothole request type's name in the live layer.

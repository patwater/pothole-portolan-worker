# Cincinnati: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Cincinnati is one of them.

## Data regime (appears to be)

A US performance-dashboard regime. Cincinnati appears to publish 311 requests, pothole service requests among them, on its open data portal, alongside performance dashboards and a pavement condition index from its transportation department. If that holds, Cincinnati tests a city that turns its own request data into published targets.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 pothole service requests | `reported_demand` |
| Repair performance | Time to fill a pothole, possibly against a target | `response_time` |
| Condition | A pavement condition index for city streets | `measured_condition` |
| Spending | Street rehabilitation in the capital budget | `spending` |

## Things to watch for in later behaviors

- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is there a pothole response target, and is performance against it published?
2. What index and scale does the city use for pavement condition?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

9 sources listed, found by web search only; no page was opened. Cincinnati publishes a consultant's 2025 pavement condition survey and a PCI search, has an internal audit of pothole repair operations from 2023, and runs CincyInsights dashboards on top of its open data. The search did not return the 311 dataset's own address on the city portal. Open after this run: that dataset and its pothole code; the PCI's scale and share of network surveyed.

# Dallas: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Dallas is one of them.

## Data regime (appears to be)

A US open data regime. Dallas appears to publish 311 service requests on Dallas OpenData and to rate its streets with a pavement condition index in an infrastructure needs inventory or bond reporting. If that holds, Dallas tests a city where bond programmes and a condition index meet.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Condition | A pavement condition index for city streets | `measured_condition` |
| Backlog | Street needs inventory or bond backlog | `backlog` |
| Spending | Street maintenance and bond spending | `spending` |

## Things to watch for in later behaviors

- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which index and scale does Dallas use, and from which survey year?
2. Is the street needs backlog published with a method?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

9 sources listed, found by web search only; no page was opened. Dallas has a pavement management program with a yearly infrastructure plan and a street selection manual, and three audits touching paving, potholes and 311 targets. No open 311 dataset address turned up in this search, which is the open question.

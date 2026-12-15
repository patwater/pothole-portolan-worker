# Sydney: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Sydney is one of them.

## Data regime (appears to be)

An Australian regime. The City of Sydney is a small local government area inside a large metropolis; it appears to publish datasets on its open data hub and to report road condition in asset management plans, as New South Wales councils must. If that holds, Sydney tests a city whose name covers far more than its council's roads.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Road condition in the council's asset management plan | `measured_condition` |
| Backlog | Infrastructure backlog ratio in annual reports | `backlog` |
| Spending | Road renewal spending | `spending` |
| Demand | Customer requests, if published | `reported_demand` |

## Things to watch for in later behaviors

- **Boundary.** The City of Sydney council area is small; never present its figures as the metropolis.
- **Currency.** Australian dollar spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which condition scale does the asset management plan use?
2. Does the council publish the backlog ratio and its method?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

3 sources listed, found by web search only; no page was opened. Sydney reports road condition through New South Wales' standard asset schedules, set out in the council's resourcing strategy. No request dataset turned up in this search.

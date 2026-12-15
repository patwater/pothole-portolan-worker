# Brisbane: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Brisbane is one of them.

## Data regime (appears to be)

An Australian regime. Brisbane City Council covers most of the city, unlike Sydney's council, and appears to publish datasets on its open data portal and to report road resurfacing and pothole repairs. If that holds, Brisbane tests a large single council with its own road network.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Repair output | Potholes repaired and roads resurfaced | `program_output` |
| Condition | Road condition in asset reporting | `measured_condition` |
| Demand | Customer requests, if published | `reported_demand` |
| Spending | Road resurfacing in the budget | `spending` |

## Things to watch for in later behaviors

- **Currency.** Australian dollar spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the council publish pothole repair counts?
2. Is a road condition index published?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

6 sources listed, found by web search only; no page was opened. Brisbane has a resurfacing program, a budgeted suburban works list and an open data portal with contact centre request series. A condition index is the open question.

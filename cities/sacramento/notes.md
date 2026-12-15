# Sacramento: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Sacramento is one of them.

## Data regime (appears to be)

A California regime. Sacramento appears to publish 311 requests on its open data portal and to report a pavement condition index from its pavement management system. If that holds, Sacramento tests a state capital city under California's statewide local streets needs assessment.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Condition | A pavement condition index | `measured_condition` |
| Backlog | Deferred maintenance | `backlog` |
| Spending | Street maintenance spending | `spending` |

## Things to watch for in later behaviors

- **Statewide assessment.** A statewide report may restate city figures; prefer the city's own source and note any difference.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which survey year does the index come from?
2. Do the 311 records carry close dates?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

7 sources listed, found by web search only; no page was opened. Sacramento publishes a pavement condition report every two years or so, with a 2025 edition, and 311 incident maps. The 311 table's address is the open question.

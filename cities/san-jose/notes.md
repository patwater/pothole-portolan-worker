# San Jose: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; San Jose is one of them.

## Data regime (appears to be)

A California regime. San Jose appears to publish requests from its San Jose 311 app and to report pavement condition through the regional StreetSaver system, which Bay Area cities use and the regional transportation commission publishes. If that holds, San Jose tests a second Bay Area city beside San Francisco under the same regional index.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition index reported through the regional system | `measured_condition` |
| Demand | San Jose 311 requests with a pothole type | `reported_demand` |
| Backlog | Deferred pavement maintenance | `backlog` |
| Spending | Pavement maintenance, possibly from local measures | `spending` |

## Things to watch for in later behaviors

- **Regional index.** A regional body may publish the city's index; record which body published the figure and over which years it averages.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is the index a single year or a rolling average?
2. Are the 311 requests open data with a pothole type?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

3 sources listed, found by web search only; no page was opened. San Jose runs a large paving program and reports condition to the regional body, but this search returned the department's page and untitled city documents only. A request dataset and the regional condition report are the open questions.

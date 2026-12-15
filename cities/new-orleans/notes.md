# New Orleans: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; New Orleans is one of them.

## Data regime (appears to be)

A US open data regime. New Orleans appears to publish 311 calls on its open data portal and to run a large federally funded road repair programme after Hurricane Katrina, reported by the city's infrastructure department. If that holds, New Orleans tests a city where disaster recovery money shapes street repair.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Repair output | Road programme projects completed | `program_output` |
| Spending | Federal recovery and city street spending | `spending` |
| Condition | Any pavement condition survey | `measured_condition` |

## Things to watch for in later behaviors

- **Federal money.** Keep federal and city money apart as the sources state them.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the 311 data code potholes separately?
2. Is there any network pavement condition survey?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

5 sources listed, found by web search only; no page was opened. New Orleans has a long 311 call dataset and an inspector general report on pothole repairs. No pavement condition report turned up in this search.

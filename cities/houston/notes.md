# Houston: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Houston is one of them.

## Data regime (appears to be)

A US open data regime. Houston appears to publish 311 service requests, pothole requests among them, through its open data portal, and its public works department reports pothole repairs and street rehabilitation. If that holds, Houston tests a very large Sun Belt city with no zoning and a drainage-heavy street budget.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Repair performance | Close dates and any published repair promise | `response_time` |
| Repair output | Potholes repaired counts | `program_output` |
| Spending | Street and drainage spending, which may be bundled | `spending` |

## Things to watch for in later behaviors

- **Bundled budgets.** Street and drainage money may share one fund; record what a figure covers as the source states it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the 311 data code potholes separately and carry close dates?
2. Does the city publish any pavement condition index?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

6 sources listed, found by web search only; no page was opened. Houston publishes its 311 requests as public map services rather than a portal table, with a heat map view and a service level directory. No pavement condition report turned up in this search; a condition index and repair budget are the open questions.

# Cape Town: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Cape Town is one of them.

## Data regime (appears to be)

A South African open data regime. Cape Town appears to publish service requests, road defects among them, on its open data portal, and may report road condition through a pavement management system in its annual or integrated development plan reports. If that holds, Cape Town tests a second South African city beside Johannesburg, with the city itself rather than an agency holding the data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Service requests with a road or pothole category | `reported_demand` |
| Condition | Visual condition index from a pavement management system | `measured_condition` |
| Repair performance | Request resolution times | `response_time` |
| Spending | Road maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Fiscal year.** South African municipal years run July to June; keep each source's fiscal year as it states it.
- **Currency.** Spending will be in rand; a rand spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which service request categories cover potholes?
2. Does the city publish a visual condition index for its roads?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

8 sources listed, found by web search only; no page was opened. Cape Town has an open data portal, yearly Mayor's Infrastructure Reports that may carry road condition, an Auditor-General audit, and city releases with service request volumes and potholes fixed. Open after this run: whether the portal publishes service requests, and which condition index the infrastructure report uses (South African practice is often a visual condition index).

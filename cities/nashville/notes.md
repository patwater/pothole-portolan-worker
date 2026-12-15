# Nashville: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Nashville is one of them.

## Data regime (appears to be)

A US open data regime. Nashville appears to publish hubNashville 311 requests on its open data portal and to report paving and pavement condition through Metro Public Works or Metro Transportation. If that holds, Nashville tests a consolidated city and county government.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | hubNashville requests with a pothole type | `reported_demand` |
| Repair performance | Close dates in the request data | `response_time` |
| Condition | Any pavement condition index | `measured_condition` |
| Spending | Paving in the capital budget | `spending` |

## Things to watch for in later behaviors

- **Consolidated government.** Record whether a figure covers the whole county or only the urban services district.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does hubNashville data code potholes separately?
2. Does Metro publish a pavement condition index?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

7 sources listed, found by web search only; no page was opened. Nashville has a 311 system (hubNashville) with a performance data site and a paving program. The request table's address and a condition index are the open questions.

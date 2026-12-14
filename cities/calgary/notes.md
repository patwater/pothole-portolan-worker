# Calgary: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Calgary is one of them.

## Data regime (appears to be)

A Canadian open data regime. Calgary appears to publish 311 service requests, pothole requests among them, on its open data portal, and its pavement condition may appear in asset management or infrastructure status reports. If that holds, Calgary tests a freeze-thaw prairie city whose request and asset data are both open.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Repair output | Potholes repaired counts in city reporting | `program_output` |
| Condition | Pavement quality in asset or infrastructure status reports | `measured_condition` |
| Spending | Road maintenance in the operating and capital budgets | `spending` |

## Things to watch for in later behaviors

- **Season.** Pothole counts swing with freeze and thaw; keep each figure's period exact.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which 311 service names cover potholes?
2. Does the city publish a pavement quality index for its network?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

6 sources listed, found by web search only; no page was opened. Calgary has pages on pavement quality and pothole repair, mobility status reports, and a 311 dashboard with documented monthly summaries. The search did not return a 311 dataset on the city's open data portal. Open after this run: that dataset's address, and the pavement index's name and scale.

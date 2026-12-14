# Seoul: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Seoul is one of them.

## Data regime (appears to be)

A Korean open data regime. Seoul appears to publish road and pothole data through the Seoul Open Data Plaza, possibly including pothole repair counts by district, and the city has studied pothole detection with vehicle cameras. Sources will be in Korean. If that holds, Seoul tests a city that may count repairs directly rather than complaints.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Repair output | Potholes repaired, possibly by district and year | `program_output` |
| Demand | Complaints about road damage | `reported_demand` |
| Condition | Any pavement condition survey of city roads | `measured_condition` |
| Spending | Road maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Currency.** Spending will be in won; a won spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is a pothole repair count published as open data, and by whom?
2. Does the city publish a pavement condition survey?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

5 sources listed, found by web search only; no page was opened. Seoul publishes on its Open Data Plaza and a city safety portal; the searches returned two dataset pages whose titles were not shown, a city release putting 30.4 per cent of road area in aged pavement, and a news lead on a fall in potholes. Open after this run: what the two datasets hold, and how the city defines aged pavement.

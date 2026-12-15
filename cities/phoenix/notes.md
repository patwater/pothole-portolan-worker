# Phoenix: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Phoenix is one of them.

## Data regime (appears to be)

A US open data regime. Phoenix appears to publish service requests through its open data portal and to report pavement condition and a pavement maintenance programme from its street transportation department. If that holds, Phoenix tests a hot, dry city where heat rather than freeze and thaw drives pavement wear.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition rating for city streets | `measured_condition` |
| Repair output | Miles treated in the pavement maintenance programme | `program_output` |
| Demand | Service requests with a pothole type | `reported_demand` |
| Spending | Pavement maintenance spending | `spending` |

## Things to watch for in later behaviors

- **Climate.** Pothole patterns differ in a hot, dry city; do not compare seasonality with freeze-thaw cities.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the city publish a network condition figure, and on which scale?
2. Are service requests published with a pothole type?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

6 sources listed, found by web search only; no page was opened. Phoenix has a pavement program with an older full condition report, program pages and an audit. No 311 or pothole request dataset turned up in this search.

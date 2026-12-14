# Barcelona: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Barcelona is one of them.

## Data regime (appears to be)

A Catalan open data regime. Barcelona appears to publish its IRIS citizen requests and complaints on Open Data BCN, with a category for paving, and the city may publish pavement condition or maintenance figures. Sources will be in Catalan or Spanish. If that holds, Barcelona tests a European city whose complaints system is published as open data by theme.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | IRIS requests with a paving category | `reported_demand` |
| Condition | Any pavement condition survey | `measured_condition` |
| Repair output | Paving works counts | `program_output` |
| Spending | Street maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Currency.** Spending will be in euros; a euro spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Categories.** A paving category is broader than potholes; record the category as the data names it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which IRIS themes or areas cover potholes?
2. Is IRIS published as counts or as records?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

4 sources listed, found by web search only; no page was opened. Barcelona's IRIS system for incidents and complaints is published as yearly open data files, and the transparency portal holds an answer to an access request about urban pavement incidents. No pavement condition survey turned up. Open after this run: the IRIS category for the roadway, and whether the city publishes any pavement condition index.

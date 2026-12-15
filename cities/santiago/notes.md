# Santiago: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Santiago is one of them.

## Data regime (appears to be)

A Chilean regime. Greater Santiago is split among many comunas, and the national public works and housing ministries may hold more pavement data than any one municipality; the Municipality of Santiago covers only the centre. Sources will be in Spanish. If that holds, Santiago tests a fragmented metropolis where the national level holds the data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | National pavement condition surveys covering urban roads | `measured_condition` |
| Spending | Paving programmes, possibly national | `spending` |
| Demand | Municipal reports, if published | `reported_demand` |
| Repair output | Paving programme works | `program_output` |

## Things to watch for in later behaviors

- **Boundary.** Record whether a figure covers the comuna of Santiago, the metropolitan region or a national programme.
- **Currency.** Peso spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which body publishes urban pavement condition for the metropolitan region?
2. Does the Municipality of Santiago publish any request data?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

5 sources listed, found by web search only; no page was opened. Santiago is a region of many comunas; street paving is shared between the comunas and the national ministry through SERVIU, which just launched a pothole plan. No comuna-level request dataset or condition index turned up in this search.

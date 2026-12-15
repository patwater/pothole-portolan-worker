# Copenhagen: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Copenhagen is one of them.

## Data regime (appears to be)

A Danish open data regime. Copenhagen appears to publish datasets on its open data portal and to take street reports through a city reporting service; Danish municipalities may rate road condition with a national method. Sources will be in Danish. If that holds, Copenhagen tests a cycling city where bike lanes are part of the pavement question.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Street reports, if published | `reported_demand` |
| Condition | Road condition under a national rating method | `measured_condition` |
| Spending | Road maintenance in the city budget | `spending` |
| Policy | Maintenance standards for roads and cycle tracks | `policy` |

## Things to watch for in later behaviors

- **Cycle tracks.** Record whether a figure covers roads, cycle tracks or both.
- **Currency.** Krone spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Are street reports published as open data?
2. Which rating method does the city use for road condition?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

7 sources listed, found by web search only; no page was opened. Copenhagen runs a reporting app (Giv et praj) and answers council questions on potholes in public papers, with a 2025 council paper on road renewal. No open report dataset or named condition index turned up in this search.

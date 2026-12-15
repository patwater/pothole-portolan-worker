# Milan: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Milan is one of them.

## Data regime (appears to be)

An Italian open data regime. Milan appears to publish many datasets on its open data portal, including reports to the city, and may report road maintenance contracts and spending. Sources will be in Italian. If that holds, Milan tests an Italian city where road maintenance runs through large framework contracts.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Citizen reports with a road category | `reported_demand` |
| Spending | Road maintenance contracts and spending | `spending` |
| Repair output | Resurfacing works counts | `program_output` |
| Condition | Any road condition survey | `measured_condition` |

## Things to watch for in later behaviors

- **Currency.** Euro spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Are citizen reports published as open data with a road category?
2. Is there any network road condition survey?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

4 sources listed, found by web search only; no page was opened. Milan's regime looks thin from search: an open data service, a metropolitan roads document and press leads. No condition index, request dataset or audit turned up.

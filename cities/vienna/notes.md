# Vienna: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Vienna is one of them.

## Data regime (appears to be)

An Austrian open data regime. Vienna appears to publish many city datasets on its open government portal and to run Sag's Wien, a citizen reporting app; it may also report street maintenance through its roads department. Sources will be in German. If that holds, Vienna tests a city with strong open data but possibly little published pavement data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Sag's Wien reports with a road category, if published | `reported_demand` |
| Condition | Any road condition survey | `measured_condition` |
| Repair output | Street works counts | `program_output` |
| Spending | Road maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Currency.** Euro spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Are Sag's Wien reports published as open data?
2. Does the roads department publish a condition survey?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

7 sources listed, found by web search only; no page was opened. Vienna has a reporting app (Sag's Wien) and a roads department that publishes a performance report. No published condition index or open report dataset turned up in this search.

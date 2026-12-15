# Lisbon: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Lisbon is one of them.

## Data regime (appears to be)

A Portuguese open data regime. Lisbon appears to publish datasets on its open data portal and to take street reports through its Na Minha Rua service. Sources will be in Portuguese. If that holds, Lisbon tests a southern European city with cobbled pavements beside asphalt.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Na Minha Rua reports with a pavement category | `reported_demand` |
| Condition | Any pavement condition survey | `measured_condition` |
| Repair output | Paving works counts | `program_output` |
| Spending | Street maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Surface types.** Record whether a figure covers asphalt, cobbles (calçada) or both.
- **Currency.** Euro spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Are Na Minha Rua reports published as open data?
2. Does the city publish any pavement condition survey?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

5 sources listed, found by web search only; no page was opened. Lisbon has an open data catalog and a reporting channel (Na Minha Rua), but no pavement condition report turned up in this search. Whether the reports are published as data is the open question.

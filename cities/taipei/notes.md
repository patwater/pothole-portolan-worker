# Taipei: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Taipei is one of them.

## Data regime (appears to be)

A Taiwanese open data regime. Taipei appears to publish many datasets on its open data platform, including citizen reports from its 1999 hotline, and its roads office may publish pavement inspection or road smoothness figures. Sources will be in Chinese. If that holds, Taipei tests an East Asian city beside Seoul and Singapore.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 1999 hotline reports with a road category | `reported_demand` |
| Condition | Pavement inspection or smoothness figures | `measured_condition` |
| Repair output | Potholes or road sections repaired | `program_output` |
| Spending | Road maintenance spending | `spending` |

## Things to watch for in later behaviors

- **Currency.** New Taiwan dollar spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Are 1999 hotline reports published with a road category?
2. What measure does the roads office use for pavement condition?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

3 sources listed, found by web search only; no page was opened. Taipei's 1999 hotline has a published table of time limits for each request type, and a commission that runs it. No data.taipei dataset address or pavement condition report turned up in this search.

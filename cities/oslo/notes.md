# Oslo: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Oslo is one of them.

## Data regime (appears to be)

A Norwegian municipal regime with national statistics behind it. Oslo appears to run a municipal agency for roads (Bymiljøetaten), a damage reporting app or service, and a municipal audit office (Kommunerevisjonen) that may have reviewed road maintenance. Statistics Norway's municipal reporting (KOSTRA) may give road spending and possibly condition figures for every municipality, and national bodies may have published estimates of the municipal road maintenance backlog. Sources will be in Norwegian. If that holds, Oslo tests a city where national statistics are standardised across municipalities and winter studded tyres shape wear.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Spending | Road operation and maintenance spending in KOSTRA and the city budget | `spending` |
| Backlog | A national or municipal estimate of the road maintenance backlog | `backlog` |
| Condition | Road condition from a municipal survey, if published | `measured_condition` |
| Demand | Damage reports through the city's reporting service, if published | `reported_demand` |
| Audit | Kommunerevisjonen reports on road maintenance | depends on content |

## Things to watch for in later behaviors

- **National vs city.** A national backlog estimate may cover all municipalities; keep Oslo's own figure separate from any national total.
- **Currency.** Krone spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Has Kommunerevisjonen audited road maintenance in Oslo?
2. Which KOSTRA tables give road spending for Oslo, and is a human landing page available?
3. Does Oslo publish counts of reported or repaired potholes?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

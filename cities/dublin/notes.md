# Dublin: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Dublin is one of them.

## Data regime (appears to be)

A national standard-index regime. Irish local roads appear to be rated on a national pavement surface condition index, and a national oversight body publishes performance indicators for each council that may include those ratings. Dublin City Council takes reports through its own channels and a national fault-reporting site. If that holds, Dublin tests one national index reported council by council.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Pavement surface condition ratings for regional and local roads, by council | `measured_condition` |
| Output | Kilometres strengthened or resealed per year, in the same indicators | `program_output` |
| Demand | Reports through the council and a national fault-reporting site | `reported_demand` |
| Spending | Road grants and council road spending | `spending` |
| Audit | Local government audit or oversight reports on roads | depends on content |

## Things to watch for in later behaviors

- **Index.** Record the index name and scale exactly as the national indicators give them.
- **Currency.** Euros.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which national body publishes the condition ratings by council, and for which years?
2. What share of Dublin City's roads was rated, and when?
3. Do the oversight indicators cover repair output?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eleven sources listed, found by web search only; no page was opened. Dublin's regime is a national rating system applied by the council, as the scout expected. Dublin City Council's 2020 report on additional road maintenance investment has an appendix of PSCI ratings, and data.gov.ie carries the council's road network, road schedule and annual roads maintenance works programme. National context comes from the Department of Transport's needs study and focussed policy assessment on regional and local roads, a 2018 to 2024 regional road survey analysis, and TII's national road network indicators for 2024. The council's road maintenance pages explain how defects are reported.

Open after this run: whether a newer PSCI survey of the city exists than the 2020 report; whether the council publishes request counts from its online reporting; how the needs study treats Dublin City.

## Extract result (2026-12-13)

No claims. None of the three fetched sources gives a Dublin City figure.

- **Maintaining roads page (dublincity.ie).** Links and a one-line statement of purpose; no number.
- **Regional road network survey analysis (LASNTG, May 2026).** A national slide deck on the 13,300 km regional road network surveyed in 2011, 2018 and 2024 (roughness, rutting, skid resistance, PSCI). It names "660 km County Dublin" as one slice of the network but reports every condition figure nationally, and its PSCI rating is limited to rural roads. Useful context for the national method, not a city figure.
- **TII network indicators 2024.** National roads only.

Every city-specific source failed at fetch: the council meetings host answered 403 to robots.txt, and data.gov.ie answered 429 (rate limited) for all three datasets, which may pass on a later try.

Listed for the next fetch, all found by web search and not opened: the council's 2024 annual report and its 2025 service delivery progress report on dublincity.ie (a host that fetched cleanly), which usually carry the national performance indicators for roads; the National Oversight and Audit Commission's 2023 indicator report (a copy on Monaghan County Council's site), which should give Dublin City's PSCI shares beside every other council; and the 2014 to 2019 indicator trend report on localgov.ie. Stage set back to discovered.

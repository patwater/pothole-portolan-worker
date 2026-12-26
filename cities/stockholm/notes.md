# Stockholm: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Stockholm is one of them. Scope: Stockholms stad (the municipality), not Stockholm County or Region Stockholm.

## Data regime (appears to be)

A Swedish municipal regime with national bodies behind it. The city's traffic office (Trafikkontoret, under the traffic committee, trafiknämnden) appears to manage municipal streets and to report in its annual operating report (verksamhetsberättelse) and committee papers; the city's audit office (Stadsrevisionen) may have reviewed street maintenance. National bodies may add context: the Swedish Transport Administration (Trafikverket) for state roads, the Swedish Association of Local Authorities and Regions (SKR) for municipal street maintenance backlog, and the municipal key figures database (Kolada) for spending per inhabitant. Damage reports appear to go through a city reporting service (Tyck till or a similar app). Sources will be in Swedish. If that holds, Stockholm tests a Nordic capital, beside Oslo and Helsinki, where studded winter tyres shape wear and the city's own annual reports carry the figures.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Spending | Street operation and maintenance in the traffic committee's budget and annual report | `spending` |
| Condition | Street condition from a municipal survey, if published | `measured_condition` |
| Backlog | A maintenance backlog (underhållsskuld) stated by the city or by SKR | `backlog` |
| Oversight | Stadsrevisionen reports on street maintenance | depends on content |
| Demand | Damage reports through the city's reporting service, if published | `reported_demand` |
| Repair output | Potholes repaired or square metres repaved, if published | `program_output` |

## Things to watch for in later behaviors

- **City, not state roads.** Keep the city's street network apart from Trafikverket's roads inside the municipality.
- **Currency.** Swedish kronor spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Winter.** Studded tyres and winter maintenance may be bundled with street maintenance in budgets; record what a figure covers.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Report and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the traffic office publish a street condition survey or a backlog figure?
2. Does the traffic committee's annual report give potholes repaired or repair times?
3. Has Stadsrevisionen reviewed street maintenance?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

Nine sources listed, found by web search only; no page was opened. By type: 6 audit, 2 budget, 1 agency_page. The audit office (Stadsrevisionen) publishes an annual report on each committee, and its reports on the city's traffic committee for 2021, 2022 and 2023 are the strongest leads, with the auditors' 2024 statement on the committee, the city-wide audit report for 2025 and the audit office's own account of 2025. Spending comes from the city's 2025 annual report and the executive board's proposed 2026 budget. No street condition survey, backlog figure or pothole repair count for the city turned up, and no traffic committee operating report (verksamhetsberättelse) for the city surfaced in search.

Passed over: Region Stockholm also has a trafiknämnd, for public transport, and its annual report for 2025 came up first for the city committee's name; it is not the street authority and was not listed. Trafikverket's Stockholm news on state road resurfacing was not listed, since state roads are outside scope. Documents on insynsverige.se, a third-party mirror of municipal papers, were not listed because the search did not say which municipality they come from. Party budget proposals other than the executive board's were not listed.

Notes for Fetch: the audit reports sit on both start.stockholm.se and start.stockholm, as the search returned them.

Open questions: whether the traffic office reports street condition or a backlog at all; where the city traffic committee's own operating report is published (meetingspublic.stockholm.se is the likely place); whether the 2024 audit annual report on the committee exists.

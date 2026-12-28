# Medellin: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for a dozen more cities; Medellin is one of them.

## Data regime (appears to be)

A Colombian municipal regime of development-plan indicators and oversight bodies. Road maintenance in Medellin appears to sit with the Secretaría de Infraestructura Física, which may report square metres of road surface repaired or kilometres rehabilitated against targets in the municipal development plan. The city's open data portal (MEData) may hold indicator tables. Oversight comes from the Contraloría General de Medellín, which may audit road maintenance contracts, and from the citizen monitoring programme Medellín Cómo Vamos, which may publish perception surveys on road condition. If that holds, Medellin is a second Colombian city beside Bogotá, whose IDU appears to run a formal condition inventory, and tests whether a city without such an inventory reports anything beyond output targets.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Output | Square metres of road repaired, potholes filled, kilometres rehabilitated | `program_output` |
| Spending | Road maintenance budget lines and contracts | `spending` |
| Oversight | Contraloría audits of road maintenance | `policy`, `backlog` |
| Condition | Possibly a road condition inventory or a share of roads in good state | `measured_condition` |
| Perception | Survey satisfaction with road condition | `reported_demand` at most, never condition |

## Things to watch for in later behaviors

- **Perception is not condition.** A survey share satisfied with the roads says how residents feel, not what the pavement is; never present it as condition.
- **Output is not condition.** Square metres repaired are `program_output`.
- **Language and units.** Sources will be in Spanish; amounts in Colombian pesos (COP), often in millions. Record the currency and the year.
- **Index.** Do not assume a PCI. If a condition measure turns up, record its name, scale, survey year, share of the network surveyed and method, and never convert without a cited crosswalk.
- **Record-level data.** Rule 7 applies to any citizen request data: aggregates only.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does Medellin publish any condition inventory of its road network?
2. What output targets does the current development plan set for road maintenance, and what was reported against them?
3. Has the Contraloría audited road maintenance recently?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

10 sources listed, found by web search only; no page was opened. The strongest strand looks like the development plan's indicative plan: its 2024 formulation and two follow-ups (to 31 December 2025 and 31 October 2026), which should give road maintenance targets and results. The city's press room supplies pothole counts and spending figures across two administrations (six news pages), and a seventh news page describes a technology-based diagnosis of the road network, the only lead for a condition measure.

Not found: no Contraloría General de Medellín audit of road maintenance turned up in two searches (results were the city's own internal control reports and the departmental Contraloría of Antioquia), and no Medellín Cómo Vamos report page with road figures; press coverage of its 2025 survey exists but was not listed. No open data portal dataset on road requests was found or listed.

Open after this run: whether the road diagnosis produced a published condition index and where; which indicative plan indicators cover road maintenance and their units; whether the press room counts reconcile with the plan follow-ups. City news pages are output claims at best and should be checked against the plan follow-ups. The press room's slug addresses were listed rather than the `?p=` short links.

## Extract result (2026-12-28)

19 claims written by `scripts/extract_medellin.py`; six peso amounts held (see below). Every source listed by Discover was archived, and all ten are text-bearing.

- **Road network state score.** The strongest find. Indicator 4.1.3 of the 2024-2027 indicative plan, "Estado de la malla vial", is a 0 to 10 score the Secretaría de Infraestructura Física computes in its SGVial system from the International Roughness Index of the flexible-pavement network. The baseline, the 2024 and 2025 results, the October 2026 value and the 2027 target are read from the two follow-ups and the formulation, and checked against each other. The follow-ups say the score is updated when interventions are loaded, and a December 2025 news item says the road inventory and diagnosis had not been updated in the field since 2014, so a change in the score may reflect recorded works rather than new measurement. It is the city's own index, not a PCI, and stays provisional.
- **Kilometres maintained.** Urban road maintained (4.1.1.2) and rural road intervened (4.1.1.3), as 2024, 2025 and cumulative to October 2026; the 2025 figure is the difference of two running totals, checked against the kilometres stated in the observations. Program output.
- **Potholes filled.** Press room counts for both administrations: 2020, 2020 to 2022, part of 2024, to September 2025 and to October 2026. Program output, provisional, mostly lower bounds.
- **Resident reports.** About 39,300 ReportesMed requests in 2020 to 2022 (reported demand), and a February 2021 registry of reported potholes (backlog). Neither measures the roads.
- **2020 share in fair or bad state.** One press sentence with no index or method; measured_condition but provisional, and not comparable with the score.

Held, not written: six spending figures in Colombian pesos (2020 and 2021 contracts, the June 2023 contract, the 2025 contract, the 2024-2027 plan allocation and the 2025 diagnosis contract). The kind_units check does not yet accept COP (proposal 2026-12-13-001), so extract_common held them.

Not written: indicator 4.1.1.1 (urban roads built and improved) is construction; network length figures in two news items disagree in unit and carry no method; the 2023 contract article's 28 km and 10,000 potholes are targets for one contract.

## Leads for version 2

- The diagnosis contracted in 2025 (contract 4600105662) should produce a new field inventory and condition survey; look for its results on the Secretaría de Infraestructura Física pages or MEData.
- SGVial itself, if any part is public, for the score's bands and lengths.
- ReportesMed or the city's request system on MEData, for yearly counts of road reports.
- A Contraloría General de Medellín audit of the road maintenance contracts, still not found.

## Assess result (2026-12-28)

Script: `scripts/assess_medellin.py`. All 19 claims re-derive. The plan follow-ups were re-read as `pdftotext -raw` lines, where each indicator row breaks into the four-year target, the code line (baseline, year target, percentages) and a results line; every value was checked against the row's own printed percentages. Seven are supported: the 2027 score target and the six kilometre figures from the follow-ups. Twelve stay provisional: the four score values (the city's own index, updated as works are recorded, with no stated field survey date) and every press-room figure.

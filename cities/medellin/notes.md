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

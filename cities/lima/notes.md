# Lima: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Lima is one of them.

## Data regime (appears to be)

A split, audit-led Latin American regime. Metropolitan Lima is governed by the Municipalidad Metropolitana de Lima (MML) over 43 district municipalities, and road responsibility appears to be divided: the MML and its bodies (such as EMAPE for expressways and the Gerencia de Movilidad Urbana) look after the metropolitan road network, while district municipalities look after local streets. Sources will be in Spanish. Pothole ("baches", "huecos") data appears sparse; the most likely published figures are road maintenance works and spending in budget and transparency portals, and oversight reports by the national audit body, the Contraloría General de la República. If that holds, Lima tests a city where no single body owns the street network and the auditor, not the road agency, is the main public source.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Oversight | Contraloría control reports on road maintenance works | depends on content |
| Spending | Road maintenance lines in the MML budget and Peru's public spending portal | `spending` |
| Repair output | Bacheo or repaving campaigns announced by the MML or EMAPE | `program_output` |
| Condition | Any road condition survey of the metropolitan network | `measured_condition` |
| Demand | Citizen reports, if a reporting channel publishes counts | `reported_demand` |

## Things to watch for in later behaviors

- **Jurisdiction.** Record whether each figure covers the MML's metropolitan network, one district municipality, or all of Lima; never add district figures to metropolitan ones without saying so.
- **Currency.** Peruvian sol (PEN) spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale (for example IRI in m/km), survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the MML or any of its bodies publish a condition survey of the metropolitan road network?
2. Has the Contraloría reported on MML road maintenance or bacheo works?
3. Which budget lines carry road maintenance spending?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

10 sources listed, found by web search only; no page was opened. By type: 2 budget, 1 council_document, 7 other. No pavement condition report, road asset inventory or open data on street reports turned up for the Metropolitan Municipality or EMAPE; the search found no MML pothole or bacheo page with figures. The strongest leads are oversight: a Defensoría del Pueblo press note on metropolitan roads in Lima Norte (2025), a Congress oversight session on the MML bond issue (2024), and press coverage of Contraloría findings on EMAPE works. Spending comes from the Congress budget committee's Lima Metropolitana summary and the Mesa de Concertación's 2020 to 2023 spending analysis. Two Lima Cómo Vamos surveys give resident perception, which is never a measure of condition. PLANMET may hold a road network diagnosis. Three press items are leads only.

Open after this run:
- Whether any body publishes a condition survey (for example IRI) of the metropolitan network; the JICA transport studies for Lima turned up in search and may hold older survey figures.
- The Contraloría control reports themselves: the search found them only on a third-party legal database (vlex.com.pe), which was not listed. Their own copies on the Contraloría's report search would be better.
- Whether the MML's transparency portal or Peru's spending portal (Consulta Amigable) gives road maintenance lines in a form Fetch can archive.
- The Gerencia de Movilidad Urbana resolutions on gob.pe that the search returned look like traffic permits naming companies; none were listed.

This city will likely be thin: no condition index, no request counts, and most figures will be spending or oversight.

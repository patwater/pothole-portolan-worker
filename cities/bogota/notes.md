# Bogotá: working notes

Behavior: Scout, 2026-11-30. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, portals and programmes are leads for Discover to confirm, not facts.

## Data regime (appears to be)

**A municipal pavement programme run by a city institute, with condition and works data that may sit in Spanish-language procurement and budget records rather than in a single open dataset.** This is the non-English, institute-run regime that the pilot agenda proposed for Bogotá. The likely hard part is not the absence of data but finding it, reading it in Spanish, and keeping the method detail intact.

| Strand | What appears to exist | Kind when extracted | Lead (unverified) |
|--------|-----------------------|---------------------|-------------------|
| Condition | A pavement condition survey of the city's road network ("malla vial"), probably run by the city's road institute (the Instituto de Desarrollo Urbano, IDU, which may have been restructured since) and possibly reported as a PCI or a Colombian equivalent | `measured_condition` | Not found yet. Index name, scale, survey year, share of network surveyed and method must all be recorded |
| Works and spending | Maintenance and rehabilitation contracts for the road network, probably visible in the national public procurement portal (SECOP) and in district budget or investment reports | `spending` (for money) or `program_output` (for km or areas repaired, never a money figure) | Not found yet |
| Demand | A citizen request channel for road damage, possibly the district's general contact line (Línea 195) or its PQRS system, with records possibly published on the district open data portal or the national portal datos.gov.co | `reported_demand` | Not found yet. Whether a pothole-specific category exists is unknown |
| Audit and oversight | Reports from the district Comptroller (Contraloría de Bogotá) or the Concejo de Bogotá on road maintenance or pavement management | Depends on the content; a finding about a number must be re-derived from the cited source | Not found yet |
| Plan and targets | Development plan targets (for example, km of network to maintain or intervene each year) | `policy` or `program_output`, depending on whether an outcome or a plan is stated | Not found yet |

## Things to watch for in later behaviors

- **Language.** Sources will likely be in Spanish. Extract must record the Spanish term behind each statement (for example "malla vial", "intervenido", "PCI" or its Spanish name) in `method` or `caveats`, so a reader can check the original wording. Translations must not change the meaning of a unit or period.
- **Institutional change.** The institute responsible for roads may have changed name or functions over the years. Discover must establish which body published each document and the period it covers, and must not assume that a later body inherited an earlier body's series.
- **Condition index.** Do not assume a PCI. Record the index name as the source gives it. Do not convert to any other index unless a published crosswalk is cited.
- **Survey share.** The condition survey may cover only part of the network, or be run on a rotating cycle. The share of the network surveyed, and the survey year for each segment, must be captured before any network-wide figure is stated.
- **Demand is not condition.** Any citizen request count stays `reported_demand`. It must never sit beside a condition figure as if it measured road condition, and it must never be used to rank Bogotá against other cities.
- **Procurement records are record-level.** SECOP entries can name contractors and sometimes individuals or private addresses. Rule 7 applies. Extract only aggregated totals per year and per programme, and never archive or commit contract-level rows that identify a person.
- **Currency.** Spending is in Colombian pesos (COP). Any conversion must cite the rate, its date and its source, or be left out.
- **Dataset and page ids.** Any portal identifier in this file is a guess until Discover confirms it on the live portal. Fetch must not build a URL from an identifier that has not been confirmed.

## Open questions for Discover and Fetch

1. Which body currently publishes the road condition survey for Bogotá, and under what name does it publish it?
2. Is there a condition index, what is its scale and method, what year was the most recent survey, and what share of the network was surveyed?
3. Is there a pavement management report, audit or planning document with a condition summary that the city has published?
4. Does a pothole or road-damage request category exist in any open citizen-request dataset, and what date range does it cover?
5. Can road maintenance spending be separated from other public works spending in SECOP or the district budget, without mixing in other transport costs?
6. Is there a published count of works completed (km or square metres repaired), and does it state whether it counts repairs or targets?
7. Are the district and national open data portals the only public sources, or are the main records held in agency PDFs that need manual archiving?

## Scout result (2026-11-30)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

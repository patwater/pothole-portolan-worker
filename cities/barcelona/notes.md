# Barcelona: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Barcelona is one of them.

## Data regime (appears to be)

A Catalan open data regime. Barcelona appears to publish its IRIS citizen requests and complaints on Open Data BCN, with a category for paving, and the city may publish pavement condition or maintenance figures. Sources will be in Catalan or Spanish. If that holds, Barcelona tests a European city whose complaints system is published as open data by theme.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | IRIS requests with a paving category | `reported_demand` |
| Condition | Any pavement condition survey | `measured_condition` |
| Repair output | Paving works counts | `program_output` |
| Spending | Street maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Currency.** Spending will be in euros; a euro spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Categories.** A paving category is broader than potholes; record the category as the data names it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which IRIS themes or areas cover potholes?
2. Is IRIS published as counts or as records?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

4 sources listed, found by web search only; no page was opened. Barcelona's IRIS system for incidents and complaints is published as yearly open data files, and the transparency portal holds an answer to an access request about urban pavement incidents. No pavement condition survey turned up. Open after this run: the IRIS category for the roadway, and whether the city publishes any pavement condition index.

## Extract result (2026-12-24)

14 claims written, all provisional, by `scripts/extract_barcelona.py`. Sources are in Catalan (and the request in Spanish); methods are in English. Numbers use the Catalan convention (a dot for thousands, a comma for decimals) and are read with `num_es`.

- **Mobility and Infrastructure service charter** (Carta de Serveis, updated 6 June 2023). Square metres of pavement renewed and repaired, 2018 to 2022 (219,234; 132,812; 77,692; 50,395; 85,191), read from two tables that agree; the 45-day target for programmed, priority Level 1 paving works (90 percent) and the share achieved each year (91.00, 42.86, 36.15, 42 and 45.27 percent). The charter's other indicators (signals, escalators, lifts, signs, crossings) are not pavement figures; its 30-day complaint response maximum applies to all complaints.
- **Transparency resolution, file 2024_EXP_2931065** (request of 18 September 2024, signed 4 November 2024). 174 court cases in progress over accidents and injuries tied to poor pavement, and 822 case files the legal services said they would have to review one by one to give the amounts of final judgments (that part was declined as too large a task). The archived copy is a print of a redacted document; several sentences are cut off, and the one introducing the 822 files is among them, so the claim states only what the sentence says. The spreadsheet of Bcn Butxaca app reports on pavement by district, 2019 to 2023, that the resolution says was delivered with it is not in the archive. No personal names from the document are used.
- **IRIS catalog record** (datos.gob.es). Lists 24 downloads, yearly CSV and XML files for 2014 to 2025, with no counts.
- **Unavailable:** the IRIS resource on Open Data BCN (robots.txt HTTP 403).
- No spending figure was found, so the currency hold (proposal 2026-12-13-001) did not apply here.

**Sources wished for:** an aggregate of IRIS requests in the roadway and pavement categories by year (the yearly CSVs are large and record-level, so an aggregate query or a city summary would be needed); the Excel annex to the transparency resolution; any pavement condition survey or index for the city's roads (none was found by Discover); the street maintenance line of the municipal budget; a newer service charter with 2023 and later figures.

## Assess result (2026-12-24)

`scripts/assess_barcelona.py` re-derived all 14 claims by a second path (`pdftotext -raw` lines for the two PDFs; html.parser nodes for the catalog record). 10 supported, 4 kept provisional, none speculative. The charter prints the pavement row and the Level 1 achievement row twice each, and both copies agree. Kept provisional: the two 2020 figures (the charter says the pandemic depressed that year's indicators) and the two figures from the redacted transparency resolution.

## Draft result (2026-12-24)

`dossier.md` written from all 14 claims (10 supported, 4 provisional). It says plainly that no pavement condition survey and no aggregate of pavement requests were found. Repair performance carries the charter's square metres renewed and repaired and the Level 1 45-day objective, 2018 to 2022, with the caveat that the objective covers programmed priority works, not reported potholes. The transparency answer's court-case figures are reported with the redaction caveat, and no personal names from the document appear.

# Buenos Aires: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Buenos Aires is one of them.

## Data regime (appears to be)

A Latin American open data regime in Spanish. The city government appears to publish citizen service requests (the BA 147 system) on its open data portal, with a pothole (bache) category, alongside road maintenance outputs and budget data. If that holds, Buenos Aires tests whether a Latin American city with a strong portal publishes pothole requests as data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Citizen requests through BA 147 with a pothole category | `reported_demand` |
| Repair output | Potholes repaired or streets resurfaced | `program_output` |
| Spending | Road maintenance in the city budget | `spending` |
| Condition | Any pavement condition survey | `measured_condition` |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Currency.** Argentine pesos, with high inflation; never compare years without a cited deflator.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the BA 147 dataset have a bache category and dates?
2. Is there a condition survey?
3. Which budget line covers road maintenance?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Ten sources listed, found by web search only; no page was opened. Buenos Aires has a large open data portal and a public API, and its citizen contact system takes pothole complaints, but this run did not find the contacts dataset itself; the public administration group on the portal is the place to look. The city's pothole works page and road complaints page are repair and policy leads. The statistics office has two older reports on citizen contacts, and the city's audit office reviewed Buenos Aires Data. Two La Nación stories on potholes and complaints are leads.

Open after this run: the address of the citizen contacts dataset and whether it codes potholes; whether the city publishes any road condition measure; the subject of the SGCBA report 58.

## Extract result (2026-12-13)

One claim written, from the statistics office's report on 2016 complaints about the public way (dated 11 August 2017): 12,098 complaints about pavement and streets, 4.5 per cent of 266,156. Complaints came through the city's single citizen service system (SUACI), by the BA 147 line, web, app and the comunas. The report marks its data provisional and says that a change in complaint counts is not necessarily tied to deterioration, so the claim is reported demand only and potholes are not separated from other pavement complaints. The 2016 total and the 2005 to 2016 series are in the same report but are not about pavement, so they stay out.

Nothing else gave a figure. The 2012 statistics report has yearly totals with no pavement row. The auditor's audit of the open data portal is about portal systems. Report 58 has no figures in the pages fetched. The open data group page archived as a 247 byte shell, and the API guide says the portal's CKAN API has no datastore, so a contacts dataset would have to be found through package_search and read as a file. The two La Nación stories stay leads. The pothole works page and the road complaints page were unavailable.

Next: Assess. A later Discover could search the portal for the SUACI contacts dataset; nothing was listed this run, because no dataset id was confirmed.

## Assess result (2026-12-13)

The one claim re-derived from `pdftotext -raw` lines: the pavement row of Cuadro 1 and the first column of both by-comuna tables all give 12,098, and 12,098 of 266,156 reproduces the listed 4.5 per cent. It stays provisional because the report marks its data provisional. Next: Draft.

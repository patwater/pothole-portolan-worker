# Montreal: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Montreal is one of them.

## Data regime (appears to be)

A Quebec open data regime in French. The city appears to publish 311 requests and complaints on its open data portal, a road condition index (possibly an indice de condition) by street segment, and repair outputs from its potholes programme, with reports from the Vérificateur général. If that holds, Montreal tests a French-language Canadian city with segment condition on an open portal.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Requêtes 311 with a pothole (nid-de-poule) type | `reported_demand` |
| Condition | Road condition index by segment on the open data portal | `measured_condition` |
| Repair output | Potholes filled per year | `program_output` |
| Audit | Vérificateur général reports on road maintenance | depends on content |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Currency.** Canadian dollars; no conversion without a cited rate.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. What index does Montreal publish, on what scale and year?
2. Is there a nid-de-poule request type with dates?
3. Has the Vérificateur général audited roads?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Seven sources listed, found by web search only; no page was opened. Montreal is the strongest open-data city in this batch. Demand has the 311 requests dataset in three resources (archives to 2021, and 2022 to date); repair has a dataset of mechanised pothole filling works with a summary table; condition has a dataset of pavement condition indicators for the road network. The city's page on year-round road maintenance is context.

Open after this run: the index name, scale and survey year in the condition indicators dataset; whether the filling works dataset counts potholes or tonnes; how the 311 dataset codes potholes.

## Extract result (2026-12-13)

One claim. Script: `scripts/extract_montreal.py`. The city's road maintenance page (updated 21 February 2023) says it repairs between 120,000 and 200,000 potholes a year on the arterial network alone; written as a program_output range, provisional.

What the catalog pages say, without values:

- **Pavement condition surveys.** Survey campaigns with multifunction vehicles: 2024 arterial network (RAAV), 2022 local network, 2020 and 2018 arterial, 2015 and 2010 the complete network. Each year has a CSV and a GeoPackage, plus a 2020 to 2022 condition map in PDF. The index names and scales are not on the catalog page.
- **Mechanised pothole filling works.** Since December 2016 the central road infrastructure service (SIRR) has filled potholes with all-in-one machines that log a GPS point per filling. Manual repairs and the boroughs' repairs are not included, work is concentrated on the arterial network, and the raw rows hold duplicates; a corrected summary table (bilan) exists as an XLSX.
- **311 requests.** Resources from 2014 to date.

Every download URL points to donnees.montreal.ca, which refused by robots.txt. Listed for the next fetch: schema reads (limit=0, fields and row total only) through the Données Québec datastore API for the 311 resource from 2022, the 2024 arterial and 2022 local survey CSVs and the 2020 filling CSV. Aggregate SQL queries follow once the fields are known. The XLSX summary has no datastore copy and stays out of reach. Stage set back to discovered.

## Extract result, second pass (2026-12-24)

Four claims, all provisional, by `scripts/extract_montreal.py`. Every datastore schema read listed on 2026-12-13 came back unavailable on 2026-12-21 (disallowed by robots.txt for this user agent), so no dataset value could be read and the city is not sent back to discovered; the draft goes forward on the city's own statements.

- **Road maintenance page (February 2023).** The 120,000 to 200,000 potholes a year on the arterial network (first pass), and the crack sealing practice: cracks narrower than 1.9 cm get an asphalt-rubber compound, wider ones cold mix (policy). The page also says winter repairs use cold asphalt as urgent but temporary fixes, with hot mix from spring; kept as prose.
- **Pavement condition indicators catalog page.** Six survey campaigns by multifunction vehicle listed from 2010 to 2024 (program_output): 2024, 2020 and 2018 arterial (RAAV), 2022 local, 2015 and 2010 complete network. The city follows the provincial ministry's reading of condition: PCI computed under ASTM D6433 from surface distress, with IRI (ASTM E1926) as an optional ride indicator. The data dictionary has `Indice_PCI`, `Etat_PCI` (an interpretation by road hierarchy), `Indice_IRI`, `Etat_IRI`, segment length and survey date. No values, so no measured_condition claim.
- **311 catalog page.** From an annual average of one million calls, 750,000 requests of all types are created (reported_demand, all request types, no year given). Boroughs code and process requests differently, and target times vary by borough.
- **Filling works catalog page.** Mechanised filling with GPS logging since December 2016 by the central road service (SIRR), arterial network first, borough and manual repairs excluded, raw rows with duplicates. No counts; prose only.

No spending figure is in the archive, so the non-dollar currency hold (proposal 2026-12-13-001) did not come into play; Canadian dollars would pass it in any case.

**Sources wished for:** the 2024 arterial and 2022 local survey CSVs as aggregates (mean PCI and share by `Etat_PCI`, length-weighted), which need a route the robots.txt rules allow; the filling summary table (bilan XLSX); the 311 pothole request type ("nid-de-poule") counted by year; the city's three-year capital program (PDI) lines for road rehabilitation; the Bureau du vérificateur général's reports on road maintenance; the 2020-2022 condition map PDF.

## Assess result (2026-12-24)

`scripts/assess_montreal.py` re-derived all four claims through html.parser lines: 1 supported (the crack sealing threshold), 3 kept provisional (the arterial pothole range, which has no year; the campaign count, since the page lists recent campaigns only; the undated all-types 311 average).

## Draft result (2026-12-24)

`dossier.md` written from the four claims. Condition is described in words (PCI under ASTM D6433, IRI optional, six campaigns) with no measured value; demand gives only the all-types 311 average; repair covers the arterial range, mechanised filling and crack sealing. The missing datasets are listed under what could not be found.

## Draft, revised (2026-12-24)

The summary's opening comparison with other cities was dropped, since nothing archived supports it, and a repeated phrase was removed. The queued draft is withdrawn for re-rendering.

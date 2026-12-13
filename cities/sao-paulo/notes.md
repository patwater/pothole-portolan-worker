# São Paulo: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; São Paulo is one of them.

## Data regime (appears to be)

A decentralised municipal regime in Portuguese. Citizen requests appear to go through the city's 156 service channel, which may publish open data, while pothole repair (tapa-buraco) and resurfacing appear to be run partly by the district subprefectures, with oversight from the municipal court of accounts. If that holds, São Paulo tests a Portuguese-language regime split between central and district bodies.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 156 service requests with a pothole category, possibly on the open data portal | `reported_demand` |
| Repair output | Potholes filled and area resurfaced, possibly by subprefecture | `program_output` |
| Condition | Any pavement condition survey of the city's road network | `measured_condition` |
| Spending | Resurfacing programme budgets | `spending` |
| Audit | Municipal court of accounts reports on paving contracts | depends on content |

## Things to watch for in later behaviors

- **District totals.** Figures by subprefecture must not be summed unless the source gives the city total or states that the districts are complete.
- **Language and currency.** Record the Portuguese term behind each figure; Brazilian reais, no conversion without a cited rate.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the 156 open data have a pothole category and a date range?
2. Who publishes potholes filled and area resurfaced, and how are they defined?
3. Is there any network condition survey?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Twelve sources listed, found by web search only; no page was opened. São Paulo has an ouvidoria and a 156 service channel that publish summaries, and auditors who have looked at resurfacing. Leads are the Ouvidoria Geral's executive summaries for August 2025, September and March 2026, a news item on the 156 centre's daily volume, the tapa-buraco programme release, the Subprefeituras' access-to-information and accounts pages, the Controladoria's 2018 technical note on SIURB, the Obras audits pages, and a TCM judgement plus press on TCM findings about the Asfalto Novo resurfacing programme.

Open after this run: whether 156 request data is published as a dataset; what the TCM judgement covers; whether any condition survey of the network exists.

## Extract result (2026-12-13)

`scripts/extract_sao_paulo.py` writes 13 claims, all provisional, and holds 3 spending claims in Brazilian reais until the publish check accepts that currency (proposal 2026-12-13-001): the July 2023 budget transfer to Tapa Buraco reported by the press, and the approved and paid sums for budget item 1137, Pavimentação e Recapeamento de Vias, in the Subprefeituras' final 2025 accounts.

- **Reported demand.** The Ouvidoria Geral's monthly executive summaries give "Buraco e Pavimentação" manifestations for August 2024 and 2025, September 2025 and 2026, and March 2025 and 2026, each read from the year-on-year chart and checked against the month's ranking chart. These are complaints to the ombudsman, not SP156 requests, and the subject also covers paving of unpaved streets and repairs to bridges and tunnels. The 2022 SP156 release gives only the central's daily call volume across all services.
- **Backlog and repair output.** The April 2019 release gives about 38 thousand open SP156 pothole requests, 230,568 potholes repaired in 2018, 26,407 repair operations in the first quarter of 2019, and a drive goal of a thousand potholes a day.
- **Audit and goal.** The 2023 Folhapress report on the TCM inspection gives the inspection's size and findings and the mayor's goal of 20 million square metres resurfaced by the end of 2024, against a network the report puts at 187 million square metres.
- **No claim.** The TCM judgement ACO-UTR-265/2026 rejected a challenge to the 2024 road maintenance tender (Edital 01/SMSUB/Cogel/2024) and gives no figure. The SMSUB and Obras audit pages list no current-year audit of paving.

Not found in any archived source: a pavement condition survey or index, SP156 pothole request counts by year, and actual citywide spending on pothole repair. The SP156 open data, if it exists, would be the next source to look for.

## Assess result (2026-12-13)

`scripts/assess_sao_paulo.py` re-derived all 13 claims by a second path: the Ouvidoria pairs from the `pdftotext -layout` lines of each comparison chart (September's pair also agrees with the report's +60.9 percent), and the news figures from html.parser lines. 6 are supported (the Ouvidoria counts) and 7 stay provisional by judgment, because they come from news releases or a press account. None is speculative.

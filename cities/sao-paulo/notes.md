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

# Vancouver: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Vancouver is one of them.

## Data regime (appears to be)

A Canadian open data regime. The City of Vancouver appears to publish 311 contact centre data on its open data portal, a pavement condition dataset or index for city streets, and street maintenance figures in its capital plan and annual reports. If that holds, Vancouver tests a Canadian city where 311 data may be published as aggregates rather than records.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 contact centre data, possibly aggregated by service type | `reported_demand` |
| Condition | A pavement condition index for city streets | `measured_condition` |
| Spending | Street maintenance and rehabilitation in the capital plan | `spending` |
| Repair output | Potholes repaired per year | `program_output` |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Currency.** Canadian dollars; no conversion without a cited rate.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is 311 data published as records or aggregates?
2. What is the condition index and year?
3. Does the capital plan give a road backlog?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Seven sources listed, found by web search only; no page was opened. Open data covers both strands. Demand has the 3-1-1 service requests dataset, its 2009 to 2021 archive and a case volume dataset; condition has a pavement condition rating dataset on the same portal. Two city records releases came up in pavement and pothole searches and may hold internal figures; their subjects are unconfirmed.

Open after this run: the rating scale and survey year in the pavement condition dataset; whether 3-1-1 pothole cases carry close dates; the subjects of releases 2024-313 and 2023-464.

## Extract result (2026-12-13)

No claims. The three fetched portal pages are script-rendered shells: the archived HTML holds the dataset title and nothing else, so no field, scale or value can be read. The pavement dataset's title reads "Pavement condition rating 2020", which suggests a single survey year. The case volume dataset answered 404, and vancouver.ca (the data and maps page and both records releases) refused by robots.txt.

Listed for the next fetch: dataset metadata from the portal's Explore API for the pavement condition rating, the 3-1-1 service requests and the 2009 to 2021 archive (fields, description and record count, no records). Aggregate group_by queries follow once the field names are known. Stage set back to discovered.

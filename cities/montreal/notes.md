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

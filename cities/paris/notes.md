# Paris: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Paris is one of them.

## Data regime (appears to be)

A French open data regime. The city appears to publish anomalies reported through its Dans ma rue app on its open data portal, with a roadway (chaussée) category, alongside the city budget and roadway maintenance plans. Sources will be in French. If that holds, Paris tests a European app-based reporting stream published as open data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Dans ma rue anomaly reports with a roadway category | `reported_demand` |
| Repair output | Roadway works completed, possibly in city reporting | `program_output` |
| Spending | Roadway maintenance in the city budget | `spending` |
| Condition | Any roadway condition survey | `measured_condition` |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Categories.** An app category such as roadway damage is broader than potholes; record the category as the data names it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which Dans ma rue categories cover potholes?
2. Is there a condition survey of city roads?
3. Which budget line covers roadway maintenance?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eight sources listed, found by web search only; no page was opened. Demand has DansMaRue, the city's anomaly reporting dataset, published on data.gouv.fr; the city's annual report pages on DansMaRue for 2022 and 2023 may give totals by category. Condition is the gap: no road condition index turned up, only a road surface plan dataset that maps carriageways. The Cour des comptes report on road policy in Ile-de-France (September 2025) is the oversight lead.

Open after this run: whether DansMaRue codes potholes separately from other road defects; whether Paris publishes any pavement condition measure; whether the Cour des comptes report covers the city's own streets.

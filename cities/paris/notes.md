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

## Extract result (2026-12-13)

Three claims written, all reported demand from the city's annual report pages on Dans Ma Rue. The 2021 page (archived as paris-cdn-2022-11, whose PDF title names a 2020 cycling page though its contents are the 2021 Dans Ma Rue page) gives 4,206 roadway (Chaussée) reports among 55,937 handled by the road services, with counts by category. The 2023 page gives 62,598 reports for the road services and the roadway's share, 6.1 per cent, but no counts by category. The 2022 page gives the same kind of shares and is not used, since 2023 is newer. The roadway category covers any carriageway defect, not potholes alone.

The Cour des comptes report on road policy in Ile-de-France (September 2025) says Paris has no complete diagnosis of the condition of the boulevard périphérique's roadway, bought a computer-aided management tool in 2024 with 2025 survey data still to be integrated, and renews road surfaces late in their life. It states the city's 2023 road spending in euros (operating and investment, with the périphérique split out), which stays out of the ledger until the publish check accepts a euro unit (proposal 2026-12-13-001). The data.gouv.fr dataset pages and the road surface plan page have no aggregate figures, and the record-level Dans Ma Rue CSV is not used.

Follow-up for Monitor: the dataset page links the city's own copy at opendata.paris.fr (dataset id dans-ma-rue), whose Explore API could give counts by type and year without records. Not listed this run.

Next: Assess.

## Assess result (2026-12-13)

All three claims re-derived from `pdftotext -raw` lines and marked supported. Each year's road services total comes from the chart's series line rather than the trend text; the 2023 page's series repeats the 2021 total, which confirms that the oddly titled 2021 file is the 2021 page. The roadway count of 2021 divided by that year's total rounds to the shown 8 per cent. Next: Draft.

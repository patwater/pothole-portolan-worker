# Mumbai: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Mumbai is one of them.

## Data regime (appears to be)

A seasonal and court-watched regime. The municipal corporation appears to take pothole complaints through an app and portal, publish counts during the monsoon, and spend heavily on concreting roads, while the Bombay High Court has heard public interest cases on potholes that may have produced affidavits with figures. If that holds, Mumbai tests a regime where courts and the monsoon drive what is published.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Pothole complaints through the municipal corporation's app or portal | `reported_demand` |
| Repair output | Potholes filled and roads concreted | `program_output` |
| Spending | Road budget and concreting contracts in the municipal budget | `spending` |
| Court record | Affidavits or orders in pothole cases before the High Court | depends on content |
| Condition | Any road condition survey by the municipal corporation | `measured_condition` |

## Things to watch for in later behaviors

- **Seasonality.** Counts may cover the monsoon only; record the period exactly.
- **Court documents.** A figure in an affidavit is the filer's statement; record who filed it.
- **Currency.** Indian rupees; the financial year runs April to March.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the municipal corporation publish complaint or repair counts, and for which periods?
2. What figures appear in the court record?
3. How much of the road budget goes to concreting, and does any source measure condition?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Ten sources listed, found by web search only; no page was opened. Mumbai's sources are, as the scout expected, seasonal and press-heavy. No BMC primary document turned up in this run: the complaint counts from the Pothole QuickFix app and the live dashboard, the concreting cost claims and the High Court proceedings were all found through Free Press Journal, Outlook, ThePrint and Indian Kanoon. They are listed so Fetch and Extract can trace each figure to a BMC or court record, and none can be a claim on its own. Indian Kanoon carries one judgment text, which is a court record.

Open after this run: the address of the BMC live pothole dashboard and whether it can be archived; the BMC budget document for roads; which High Court orders carry figures.

# Johannesburg: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Johannesburg is one of them.

## Data regime (appears to be)

A municipal-entity regime. Roads appear to be run by a city-owned roads agency that publishes annual reports with pothole repair counts and perhaps a visual condition index from national road assessment methods, under the national Auditor-General's municipal audits. If that holds, Johannesburg tests a regime where an arm's-length agency reports to the city in annual reports.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A visual condition index or similar from the roads agency's network assessment | `measured_condition` |
| Repair output | Potholes repaired against targets in the agency's annual report | `program_output` |
| Demand | Reports through the agency's app or the city's call centre | `reported_demand` |
| Spending and backlog | Road maintenance budget and a backlog estimate | spending or backlog |
| Audit | Auditor-General findings on the roads agency | depends on content |

## Things to watch for in later behaviors

- **Targets versus results.** Annual reports may state targets and results side by side; record which is which.
- **Currency.** South African rand; the financial year appears to run July to June.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. What condition index does the roads agency use, and when was the network last assessed?
2. What do annual reports say about potholes repaired against targets?
3. Is any complaint data published?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eleven sources listed, found by web search only; no page was opened. Johannesburg's regime is agency reporting under audit, as the scout expected. The Johannesburg Roads Agency's 2024/25 integrated report, its 2022/23 report, two Q2 performance reports and its State of Joburg's Road Network paper are the main leads, with the city's 2025 annual integrated report, the citizens' version, the council oversight report, the 30 June 2025 financial statements and a 2026 SCOPA presentation. Daily Maverick's March 2026 pothole analysis and its September 2026 report on a R10bn need are journalism and leads only.

Open after this run: whether JRA reports a visual condition index and its survey year; how JRA counts potholes repaired; what the Auditor-General found on the road performance indicators.

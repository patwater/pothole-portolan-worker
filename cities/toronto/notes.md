# Toronto: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Toronto is one of them.

## Data regime (appears to be)

A Canadian asset-management regime. The city appears to publish 311 service requests as open data, pothole repair counts from Transportation Services, and pavement condition in its asset management plan, possibly as a pavement quality index rather than a PCI, with Auditor General reports on road maintenance. If that holds, Toronto tests a Canadian index and the asset management plans that Ontario requires.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Pavement condition in the city's asset management plan, possibly a pavement quality index | `measured_condition` |
| Demand | 311 Toronto service requests with a pothole type | `reported_demand` |
| Repair performance | Potholes repaired per year, possibly in news releases or a dashboard | `program_output` |
| Spending and backlog | Road rehabilitation budgets and a state-of-good-repair backlog | spending or backlog |
| Audit | Auditor General reports on road repair contracts or maintenance | depends on content |

## Things to watch for in later behaviors

- **Index.** Record the index name exactly; a pavement quality index is not a PCI.
- **Currency.** Canadian dollars; no conversion without a cited rate.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. What index does Toronto use, on what scale, and for which road classes?
2. Does the open 311 data have a pothole type and a date range?
3. How large is the reported state-of-good-repair backlog for roads, and how is it defined?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eleven sources listed, found by web search only; no page was opened. Toronto's sources lean on service standards and asset management rather than a published PCI. Leads are the potholes page, the 311 service standard dashboard, the corporate asset management plan release and the 2025 Transportation Services budget book. The Auditor General has many Transportation Services files, and two auditee index pages list them, but no pavement audit is confirmed; seven background files from 2023 to 2026 are listed so Fetch can read their titles.

Open after this run: whether Toronto publishes a pavement condition index; whether the 311 dashboard gives pothole repair times; which Auditor General files, if any, cover roads.

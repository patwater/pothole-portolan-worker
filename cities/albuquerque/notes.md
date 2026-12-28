# Albuquerque: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for more cities; Albuquerque is one of a batch of US cities with different state settings.

## Data regime (appears to be)

A sparse to mixed regime. Albuquerque appears to run a 311 Citizen Contact Center and to publish some 311 data on its open data site, and the Department of Municipal Development appears to manage street maintenance and a pavement management programme. Street work appears to be funded through general obligation bonds approved by voters every two years and through a transportation infrastructure tax, so bond programme documents may carry resurfacing lines. The Office of the City Auditor or the Office of Inspector General may have reviewed street maintenance. If that holds, Albuquerque tests a dry-climate city in a smaller state where funding documents may be the strongest strand.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Condition | A pavement condition index from a pavement management system | `measured_condition` |
| Output | Potholes filled and lane miles treated | `program_output` |
| Spending | Street rehabilitation in bond and capital programmes | `spending` |
| Oversight | City auditor reports | `policy`, `response_time` |

## Things to watch for in later behaviors

- **Bond cycles.** General obligation bond programmes run on two-year cycles; record the cycle each figure belongs to and whether it is planned or spent.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the Department of Municipal Development publish a network condition figure, and from which survey year?
2. Does the city publish 311 pothole requests, and do they carry close dates?
3. Has the City Auditor reviewed street maintenance?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-27)

12 sources listed, found by web search only; no page was opened. Types: 2 budget, 2 audit, 1 council_document, 4 agency_page, 3 other (a 2004 progress indicator, the 2024 year in review and a state report card). Funding documents are the strongest current strand: the street projects of the 2025 bond cycle and the 2025 capital request summary. Condition evidence found so far is old: a 2008 department briefing on street maintenance and rehabilitation and a 2004 progress report indicator. The Office of Internal Audit has an asset management audit (23-101) whose scope is unconfirmed.

Not listed: the department publishes a street conditions map layer on its ArcGIS server, which suggests a current condition rating exists, but map and feature services are not listed under the fetch rules; a published summary of it would be the lead to look for. A 311 service request map service also exists and is not listed for the same reason. Several cabq.gov document addresses carry spaces, written here as %20.

Open after this run: whether a current pavement condition index is published outside the map layer, and from which survey year; whether 311 performance reports break out pothole requests; what audit 23-101 covers. Albuquerque may be thin on current condition and response time figures.

## Extract result (2026-12-28)

14 claims. Script: `scripts/extract_albuquerque.py`. All twelve archives opened; none is a block page. As Discover expected, the condition evidence is old.

- **Condition.** The department's June 2008 briefing to the 21st Century Transportation Task Force counts lane miles rated poor or very poor on its Surface Defect Index (ratings 1999 to 2007; the four rating groups sum to about the network total). The 2004 Progress Report's indicator table gives 1999 ratings by lane mile for arterial and residential streets; poor and very poor shares are computed from it. Its 2004 figures are estimates from the 1999 ratings and are not used. Secondhand: the ASCE New Mexico 2012 report card cites a 2011 Albuquerque roads survey (shares sum to 100).
- **Need.** The 2008 briefing's total maintenance need (its three parts sum to it within rounding) and the report card's mill-and-inlay cost for poor and very poor lane miles.
- **Spending.** The 2008 programme size and its 2000-2007 investment; the 2025 street bond question (equal to its listed total), its major paving rehabilitation line (the same in the 2025 capital request summary), and the streets division's 2025 request. The request summary's total column does not equal the sum of its five cycles for the streets row, so only the 2025 column is used.
- **Outputs.** Lane miles treated 2000-2007 (the four treatments sum to the total); potholes repaired in 2024 from the Mayor's Year in Review, whose file name marks it as a draft.
- **Demand.** 311 calls about Municipal Development in November 2026, for the whole department, not potholes alone.

Not written: the asset management audit 23-101 (capital asset accounting, not pavement); the internal audit FY2025 annual report; the department home page, FAQ and street repair request page (reporting routes, no target).

### Leads for version 2

Not added to sources.yaml in this run.

- The department's street conditions map layer on its ArcGIS server suggests a current rating exists; a published summary of it, or a pavement management report, would replace the 2008 figures.
- The 311 service request data, if published with a pothole type, for counts of pothole reports (reported demand only).
- The 2011 Albuquerque roads survey cited by the ASCE report card, from the city itself.

## Assess result (2026-12-28)

Script: `scripts/assess_albuquerque.py`. All 14 claims re-derived from raw PDF lines or parsed HTML, with the checks the sources allow (treatments against their total, the need's parts, the 1999 table recomputed, the report card's shares, the bond question against its total, the paving line in two documents). 8 supported: the 2008 programme, investment and lane miles treated, the 1999 shares, the 2025 bonds and paving line, and the November 2026 311 count. 6 provisional: the 2008 condition count and need, the two report card figures, the initial capital request and the Year in Review's pothole figure. None speculative.

## Draft result (2026-12-28)

`dossier.md` written from all 14 claims (8 supported, 6 provisional). The 1999 shares, the 2008 count and the report card's 2011 shares sit in one table or paragraph each, on their own scales, unconverted. The 311 figure is a department-wide call count with its disclaimer. Gaps listed: a current survey, method and coverage, pothole reports, a repair target and times, yearly repairs, and street maintenance spending.

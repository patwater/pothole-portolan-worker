# Kuala Lumpur: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Kuala Lumpur is one of them.

## Data regime (appears to be)

An app and audit regime in a federal territory. Kuala Lumpur City Hall (Dewan Bandaraya Kuala Lumpur, DBKL) runs the city's roads under the Federal Territories ministry, while the Public Works Department (JKR) and highway concessionaires run federal roads and tolled expressways that cross the city. Pothole reports appear to come through a city complaints channel and through a national road defect app run by the Works Ministry, which has announced repair targets in hours. The National Audit Department's Auditor General's Report may have audited DBKL road maintenance. Sources will be in Malay and English. If that holds, Kuala Lumpur tests a city where a national app sets a repair target and an auditor checks whether it is met, with little published condition data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Pothole complaints through city or national apps, if counts are published | `reported_demand` |
| Response | A national target for repairing reported potholes within a set number of hours | `response_time` |
| Oversight | Auditor General's Report chapters on DBKL road maintenance | depends on content |
| Spending | Road maintenance in the DBKL budget | `spending` |
| Condition | Any road condition survey of city roads | `measured_condition` |

## Things to watch for in later behaviors

- **Jurisdiction.** Record whether each figure covers DBKL roads, federal roads in the territory, tolled expressways, or a national total; a national app's counts are not Kuala Lumpur's.
- **Currency.** Malaysian ringgit (MYR) spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does DBKL or the national road defect app publish pothole complaint counts and repair times for Kuala Lumpur?
2. Has the Auditor General audited DBKL road maintenance?
3. Does DBKL publish its budget with a road maintenance line?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

11 sources listed, found by web search only; no page was opened. By type: 4 council_document, 2 budget, 5 other. City Hall's own site (dbkl.gov.my) is the core: annual reports for 2021 and 2022, client charter achievement reports for 2023 and the first half of 2024 (the likeliest place for a road repair time target and the share met), budget speeches for 2024 and 2025, and the 2021 to 2030 strategic plan as revised in 2024. Press gives the leads for the other strands: the Works Ministry's MyJalan app counts (national) and its 24-hour repair target, complaints to City Hall's pothole WhatsApp channel, and a 2026 resurfacing programme.

Open after this run:
- No Auditor General's Report chapter on DBKL road maintenance turned up; the search found only its flood mitigation audit (2022). The National Audit Department's reports are mirrored on a civic archive (govdocs.sinarproject.org), which was not listed; the department's own copies would be better.
- No annual report later than 2022 turned up; the publications page may hold 2023 and 2024.
- Whether MyJalan figures are ever given for Kuala Lumpur alone; the ministry's app covers federal roads, which are not City Hall's.
- No road condition survey of city roads was found.

The city's own documents are in Malay. Condition is likely to be missing; response time and program output look like the strongest strands.

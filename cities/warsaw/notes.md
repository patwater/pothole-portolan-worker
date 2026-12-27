# Warsaw: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for another dozen cities; Warsaw is one of them.

## Data regime (appears to be)

A Polish regime with a city contact centre and a roads authority. Warsaw's city roads appear to be run by the Zarząd Dróg Miejskich (ZDM, the municipal roads authority), with district offices responsible for some local roads. Residents report road defects through the Warsaw 19115 contact centre, which may publish counts or open data on reports. Polish cities often survey pavement condition with a national system for assessing road surfaces, and the Supreme Audit Office (Najwyższa Izba Kontroli, NIK) has audited road maintenance in local government. Sources will be in Polish. If that holds, Warsaw tests a Central European city with a contact centre and possibly a published condition survey.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Road defect reports to the 19115 contact centre | `reported_demand` |
| Condition | A pavement condition survey of city roads | `measured_condition` |
| Repair output | Potholes repaired or square metres patched, after winter | `program_output` |
| Spending | Road maintenance in the city budget or ZDM reports | `spending` |
| Oversight | NIK audits of local road maintenance | depends on content |

## Things to watch for in later behaviors

- **Jurisdiction.** Record whether each figure covers ZDM's roads, district roads or the whole city; national roads within the city may be under another authority.
- **Currency.** Polish zloty (PLN) spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does ZDM publish a pavement condition survey, and with what index and classes?
2. Does the 19115 contact centre publish counts of road defect reports?
3. Has NIK audited Warsaw's road maintenance?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-27)

11 sources listed, found by web search only; no page was opened. By type: 5 council_document, 2 agency_page, 1 budget, 2 audit, 1 other. The roads authority (ZDM) is the core: annual reports for 2022 to 2025 in Polish, plus the 2025 English edition for checking terms. They are the likeliest place for repairs of road defects, resurfacing, spending and any condition assessment. The 19115 contact centre's roads page and brochure may say how defects are reported and give report counts. The city's budget execution report on its public information bulletin (bip.warszawa.pl) may give road maintenance spending, but its year is not known from search. Two Supreme Audit Office (NIK) documents came up in searches for audits of ZDM; neither subject is confirmed.

Open after this run:
- Whether the ZDM reports include a pavement condition survey, and with what index and classes.
- Whether 19115 publishes counts of road defect reports in aggregate; the city's open data API for 19115 returns individual reports and was not listed (rule 7).
- What the two NIK documents audit; if neither covers Warsaw's roads, they should be dropped after Fetch.
- The year of the budget execution report; the district reports on the same bulletin were not listed.
- National road condition reports from GDDKiA cover national roads, not city streets, and were not listed.

Older ZDM reports (2015, 2018 to 2021) also turned up and are leads for a longer trend.

# Perth: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Perth is one of them.

## Data regime (appears to be)

An Australian local government regime with a small council. The City of Perth covers only the central city and a few inner suburbs, while metropolitan Perth is split among about thirty local governments, and Main Roads Western Australia runs the state highways and main roads. The City of Perth appears to publish an annual report, a corporate business plan, an annual budget with road renewal lines, and an asset management plan for its transport assets; Western Australian councils also report to the state on asset sustainability, and the Office of the Auditor General may have audited local government asset management. If that holds, Perth tests a council whose road network is small and central, where the published figures are asset ratios and renewal spending rather than pothole counts.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Road condition ratings in the transport asset management plan | `measured_condition` |
| Backlog | Asset renewal gap or asset sustainability ratios | `backlog` |
| Spending | Road renewal and maintenance in the annual budget | `spending` |
| Repair output | Roads resurfaced or potholes repaired, if reported | `program_output` |
| Oversight | Office of the Auditor General reports on local government assets | depends on content |

## Things to watch for in later behaviors

- **Jurisdiction.** Keep City of Perth figures apart from Main Roads WA and from other metropolitan councils; "Perth" in a source may mean the metropolitan area.
- **Currency.** Australian dollar spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Financial year.** Keep each source's July to June financial year as it states it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the City of Perth publish a road condition rating or survey in an asset management plan?
2. Which budget lines carry road renewal and maintenance?
3. Has the Auditor General reported on local government road assets?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

10 sources listed, found by web search only; no page was opened. By type: 3 budget, 2 council_document, 1 pavement_report, 2 agency_page, 2 statistics_body. The City of Perth's own documents are the core: the 2024/25 annual report, the 2025/26 budget and long term financial plan, the minutes of the July 2026 special meeting (likely the 2026/27 budget) and a 2016 corporate asset management plan, the only plan of its kind the search found. WALGA's annual Local Government Road Assets and Expenditure Report (two editions) is the statewide statistics strand, and the state's financial ratios page gives asset ratios by council. Two city pages may give repair standards and resurfacing counts.

Open after this run:
- Whether the City of Perth has a current transport or road asset management plan with condition ratings; only the 2016 corporate plan turned up. Other WA councils (Bayswater, Wanneroo) publish one, so a current Perth plan may exist on its reports page.
- Whether the WALGA reports break figures down by council or only by region.
- The Office of the Auditor General's report on maintaining local roads concerns regional councils, so it was not listed; a metropolitan audit was not found.
- The financial ratios page may link to a spreadsheet; Fetch takes only the listed page.

No pothole request counts were found; the city's report-an-issue service publishes none in search. Condition may rest on a 2016 baseline and WALGA aggregates.

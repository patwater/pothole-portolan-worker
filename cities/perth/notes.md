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

## Extract result (2026-12-28)

20 claims written by `scripts/extract_perth.py`. Nine of ten sources were archived; the long term financial plan narrative was disallowed by robots.txt at fetch.

- **City documents.** The street maintenance page says the City inspects road condition every three years (policy) but publishes no results. The 2025/26 budget and the 2026/27 budget (in the minutes of the special council meeting of 22 July 2026) give the roads network renewal line and the road infrastructure acquisition line; the 2025/26 road line was amended during the year (5,250,000 in the 2025/26 budget, 6,247,013 as shown in the 2026/27 budget), noted in a caveat. The 2024/25 annual report's asset consumption and asset sustainability ratios cover all assets, not roads.
- **WALGA Appendix 9, PERTH rows, 2023-24 and 2024-25.** State of the road asset (written down value over replacement value), sealed road sustainability (preservation spending over annual life cycle cost), maintenance and renewal spending, the modelled required preservation spending and the average pavement age. Work categories were checked to sum to the row total, maintenance plus renewal to actual preservation, and the 2024-25 age to the report's text. Row matching guards against the SOUTH PERTH row.
- **Kinds.** The WALGA asset measures and the City's statutory ratios are written as backlog: they are accounting measures of consumed life or of spending against modelled need, computed from ages, unit costs and depreciation, not condition surveys. No claim is measured_condition.

Not written:

- **2016 Corporate Asset Management Plan.** Roads are rated on a 1 (good) to 5 (failed) scale in a pie chart whose slice labels are not in the text layer, so the percentages cannot be tied to grades. The plan's road quantities and lives are 2016 figures and were left out.
- **State financial ratios page.** A guideline that defines the ratios; no council figures.
- **2024/25 report card.** No road figures.
- **Network length.** The street maintenance page, the annual report and WALGA give slightly different lengths; none is written.
- **WALGA visual condition survey coverage.** Reported by region only, not for the City.

## Leads for version 2

- The City's current transport or road asset management plan, which would hold the results of the three-yearly condition inspections.
- The long term financial plan narrative (robots.txt disallowed the archive; check another route the City permits).
- The City's customer request system, for any published count of road defect reports.

## Assess result (2026-12-28)

Script: `scripts/assess_perth.py`. All 20 claims re-derive from `pdftotext -raw` lines (html.parser for the street maintenance page), with each PERTH row found by its shape. WALGA rows were cross-checked: actual over required preservation reproduces the printed preservation performance within the rounding of figures in thousands, and the age row length matches the road data total. Eight City figures are supported; the twelve WALGA figures stay provisional as the association's compilation of the City's survey answers.

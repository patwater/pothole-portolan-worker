# Wellington: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Wellington is one of them.

## Data regime (appears to be)

A New Zealand council regime. Wellington City Council appears to report against mandatory non-financial performance measures for roads in its annual report, which in New Zealand include smooth travel exposure on sealed roads, the share of the sealed network resurfaced, and the share of service requests responded to within a target time. Transport asset condition may sit in a council asset management plan and in national road asset benchmarks. Sources will be in English. If that holds, Wellington tests a regime where a national rule makes every council publish the same handful of road measures, alongside the smaller network Auckland already covers in this project.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Smooth travel exposure on sealed roads, a roughness-based measure | `measured_condition` |
| Program output | Share of the sealed network resurfaced in the year | `program_output` |
| Response time | Share of roading service requests responded to within target | `response_time` |
| Spending | Road maintenance and renewals in the long-term plan and annual report | `spending` |
| Policy | Levels of service and targets set in the long-term plan | `policy` |

## Things to watch for in later behaviors

- **Mandatory measures.** If annual reports use the national measures, record the target and the result separately, for each financial year (1 July to 30 June).
- **Smooth travel exposure is not a PCI.** Record it as the share of travel on roads within a roughness threshold, as the source defines it, and never convert.
- **Currency.** New Zealand dollar spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which year's annual report is the latest with road measures?
2. Is there a transport asset management plan with condition figures?
3. Has the Office of the Auditor-General reported on council road assets?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

10 sources listed, found by web search only; no page was opened. By type: 3 council_document, 1 budget, 2 agency_page, 1 pavement_report, 2 audit, 1 other. The backbone is three years of annual reports (2021/22 to 2023/24), whose statements of service performance should carry New Zealand's mandatory road measures with targets and results. The long-term plan sets the targets and renewal budgets. The 2020 combined report on transportprojects.org.nz may give condition measures under the national classification, but its publisher is not confirmed. The Auditor-General items are national context. No pothole count or council pothole repair standard turned up in the search.

Open questions after this run:
1. Is the 2024/25 annual report published on wellington.govt.nz? The search found only the 2023/24 edition and other councils' 2024/25 reports.
2. Which body publishes the 2020 combined report, and is there a later edition?
3. Does the council publish a transport asset management plan with condition data separate from the long-term plan?

## Extract result (2026-12-28)

Six claims written by `scripts/extract_wellington.py`. Wellington is thin because the council's own sources could not be fetched.

- **Unavailable at fetch.** All six wellington.govt.nz sources (three annual reports, the long-term plan landing page and two road maintenance pages) and the 2020 combined report on transportprojects.org.nz were refused because each site's robots.txt returned HTTP 403. These are the sources that would carry New Zealand's mandatory road measures (smooth travel exposure, the share of the sealed network resurfaced, and the share of customer requests answered in time).
- **Figure.NZ chart of Stats NZ data.** Wellington City Council's total operating expenditure on roading for the years ended June 2015, 2023, 2024 and 2025, read from the page's data table and checked against the chart's embedded data. Spending, provisional (Stats NZ via Figure.NZ). Operating income is not written: it is not spending.
- **Auditor-General, 2014.** The council's estimate that its assets were decaying at about two million dollars a week (all assets). Backlog, provisional.
- **Auditor-General, 2023.** The national ratio of roading renewals to depreciation for all councils, written as context and labelled national. The report also says smooth travel exposure is a mandatory measure for every council and that three councils (not Wellington) received qualified opinions on it in 2022/23; Wellington's qualified opinions that year concerned greenhouse gas reporting and three waters complaint counts, not roads. Neither is a claim.

Not written: no condition figure, no request count and no response time for Wellington is in any archived source.

## Leads for version 2

- The council's annual reports and long-term plan from a host that permits automated retrieval, or a request to the council; the mandatory road measures are the core of a New Zealand dossier.
- NZTA Waka Kotahi's road efficiency group (REG) performance reports, which publish smooth travel exposure and condition measures for each council.
- Stats NZ's Local Authority Financial Statistics CSV itself, for capital expenditure on roading as well as operating.

## Assess result (2026-12-28)

Script: `scripts/assess_wellington.py`. All six claims re-derive (html.parser table rows for Figure.NZ; raw PDF lines for the Auditor-General). All stay provisional: Stats NZ compilation via Figure.NZ, a round council estimate for all assets, and a national ratio.

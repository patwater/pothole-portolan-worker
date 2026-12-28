# Oslo: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Oslo is one of them.

## Data regime (appears to be)

A Norwegian municipal regime with national statistics behind it. Oslo appears to run a municipal agency for roads (Bymiljøetaten), a damage reporting app or service, and a municipal audit office (Kommunerevisjonen) that may have reviewed road maintenance. Statistics Norway's municipal reporting (KOSTRA) may give road spending and possibly condition figures for every municipality, and national bodies may have published estimates of the municipal road maintenance backlog. Sources will be in Norwegian. If that holds, Oslo tests a city where national statistics are standardised across municipalities and winter studded tyres shape wear.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Spending | Road operation and maintenance spending in KOSTRA and the city budget | `spending` |
| Backlog | A national or municipal estimate of the road maintenance backlog | `backlog` |
| Condition | Road condition from a municipal survey, if published | `measured_condition` |
| Demand | Damage reports through the city's reporting service, if published | `reported_demand` |
| Audit | Kommunerevisjonen reports on road maintenance | depends on content |

## Things to watch for in later behaviors

- **National vs city.** A national backlog estimate may cover all municipalities; keep Oslo's own figure separate from any national total.
- **Currency.** Krone spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Has Kommunerevisjonen audited road maintenance in Oslo?
2. Which KOSTRA tables give road spending for Oslo, and is a human landing page available?
3. Does Oslo publish counts of reported or repaired potholes?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

12 sources listed, found by web search only; no page was opened. By type: 3 audit, 1 budget, 3 agency_page, 5 statistics_body. The search found no Oslo pavement condition report and no published count of potholes. The likeliest condition and backlog figures are national: Statens vegvesen's county road backlog estimate for the 2025 to 2036 national transport plan and the counties' own submissions, which matter because Oslo is both a municipality and a county. Spending comes from KOSTRA, through SSB and the KS ASSS benchmarking pages. The three Kommunerevisjonen audits are on winter operation, excavation coordination and accessibility; none is a road condition audit as far as the titles show.

Notes for Fetch: many Oslo search results were bare `get-file` links with no title; none was listed because their content could not be identified from the search. The audit and budget landing pages likely link the PDFs.

Open questions after this run:
1. Does Bymiljøetaten's annual report give resurfaced square metres, a resurfacing cycle or a condition measure?
2. Is Oslo's own figure separable in the county road backlog documents, and on what method?
3. Does Oslo publish counts of road damage reports from its reporting service?

## Extract result (2026-12-28)

2 claims written by `scripts/extract_oslo.py`; two kroner figures (the winter operation budget for 2018 and 2019) held by extract_common (proposal 2026-12-13-001). Eight sources were archived, all HTML; the two KS benchmarking pages and both Statens vegvesen backlog PDFs were refused by robots.txt. What the archives hold:

- **Planlagt asfaltering** (Bymiljøetaten): holes in the asphalt are patched continuously when conditions allow, and a form takes reports of holes. Written as a policy claim. The page also lists one week's planned resurfacing sites by street; not counted.
- **Kommunerevisjonen 10/2019** (landing page only; the PDF was not fetched): road operation and maintenance is tendered in four contract areas; winter operation budget for 2018 and 2019 in kroner (held); findings on winter access for pedestrians and cyclists in words.
- **Kommunerevisjonen 4/2020 and 8/2026** (landing pages): findings in words on excavation permits and on accessibility; no figures.
- **Road works hub, budget 2026 landing page, annual reports index**: link lists only. The index links Bymiljøetaten's 2025 annual report on Framsikt, which was not fetched.
- **SSB KOSTRA transport page**: national averages per inhabitant for municipalities and counties, not Oslo's own figures; it says KOSTRA transport does not cover Oslo's districts. Not used.

Not found in the archives: any pavement condition measure, any count of residents' reports of holes, any repair target or measured repair time, any count of holes patched or square metres resurfaced, any road maintenance spending other than the winter budget.

## Leads for version 2

- Bymiljøetaten's 2025 annual report (Framsikt), linked from the annual reports index.
- The full PDFs of Kommunerevisjonen reports 10/2019 and 4/2020, linked from their landing pages.
- Oslo's own rows in SSB StatBank tables 11816 and 11822, which the KOSTRA page names as its source tables.
- The budget proposal 2026 PDF, linked from the budget landing page, for Bymiljøetaten's road lines.
- The Statens vegvesen county road backlog documents, if a fetch path that robots.txt allows exists.

## Assess result (2026-12-28)

`scripts/assess_oslo.py` re-derived both claims through the HTML parser: the patching practice is supported (the agency's own page); the four contract areas stay provisional (stated in a 2019 audit).

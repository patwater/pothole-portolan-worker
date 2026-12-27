# Prague: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for a dozen more cities; Prague is one of them, chosen as a Central European capital with a single city road agency.

## Data regime (appears to be)

A published-report regime with an agency app. The city's road administration (the Technical Administration of Roads of the City of Prague, TSK, a city-owned company) appears to manage most of the local road network, while national bodies manage motorways and some through routes. TSK appears to publish annual reports and a transport yearbook, and the city appears to run an open data portal and a data platform for the city's operators. Residents may report road defects through a city app or a national defect-reporting app. If that holds, Prague tests a city where the road agency is a company that reports to the city, with figures in annual reports rather than in a pavement management system dataset.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A road condition rating in TSK reports, possibly as shares in condition classes | `measured_condition` |
| Repair output | Square metres or counts of potholes repaired, resurfacing length | `program_output` |
| Spending | City budget lines for road maintenance and TSK funding | `spending` |
| Demand | Counts of defect reports, if the app or city publishes them | `reported_demand` |
| Policy | Repair deadlines in maintenance rules or contracts | `policy` |

## Things to watch for in later behaviors

- **Language.** Most sources will be in Czech. Record the original title and quote numbers as printed.
- **Two networks.** National roads and motorways within the city are not TSK's; record which network each figure covers.
- **Currency.** Spending will be in Czech koruna; a non-dollar spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Units.** Repair output may be in square metres of patching rather than a count of potholes; keep the unit as given.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Defect report maps and datasets can hold locations and free text. Rule 7 applies: aggregates only.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does TSK publish a network condition rating, and on what scale and survey cycle?
2. Do TSK's annual reports or the transport yearbook state pothole repair counts or areas?
3. Does any defect-reporting channel publish aggregate counts?
4. Does the city audit office or the national audit office have a report on road maintenance in Prague?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-27)

Eleven sources listed, found by web search only; no page was opened. The road agency's own publications are the core: TSK annual reports for 2023, 2021 and 2019 (no 2024 edition turned up), and its transport yearbooks for 2024 and 2023 plus an English 2018 edition. All sit on the agency's CDN, which looks stable. A city presentation of the top ten road works for 2025 and an explanatory budget report labelled 2023 may carry spending; a press story gives a headline figure for 2022 maintenance spending as a lead only. Two pages cover the agency's remit and how a district takes defect reports.

Not found: any network condition rating by name (searches for condition classes and road diagnostics returned methodology papers and theses, not Prague results), any published count of defect reports, and any audit office report on road maintenance in Prague. National audit office results came back without titles, so none was listed. The yearbooks are the likeliest place for a condition figure; if they hold none, Prague may end up with program output and spending only.

Open after this run: whether TSK states a condition rating, its scale and survey year; whether repair output is a count or an area; which year and stage the budget report covers. Spending figures in koruna are held under proposal 2026-12-13-001.

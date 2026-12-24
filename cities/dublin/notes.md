# Dublin: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Dublin is one of them.

## Data regime (appears to be)

A national standard-index regime. Irish local roads appear to be rated on a national pavement surface condition index, and a national oversight body publishes performance indicators for each council that may include those ratings. Dublin City Council takes reports through its own channels and a national fault-reporting site. If that holds, Dublin tests one national index reported council by council.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Pavement surface condition ratings for regional and local roads, by council | `measured_condition` |
| Output | Kilometres strengthened or resealed per year, in the same indicators | `program_output` |
| Demand | Reports through the council and a national fault-reporting site | `reported_demand` |
| Spending | Road grants and council road spending | `spending` |
| Audit | Local government audit or oversight reports on roads | depends on content |

## Things to watch for in later behaviors

- **Index.** Record the index name and scale exactly as the national indicators give them.
- **Currency.** Euros.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which national body publishes the condition ratings by council, and for which years?
2. What share of Dublin City's roads was rated, and when?
3. Do the oversight indicators cover repair output?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eleven sources listed, found by web search only; no page was opened. Dublin's regime is a national rating system applied by the council, as the scout expected. Dublin City Council's 2020 report on additional road maintenance investment has an appendix of PSCI ratings, and data.gov.ie carries the council's road network, road schedule and annual roads maintenance works programme. National context comes from the Department of Transport's needs study and focussed policy assessment on regional and local roads, a 2018 to 2024 regional road survey analysis, and TII's national road network indicators for 2024. The council's road maintenance pages explain how defects are reported.

Open after this run: whether a newer PSCI survey of the city exists than the 2020 report; whether the council publishes request counts from its online reporting; how the needs study treats Dublin City.

## Extract result (2026-12-13)

No claims. None of the three fetched sources gives a Dublin City figure.

- **Maintaining roads page (dublincity.ie).** Links and a one-line statement of purpose; no number.
- **Regional road network survey analysis (LASNTG, May 2026).** A national slide deck on the 13,300 km regional road network surveyed in 2011, 2018 and 2024 (roughness, rutting, skid resistance, PSCI). It names "660 km County Dublin" as one slice of the network but reports every condition figure nationally, and its PSCI rating is limited to rural roads. Useful context for the national method, not a city figure.
- **TII network indicators 2024.** National roads only.

Every city-specific source failed at fetch: the council meetings host answered 403 to robots.txt, and data.gov.ie answered 429 (rate limited) for all three datasets, which may pass on a later try.

Listed for the next fetch, all found by web search and not opened: the council's 2024 annual report and its 2025 service delivery progress report on dublincity.ie (a host that fetched cleanly), which usually carry the national performance indicators for roads; the National Oversight and Audit Commission's 2023 indicator report (a copy on Monaghan County Council's site), which should give Dublin City's PSCI shares beside every other council; and the 2014 to 2019 indicator trend report on localgov.ie. Stage set back to discovered.

## Extract result, second pass (2026-12-24)

Thirty-one claims written, all provisional, by `scripts/extract_dublin.py`, from the two council reports fetched after the first pass. Both archives are Dublin City Council's own.

- **Annual Report and Accounts 2024 (`dcc-annual-report-2024`).** Its NOAC performance indicator report for 2024 gives the PSCI picture for local roads: the share of each class rated in the period (Local Primary 93.82 percent and Local Secondary 60.11 percent in 24 months, Local Tertiary 10.88 percent in 60 months) and the share of each class's whole length in each PSCI band (1-4, 5-6, 7-8, 9-10). For each class the four bands sum to the share rated, which the script checks, so the bands are shares of total length, not of length rated. Regional roads show a dash for every PSCI row. Works: 3.8 km of regional and 12.2 km of local road strengthened, none resealed. The roads highlights add over 5,816 enquiries and service requests resolved, over 5,630 defects and hazards made safe, 93.75 percent of critical defects made safe within 24 hours, and about 13 km of carriageway and 32 km of footpaths upgraded. A progress table earlier in the same report expected about 35 km from a 20 million euro programme; the highlights report about 12.5 million euros and 13 km. The difference is not explained.
- **Service delivery plan 2025 end of year report (`dcc-service-delivery-progress-2025`).** Roads service requests: 11,486 recorded and 5,474 resolved; 4,394 defects repaired or made safe; Priority 1 requests (all critical defects) made safe within 24 hours: 89.1 percent (Jan-Jun) and 87 percent (Jul-Dec). Each yearly total equals its two halves. The 2025 target was about 13 km of carriageway and 32 km of footpaths from 12.5 million euros; progress is given as percentages (30.1 and 60) whose basis is not explained, so it was not written.
- **Held back.** Four euro figures (regional and local strengthening spend, the 2024 works programme and the 2025 target) are written by the script but held by extract_common.run under proposal 2026-12-13-001, because the publish check does not yet read euros as a currency. They will be written when it does.
- **Not written.** "Defects recorded" (4,903 in 2025) fits no claim kind cleanly: the table does not say whether defects come from residents or the council's inspections. Road opening licences (5,952 issued in 2024) were left out as utility activity rather than road maintenance.
- **No Dublin figure** in the LGMA trend report 2014-2019 (national aggregates; used only to describe the PSCI scale), the LASNTG regional survey, TII's indicators or the maintaining-roads page.
- **Sources wished for:** NOAC's 2023 indicator report (unavailable), the 2020 council report on road maintenance investment with its PSCI appendix (403), the data.gov.ie road network, road schedule and works programme datasets (429), and the Department of Transport's needs study and policy assessment (403). A count of pothole requests specifically, and road lengths by class to turn the PSCI shares into kilometres, are still missing.

## Assess result (2026-12-24)

`scripts/assess_dublin.py` re-derived all 31 claims by a second path (`pdftotext -raw` lines, each NOAC indicator found by its code alone and its value read from the line that follows): 20 supported, 11 kept provisional, none speculative. Each class's four PSCI bands were summed again independently and match its share rated, and each 2025 yearly total equals its two halves. Kept provisional: the Local Tertiary bands (only 10.88 percent of that class rated, over 60 months), the lower-bound 2024 counts ("over"), the approximate 2024 kilometres and the unexplained 35 km expectation, the undefined critical-defect measure, and 2025 requests resolved.

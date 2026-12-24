# Auckland: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Auckland is one of them.

## Data regime (appears to be)

A national mandatory-measure regime under one council. Roads appear to be run by a council-controlled transport organisation, councils must report set non-financial measures such as road smoothness and requests responded to on time, and the national transport agency may publish network performance data by council. If that holds, Auckland tests nationally mandated measures reported by a single unitary council.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Mandatory smoothness and condition measures in the council's annual report | `measured_condition` |
| Response | The share of road requests responded to within the council's target time | `response_time` |
| Output | Share of the sealed network resurfaced each year | `program_output` |
| Spending | Road maintenance and renewal spending, including national co-funding | `spending` |
| Audit | Audit office reports on transport asset management | depends on content |

## Things to watch for in later behaviors

- **Smoothness is a measure of the ride.** Record the measure's name and definition exactly.
- **Currency.** New Zealand dollars; the financial year runs July to June.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which mandatory measures does the council report, and what were the latest results?
2. Does the national transport agency publish condition data by council?
3. What does the council report about requests responded to on time?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Ten sources listed, found by web search only; no page was opened. Auckland's leads are mostly Auckland Transport's own reporting under national standards. They are the 2024 annual report, quarterly reports to the council, monthly indicators reports, the pothole promise page and its releases, the road renewal record release, an asset management plan, and NZTA's Road Efficiency Group reports for Auckland Transport (2019-20 and 2020-21), which should carry national condition measures such as smooth travel exposure. The Auditor-General's transport reports index may hold a review of local road maintenance.

Open after this run: which condition measures AT reports and for which year; how the pothole promise's 24-hour target is measured; whether NZTA has newer RCA reports for Auckland.

## Extract result (2026-12-24)

Thirty-six claims written, all provisional, by `scripts/extract_auckland.py`. Every archive checked is about Auckland Transport.

- **Monthly indicators report (`at-monthly-indicators`).** The archive is AT's Monthly Indicators Report for **January 2023**, which settles Discover's "month unconfirmed". Ride quality by smooth travel exposure (STE): 84.0 percent urban and 86.0 percent rural for October to December 2022 (the rural quarter figure is only in the summary table), 84 and 92 percent for 2021/22, against 2022/23 targets of 78 and 88. Road assets in acceptable condition as defined by AT's AMP: 95.5 percent (Oct-Dec 2022), 94.6 percent (2021/22), target 92. Resurfacing: 148.3 km, 2.15 percent of the sealed local network, by end of January 2023 against a 5.5 percent target (record rain cost chip sealing days). Requests about roads and footpaths answered within time: 81.0 percent over 12 months, target 85.
- **Asset management plan (`at-asset-management-plan`).** AT Asset Management Plan 2021 (2021-2031), submitted for board approval July 2021, condition data from June 2020. Road pavement 62 percent moderate or better (the figure shows condition by value, so the basis may be value); 3.0 percent of surfaces and 3.8 percent of bases very poor; pavement base in very poor condition valued at NZ$275 million (kept as backlog, with a caveat that it is a value, not a cost of work). Table 7-7 for 2019/20: carriageway surface 97 percent acceptable, STE 94 rural and 87 urban, requests answered in time 0.823 (written as 82.3 percent). Recommended sealed road maintenance NZ$16.2 million a year and 2021/22 renewal needs NZ$193.6 million (needs, not budgets).
- **Pothole promise release (28 Nov 2024).** 95 percent of potholes within 24 hours on arterial and regional roads, five working days elsewhere; 785 potholes filled in the first five weeks, 95 percent within target; 6.1 percent of the sealed network renewed by area in 2023/24 (year inferred from "last year"), 6.5 percent intended for 2024/25; more than 410 km committed for 2024/25.
- **Road renewal record release (11 Jun 2026).** 483 km resurfaced or rehabilitated in 2025/26 to date (104 asphalt, 370 chip seal, 9 rehabilitation; parts sum to the total), about 440 km in 2024/25, and a stated need of 525-575 km (8-9 percent) a year.
- **Currency.** New Zealand dollar spending is kept: the kind_units check reads "dollars" as a currency, so extract_common.run did not hold these back.
- **Not used.** The pothole page (restates the promise; "around 400km" renewed each summer, approximate and undated), the Auditor-General's transport index (no review of Auckland local roads), and the monthly report's resident satisfaction with road quality (59 percent, Oct-Dec 2022), which is an opinion survey and fits no claim kind.
- **Network length differs by source:** 6,843 km sealed (AMP Table 2-1), 6,774 km (AMP section 7.1), 7,000 km (2026 release), just over 7,800 km (pothole page, 2026). No length claim was written.
- **Sources wished for:** the AT annual report 2024 and the 2024/25 Q2 quarterly report (both unavailable, robots.txt returned 406 at aucklandcouncil.govt.nz); NZTA's RCA reports for 2019-20 and 2020-21 (unavailable after three temporary network failures); a current asset management plan (the 2024 revision); a count of pothole requests or repairs by year; and the pothole promise's results after its first five weeks.

## Assess result (2026-12-24)

`scripts/assess_auckland.py` re-derived all 36 claims by a second path (`pdftotext -raw` lines for the two PDFs, html.parser for the releases): 17 supported, 19 kept provisional, none speculative. Before the final run the extract script was amended so the three June 2020 very-poor claims carry a period that names their date and say it in the statement (the first pass demoted them for a bare year missing from the statement). The rural ride-quality figure for October to December 2022 (86.0 percent) appears only in the summary table, whose raw lines are unlabelled; it re-derives by elimination (the one quarter value no commentary box assigns to another measure) and stays provisional. Kept provisional otherwise: part-year and media-release counts, the quarter results the report marks as non-reporting, condition shares whose basis is not stated, the value of very poor pavement base, the 0.823 proportion converted to a percentage, and the two years inferred from "last year".

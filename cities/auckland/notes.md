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

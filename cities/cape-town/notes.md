# Cape Town: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Cape Town is one of them.

## Data regime (appears to be)

A South African open data regime. Cape Town appears to publish service requests, road defects among them, on its open data portal, and may report road condition through a pavement management system in its annual or integrated development plan reports. If that holds, Cape Town tests a second South African city beside Johannesburg, with the city itself rather than an agency holding the data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Service requests with a road or pothole category | `reported_demand` |
| Condition | Visual condition index from a pavement management system | `measured_condition` |
| Repair performance | Request resolution times | `response_time` |
| Spending | Road maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Fiscal year.** South African municipal years run July to June; keep each source's fiscal year as it states it.
- **Currency.** Spending will be in rand; a rand spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which service request categories cover potholes?
2. Does the city publish a visual condition index for its roads?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

8 sources listed, found by web search only; no page was opened. Cape Town has an open data portal, yearly Mayor's Infrastructure Reports that may carry road condition, an Auditor-General audit, and city releases with service request volumes and potholes fixed. Open after this run: whether the portal publishes service requests, and which condition index the infrastructure report uses (South African practice is often a visual condition index).

## Extract result (2026-12-24)

Eleven claims written, all provisional, by `scripts/extract_cape_town.py`; one held. Numbers are written the South African way (space for thousands, comma for decimals).

- **Mayor's Infrastructure Report 2025.** Road maintenance backlog of approximately R14,8 billion (kind backlog, in rand, not converted; repeated on the risks page); over 1 700 km of roads requiring resurfacing (backlog); 440 km of roads resurfaced, rehabilitated or resealed, on the IDP midway review transport page, whose note dates its data to 2022/23 to 2024/25 (program_output). The transport total budget (R7,7 billion) was written as spending and **held** by extract_common.run (proposal 2026-12-13-001), as expected; the R5,2 billion public transport spend was not written. The 56% beside the road safety and maintenance programme is undefined in the text and not used.
- **Infrastructure Report 2023.** The Maitland location-based analysis: potholes and road and walkway defects were 38% of transport service requests in the study area over 2020 to 2022, down 17% in the last year; the C3 system dates from 2007. The PDF interleaves two columns in both pdftotext modes, so the script reads one layout column at a time. The annexure G:4 chart of requests has no data labels, so no counts. Maitland is a study area, not the city.
- **City release, 1 August 2024.** 1 377 748 service requests logged from 1 July 2023 to 30 June 2024; roads and stormwater (including potholes) 3%, listed under the top 20 requests with the base unstated.
- **GOOD party statement, 19 July 2021.** Archived gzip-compressed; the script decompresses it. A politician's reading of a city Transport Department report that is not archived: a backlog of 35 000 potholes, a former threshold of 900 open pothole reports (up to 2018), and 7242 km (70%) of the network needing immediate preventative maintenance. Attributed, provisional.
- **Not used:** the Auditor-General's 2025 audit (its performance audit covered water, sanitation, housing and electricity, not roads), and the open data portal page (no figures).
- **Not found:** a road condition index or survey (South African practice would be a visual condition index; none is named in the archive), a citywide count of pothole requests, potholes repaired (the "Over 4 700 potholes fixed" release returned HTTP 404), and pothole repair times.

**Sources wished for, for a later Discover:** the city's road asset management plan or pavement management system report with VCI by year; the Transport Department report the GOOD statement cites; the city's Annual Report and service delivery scorecard for roads indicators; C3 request aggregates by type from the open data portal; the potholes-fixed release at a working address.

## Assess result (2026-12-24)

`scripts/assess_cape_town.py` re-derived all 11 claims by a second path (`pdftotext -raw` lines for both reports, which print the 2023 report's columns in order; html.parser for the release; the GOOD archive decompressed and read through html.parser): 3 supported (the Maitland 38% share, the C3 founding year, the 2023/24 request total), 8 kept provisional (approximate backlog figures, the inferred period of the 440 km, the Maitland change, the release's unclear base for the 3%, and the three GOOD party figures). None speculative.

## Draft result (2026-12-24)

`dossier.md` written from 10 of the 11 claims. The C3 founding year (`cpt-c3-system-established`) is left out of the prose because the renderer formats a year value with a thousands separator (it would read "2,007"); a later extract could restate it with a unit that renders well. The backlog and resurfacing figures sit under Spending and repair performance as estimates of work needed, and the condition section says plainly that no index or survey was found. The GOOD party figures are attributed as a political statement quoting an unarchived city report. The four personal-data warnings are three PDFs flagged for hand review and the GOOD page's site email; the dossier reproduces none of them.

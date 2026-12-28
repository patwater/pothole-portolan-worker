# Calgary: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Calgary is one of them.

## Data regime (appears to be)

A Canadian open data regime. Calgary appears to publish 311 service requests, pothole requests among them, on its open data portal, and its pavement condition may appear in asset management or infrastructure status reports. If that holds, Calgary tests a freeze-thaw prairie city whose request and asset data are both open.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Repair output | Potholes repaired counts in city reporting | `program_output` |
| Condition | Pavement quality in asset or infrastructure status reports | `measured_condition` |
| Spending | Road maintenance in the operating and capital budgets | `spending` |

## Things to watch for in later behaviors

- **Season.** Pothole counts swing with freeze and thaw; keep each figure's period exact.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which 311 service names cover potholes?
2. Does the city publish a pavement quality index for its network?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

6 sources listed, found by web search only; no page was opened. Calgary has pages on pavement quality and pothole repair, mobility status reports, and a 311 dashboard with documented monthly summaries. The search did not return a 311 dataset on the city's open data portal. Open after this run: that dataset's address, and the pavement index's name and scale.

## Extract result (2026-12-28)

18 claims written by `scripts/extract_calgary.py` from three archived city pages.

- Pavement quality page: the shares of roadways in good, fair and poor condition on the city's Pavement Quality Index at the end of the 2025 construction season (they add to 100), the band cut points, the inspection cycle, the network's size, and target shares of good roads by road class that the city says it is still developing as a level of service. The page's national comparison was not written: it rests on other municipalities' data and nothing says they use the same index.
- Pothole repair page: targeted repair timelines by priority (high, medium) and the typical time to inspect. These are targets and a stated range, not measured times.
- Mobility status reports page (the 2025 report): pothole maintenance service requests and potholes repaired for 2022, 2023, 2024 and January to October 2025. The repaired row sits in a table headed as a count of requests; it is written as program_output with that caveat. The page says the largest increases in requests were for potholes, while its ten-month 2025 figure is below the full 2024 figure; a partial year is not compared with full years.
- Not used: the 311 dashboard page draws its figures in a frame that was not archived; the 311 summary report reference has no figures. The CBC article was unavailable after three temporary network failures. No budget or spending figure is in any archived page.

## Leads for version 2

- The full Mobility status reports for 2020 to 2025 (the page links each one), for longer series and any paving output.
- The monthly 311 service request summary reports, or an aggregate count by service type from the city's open data portal, for pothole requests by month.
- Council's decision on the pavement level of service (expected in the November 2024 budget deliberations) and the budget's road rehabilitation lines.

## Assess result (2026-12-28)

`scripts/assess_calgary.py` re-derived all 18 claims through the HTML parser. Supported (11): the three condition shares (re-added to 100), the network size, the repair timelines and inspection range, and the four request counts. Provisional (7): the three target shares by road class (the level of service is still being developed) and the four repair counts (their row sits under a header that counts requests). None demoted. While assessing, the parser showed that the collector target sentence is whole ("in good or greater condition"); Extract had read a line break as its end, so its pattern and caveat were corrected and claims.yaml regenerated.

## Draft result (2026-12-28)

`dossier.md` written from the 18 claims, every number as a claim marker: the PQI shares and the targets under the survey heading, the request counts under residents' reports with the disclaimer, and the repair targets, inspection range and repair counts under spending and repair performance. The page's national comparison is mentioned in words and not repeated, since nothing says the other municipalities use the same index.

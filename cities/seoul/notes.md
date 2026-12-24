# Seoul: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Seoul is one of them.

## Data regime (appears to be)

A Korean open data regime. Seoul appears to publish road and pothole data through the Seoul Open Data Plaza, possibly including pothole repair counts by district, and the city has studied pothole detection with vehicle cameras. Sources will be in Korean. If that holds, Seoul tests a city that may count repairs directly rather than complaints.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Repair output | Potholes repaired, possibly by district and year | `program_output` |
| Demand | Complaints about road damage | `reported_demand` |
| Condition | Any pavement condition survey of city roads | `measured_condition` |
| Spending | Road maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Currency.** Spending will be in won; a won spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is a pothole repair count published as open data, and by whom?
2. Does the city publish a pavement condition survey?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

5 sources listed, found by web search only; no page was opened. Seoul publishes on its Open Data Plaza and a city safety portal; the searches returned two dataset pages whose titles were not shown, a city release putting 30.4 per cent of road area in aged pavement, and a news lead on a fall in potholes. Open after this run: what the two datasets hold, and how the city defines aged pavement.

## Extract result (2026-12-24)

Sixteen claims written, all provisional, by `scripts/extract_seoul.py`; one held. Sources are in Korean.

- **Safety portal release, 15 August 2019 (502636).** 30.4% of total road area with aged pavement (노후 포장, undefined; recorded as measured_condition with index fields not stated) and the aim to reach zero by 2028; the Seoul Pavement Index (포장상태지수, SPI) average rose from 6.3 to 6.64 in a full survey of city-managed roads from 2018 to May 2019 (range not stated; the earlier survey's date not stated); pothole occurrences down 43% over five years though precipitation rose 32%; potholes per mm of precipitation 46.6 in 2015 and 24.8 in 2018; the 2018 30-year life-cycle plan, pavement life from 6.3 to 10 years. The 680 billion won (6800억원) of expected savings was written as spending and **held** by extract_common.run (proposal 2026-12-13-001), as expected.
- **Safety portal release, 2 January 2026 (517228).** Potholes January to November 2025: 18,948 against a five-year average of 25,816, down 26.6% (the script checks the percentage against the two counts); road damage complaints January to September 2025: 15,771 against a three-year average of 17,044 (reported_demand); high-rigidity concrete at 136 of 403 central bus-lane stops, the rest by 2032; maintenance cycle from 8 to 10 years planned.
- **Pothole counts are kind program_output.** The releases speak of pothole occurrences (발생) without saying how they are counted; the city's open dataset counts repairs (보수 개소수), so the counts are read as potholes found and repaired, not as a survey and not as resident reports.
- **Etoday, 1 January 2026.** Repeats the 2026 release; used as a cross-check in the script. It says the standard model has been applied to main roads since March 2024, where the city release says from March 2025 (25년 3월); the dossier follows the city.
- **Open Data Plaza OA-15385.** Pothole repair counts on city roads, file 2016_2025 (ten years), though the description says two years (2개년도). The xlsx was not archived, so no counts. **OA-22398**: a pothole repair location service drawn from the city's pavement management system (포장도로관리시스템), opened 2024-10-10 and closed (end dates 2026.05.06 and 2026.08.18 both appear on the page); no figures.
- **Not found:** the SPI range, method and a recent survey; yearly pothole repair counts (in the unarchived OA-15385 file); repair times; road maintenance spending in a usable currency.

**Sources wished for, for a later Discover:** the OA-15385 xlsx (yearly pothole repair counts, aggregate already); the city's pavement management system annual report with SPI by year and its scale; the Seoul road maintenance budget; Seoul's 120 Dasan call centre or 응답소 complaint statistics for road damage.

## Assess result (2026-12-24)

`scripts/assess_seoul.py` re-derived all 16 claims from html.parser text nodes, taking the other statement of a figure where the release gives two (the 2026 bullet summary for the pothole counts and maintenance cycle, the 2019 subtitle for the aged share): 5 supported (the 2025 pothole count and its fall, the plan's pavement-life target, the bus-stop count, the maintenance-cycle target), 11 kept provisional (undefined aged pavement, SPI range and earlier survey year, unnamed averaging years, unstated pothole counting method for the 2019 figures, complaint channels, and the open data page's contradictory description). None speculative.

## Draft result (2026-12-24)

`dossier.md` written from all 16 claims. SPI and the aged-pavement share sit under the survey section with their limits stated (index range, survey technique and the earlier survey's date not given; aged pavement undefined); complaints under What residents reported with the demand disclaimer; pothole counts under Spending and repair performance as potholes found and repaired, not as condition or demand. The dossier follows the city's March 2025 start date for the standard pavement model and notes Etoday's March 2024. Remaining check warnings are years followed by commas, the "30-year" plan name and the two dataset identifiers; the personal-data warnings are site contact emails on three pages, none reproduced.

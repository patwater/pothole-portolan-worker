# Ottawa: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Ottawa is one of them.

## Data regime (appears to be)

A Canadian open data regime. Ottawa appears to publish 311 service requests, pothole requests among them, as yearly open data files, and Ontario's asset management rules require it to report road condition in an asset management plan. If that holds, Ottawa tests a second Ontario city beside Toronto under the same provincial rules.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Condition | Road condition in the asset management plan | `measured_condition` |
| Repair output | Potholes repaired counts | `program_output` |
| Spending | Road renewal in the budget | `spending` |

## Things to watch for in later behaviors

- **Provincial standards.** Ontario's minimum maintenance standards may set pothole repair times by road class; record the class and the standard as written.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Are the 311 files yearly, and do they carry a pothole type and close dates?
2. What index does the asset management plan use for road condition?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

7 sources listed, found by web search only; no page was opened. Ottawa publishes transportation asset management plans for 2022 and 2025, which Ontario requires, plus road maintenance and pothole pages that may carry its maintenance standards. The 311 data should sit on the city's open data portal; a federal catalog record of a 311 dataset turned up but its publisher is not yet known. Open after this run: the condition index in the plans and the 311 dataset's address.

## Extract result (2026-12-24)

27 claims written, all provisional, by `scripts/extract_ottawa.py`, from the two asset management plans.

- **2025 plan** (version 2.0, May 2025; asset data from March 2024). Average PQI of paved roads 59 (2019) and 57 (2023); the roads' condition profile weighted by replacement cost (10, 26, 48, 12 and 4 percent Very Good to Very Poor); PQI 51.4 in areas of strong equity concern against 57.6 elsewhere (2023); survey cycles (freeway 2 years, arterials and collectors 3, locals and lanes 5; Automatic Road Analyzer, one combined index); 12,758 lane-km, a replacement cost of 24,964 million CAD (2024 dollars) and an average age of 45 years; the ten-year (2024-2033) roads renewal need of 2,590.6 million, planned funding of 665.5 million and a gap of 1,925.1 million, plus 472.4 million of integrated (opportunistic) renewal; a roads renewal funding ratio of 0.3 percent (target 1.1 percent by 2033); and the plan's expected PQI of 40 by 2033 under planned funding against a target of 65, both written as `policy`, not as condition.
- **2022 plan** (version 1.1, March 2022; the city's first under O. Reg. 588/17). 12,405 lane-km over 6,043 km, a replacement cost of 16.02 billion CAD (price year not stated), the same PQI of 59 as current (checked against the 2025 plan's 2019 figure), and the ten-year comparison of planned resurfacing and preservation investment (607.5 million) with the cost of holding all roads at their current level of service (1,535.0 million), with the difference by class: arterials 72.3, collectors 183.0, local roads and lanes 672.2 million.
- All dollar figures are Canadian dollars, which the kind_units check accepts; nothing was held back by the currency rule.
- **Misfiled:** `ott-311-open-canada` is the City of Montreal's 311 dataset on the Open Government Portal (published through Quebec's portal), not Ottawa's. Nothing taken; the script stops if it stops naming Montreal.
- **Unavailable:** every ottawa.ca page listed (the resurfacing news release, both 311 and maintenance pages, the open data portal) answered HTTP 403.
- **Not extracted:** the 2022 plan's roads condition chart (an image with no text layer), and both plans' all-asset figures.

**Sources wished for:** Ottawa's 311 service request data on its own open data portal (pothole requests by year); the road maintenance page with the Ontario Minimum Maintenance Standards repair times for potholes; the city's pothole repair counts (often in news releases); the roadmap-to-resurfacing release (lane-km resurfaced and the resurfacing budget); the PQI share of the network surveyed each year; the plans' definition of areas of strong equity concern.

## Assess result (2026-12-24)

`scripts/assess_ottawa.py` re-derived all 27 claims by a second path: table rows from `pdftotext -raw` lines, and, for the two charts whose labels raw mode scrambles (the roads condition profile and the average age), word positions from `pdftotext -bbox`, taking the figures on the Roads bar's line left to right. 16 supported, 11 kept provisional, none speculative. The roads gap equals need less funding, and the 2022 plan's three class differences add up to its cost less its planned investment. Kept provisional: the chart-read average age, the 2033 expected and target PQI, the modelled renewal need and gap, the 2022 plan's preliminary cost estimates, and the two equity-area PQI figures (the areas are not defined in the archived text).

## Draft result (2026-12-24)

`dossier.md` written from all 27 claims (16 supported, 11 provisional). Condition: the average PQI for 2019 and 2023 with the survey method and cycles, the replacement-cost condition profile and the equity-area averages. Demand and pothole repair: none, said plainly, because every ottawa.ca page was refused. Spending: the 2025 plan's roads inventory, valuation, renewal need, funding, gap and funding ratio, and the 2022 plan's resurfacing funding difference by road class, kept apart from the 2025 figures because the 2022 price year is not stated. The 2033 expected and target PQI appear in the summary as forecasts and targets, not as measurements.

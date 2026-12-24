---
slug: ottawa
city: Ottawa
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Ottawa: potholes and pavement condition

## Summary

Ottawa reports its road condition through the transportation asset management plans that Ontario requires of every municipality. The 2025 plan puts the average Pavement Quality Index of the city's paved roads at {{claim:ott-paved-roads-avg-pqi-2023}} for 2023, down from {{claim:ott-paved-roads-avg-pqi-2019}} for 2019, in the plan's Fair band. Under planned funding it expects the average to fall to {{claim:ott-paved-roads-pqi-2033-expected}} by 2033, against a target of {{claim:ott-paved-roads-pqi-2033-target}}, because renewal funding for roads covers only part of the modelled need: over 2024 to 2033 it finds a roads renewal gap of {{claim:ott-roads-renewal-gap-2024-2033}}.

This version has no pothole figures. Every page on the city's own website, including its pothole reporting and road maintenance pages and its open data portal, refused this project's fetcher, so there is no count of pothole requests, no repair standard and no count of potholes filled.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. All dollar figures are Canadian dollars. What the sources do not say is listed near the end.

## Data regime

Ottawa's regime is provincially required asset management planning. Ontario Regulation 588/17 obliges municipalities to publish asset management plans that state the condition of their roads, the levels of service they provide and the cost of keeping them up. Ottawa's first transportation plan under the regulation came out in March 2022, and its second, which adds target service levels and a funding gap analysis, in May 2025. Residents report potholes to the city by phone and online, and the city runs an open data portal, but neither the city's request pages nor its portal could be archived. A federal open data record that was listed as Ottawa's request dataset turned out to be Montreal's; it appears in the source list below, but nothing in this dossier comes from it.

## What the pavement survey measures

Ottawa rates its paved roads with a Pavement Quality Index (PQI), scored from 0 to 100. An Automatic Road Analyzer collects surface distress and ride comfort data, with pavement images every ten metres, and the results are combined into one index. The 2025 plan gives the survey cycle by road class: every two years for the City Freeway, every three years for arterials and collectors, and every five years for local roads and lanes. A year's network average therefore mixes surveys taken in different years. The plans do not say what share of the network was surveyed for a given year or how the average is weighted.

The average PQI of paved roads was {{claim:ott-paved-roads-avg-pqi-2019}} in 2019, the figure the 2022 plan reported as current, and {{claim:ott-paved-roads-avg-pqi-2023}} in 2023. The 2025 plan bands the index Very Good from 80 to 100, Good from 60 to 80, Fair from 40 to 60, Poor from 20 to 40 and Very Poor below 20, so both averages sit in the Fair band.

The 2025 plan also rates the roads asset class on asset data from March 2024, weighting each rating by replacement cost rather than by length:

| Rating | Share of roads by replacement cost |
|---|---|
| Very Good | {{claim:ott-roads-condition-very-good-share-2024}} |
| Good | {{claim:ott-roads-condition-good-share-2024}} |
| Fair | {{claim:ott-roads-condition-fair-share-2024}} |
| Poor | {{claim:ott-roads-condition-poor-share-2024}} |
| Very Poor | {{claim:ott-roads-condition-very-poor-share-2024}} |

As an equity measure, the plan reports an average PQI of {{claim:ott-avg-pqi-equity-areas-2023}} in areas of strong equity concern and {{claim:ott-avg-pqi-other-areas-2023}} elsewhere in the city for 2023. The archived text does not define the areas of strong equity concern.

## What residents reported

No count of pothole requests was archived. The city's 311 road maintenance page, its pothole reporting page and its open data portal all refused the fetcher. Any count taken from them later will measure how much residents report, which depends on how readily people use 311, how much they trust it and who lives where. It will not measure the roads, and it must not be used to compare Ottawa with other cities.

## Spending and repair performance

No pothole repair figure was archived: neither the repair standard the city works to nor a count of potholes filled.

The 2025 plan counts {{claim:ott-roads-lane-km-2024}} of roads, with a replacement cost of {{claim:ott-roads-replacement-cost-2024}} and an average age of {{claim:ott-roads-average-age-2024}}. For the ten years 2024 to 2033 it estimates the renewal need of the roads at {{claim:ott-roads-renewal-need-2024-2033}}, against planned renewal funding of {{claim:ott-roads-renewal-funding-2024-2033}}, leaving a gap of {{claim:ott-roads-renewal-gap-2024-2033}}. Separately, it plans {{claim:ott-roads-integrated-renewal-2024-2033}} for roads renewed together with other projects, which it assumes is fully funded. The plan also reports the renewal funding ratio for roads, renewal funding as a share of replacement cost: {{claim:ott-roads-renewal-funding-ratio-2023}} for 2023, against a target of {{claim:ott-roads-renewal-funding-ratio-2033-target}} by 2033. Needs and gaps are modelled estimates, and funding figures are planned amounts, not money spent.

The 2022 plan made the same comparison on a different basis. It counted {{claim:ott-2022-roads-lane-km}} of roads with a replacement cost of {{claim:ott-2022-roads-replacement-cost}}. Over ten years it set the city's planned investment in road resurfacing and preservation, which follows a 2017 long-range financial plan that puts critical roads first, at {{claim:ott-2022-road-resurfacing-planned-10yr}}, against an estimated {{claim:ott-2022-road-resurfacing-cost-current-los-10yr}} to hold every road at its current level of service. Most of the difference fell on local streets:

| Road class | Ten-year renewal funding difference, 2022 plan |
|---|---|
| City Freeway | none |
| Arterials | {{claim:ott-2022-road-funding-difference-arterials-10yr}} |
| Collectors | {{claim:ott-2022-road-funding-difference-collectors-10yr}} |
| Local roads and lanes | {{claim:ott-2022-road-funding-difference-local-roads-10yr}} |

The 2022 plan does not state the price year of its figures, so they are not set against the 2025 plan's figures in 2024 dollars.

## What could not be found

- **Pothole requests.** The city's request pages and open data portal refused the fetcher, and the federal record listed for Ottawa's request data is Montreal's. No count of pothole requests is available.
- **Pothole repair standard and performance.** The road maintenance and pothole reporting pages refused the fetcher, so neither the repair times the city works to nor its performance against them is known.
- **Potholes filled and lane-kilometres resurfaced.** The city's news release on its resurfacing program refused the fetcher, and neither plan gives a yearly count of potholes filled or roads resurfaced.
- **Survey coverage.** Neither plan says what share of the network was surveyed for a given year's average PQI, or how the average is weighted.
- **The 2022 plan's condition chart.** The 2022 plan shows the condition of its roads in a chart with no text layer, which could not be read.
- **Actual spending.** Both plans give planned and modelled amounts only; the 2025 plan refers readers to the city's annual budget documents for past spending, which were not listed.

## Sources

## Version history

Version 1: first draft, queued for review.

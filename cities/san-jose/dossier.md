---
slug: san-jose
city: San Jose
version: 1
drafted: 2026-12-28
ledger: claims.yaml
---
# San Jose: potholes and pavement condition

## Summary

San Jose's streets are scored on the Pavement Condition Index used across the Bay Area, and the county transportation authority's 2025 monitoring report gives the city an annual network score of {{claim:sj-pci-2024-vta}} in 2024. None of the city's own pavement, budget or backlog documents could be archived, because the city's website refused the fetcher, so the spending, backlog and pothole repair figures here come from two 2021 local news articles that restate city figures. No count of pothole requests and no repair time target or measured repair time were found.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

San Jose's Department of Transportation maintains the city's streets. Bay Area cities report pavement condition through the Metropolitan Transportation Commission's StreetSaver system, and the Santa Clara Valley Transportation Authority, the county's congestion management agency, republishes each county jurisdiction's score in its monitoring report, drawing on the commission's data and staff. The commission's Vital Signs page gives the regional picture, but its city figures sit in charts drawn by scripts and could not be read from the archived page.

The city runs an open data portal. Its pavement index dataset page says the city assesses all city streets every few years with a contracted electronic assessment vehicle and estimates the index by an algorithm in the years between; the dataset itself is a map layer of street segments and was not fetched. A paving projects archive is published the same way. A 311 service request dataset holds one file per year of requests of every type.

Every page on the city's main website, and most of the commission's pages, answered the fetcher's robots.txt request with a refusal, so no city report, council memo, audit or budget document was archived. Where the city's figures appear here, they come from San Jose Spotlight, a local nonprofit newsroom, in articles from April and June 2021.

## What the pavement survey measures

The county report defines the Pavement Condition Index as a score from zero to a hundred based on the number and severity of distresses seen in a visual inspection, where zero is failed and a hundred is new. Its Table 1 gives San Jose's annual network score as {{claim:sj-pci-2023-vta}} in 2023 and {{claim:sj-pci-2024-vta}} in 2024. The report does not say what share of the network was inspected in either year, and it does not explain how a single year's score is formed for streets not inspected that year, though the city's dataset page says the off years are estimated.

| Measure | Figure |
|---|---|
| San Jose annual network PCI, 2024 | {{claim:sj-pci-2024-vta}} |
| San Jose annual network PCI, 2023 | {{claim:sj-pci-2023-vta}} |
| Bay Area average PCI, 2024 (three-year moving average) | {{claim:bay-area-pci-2024-mtc}} |
| Regional PCI goal for local roadways | {{claim:bay-area-pci-goal-vta}} |

The regional average is a three-year moving average computed by the commission, so it is regional context and is not set against the city's annual score as a comparison. The regional goal applies to the Bay Area as a whole; the report does not say who set it or when.

In June 2021 San Jose Spotlight reported that city data gave an average index of {{claim:sj-pci-average-2021-spotlight}} and that the city aimed to lift that average to a goal of {{claim:sj-pci-goal-2021-spotlight}}. The article does not say which survey year or which kind of average that figure is, so it is not read together with the county report's annual scores as a trend.

## What residents reported

Residents report potholes through San Jose 311, by app, website or phone. For 2025 the open data portal lists {{claim:sj-311-requests-all-types-2025}}. The page does not say how many of those concern potholes, and the files were not fetched, since they are record-level data; a pothole count would need an aggregate query that the project has not yet set up for this portal. A count of requests shows how much residents report, which depends on app adoption, habit and trust, and it does not measure the streets.

## Spending and repair performance

None of these figures comes from a city document; each is a 2021 news report of a city figure, and all are provisional.

| Measure | Figure |
|---|---|
| Pavement maintenance budget, 2021 financial year | {{claim:sj-pavement-budget-fy2021-spotlight}} |
| Pavement maintenance budget, 2012 financial year | {{claim:sj-pavement-budget-fy2012-spotlight}} |
| Deferred pavement maintenance backlog, 2021 | {{claim:sj-pavement-backlog-2021-spotlight}} |
| Potholes filled in 2020, by a spokesperson's estimate | {{claim:sj-potholes-filled-2020-spotlight}} |
| Three-year paving plan begun in the winter of 2020 to 2021 | {{claim:sj-paving-plan-three-year-miles-spotlight}} |
| Paving planned for 2021 | {{claim:sj-paving-plan-2021-miles-spotlight}} |

The budget figures are budgets, not audited spending, and the article says the largest rise came when county sales tax funds began to flow in the 2020 financial year. The backlog figure is the pavement share of the city's estimate of deferred infrastructure maintenance, a measure of work not yet done rather than money spent. The pothole figure is a rounded estimate given by the department's spokesperson; it counts repairs, not the state of the streets. The paving plans are plans, not miles delivered, and the two articles disagree: the June article gives a smaller figure for the streets the city planned to pave over the next three years, and neither explains the difference.

No repair time target for potholes and no measured repair time was found.

## What could not be found

- **The city's own documents.** Every page on the city's main website, including the pavement page, city documents and news releases, was refused by its robots.txt answer, so no city pavement report, budget, audit or backlog report was archived.
- **The commission's city tables.** The Metropolitan Transportation Commission's index page, its jurisdiction tables for 2021 and 2022 data and its latest release were refused in the same way, and Vital Signs gives its city figures only in script-drawn charts.
- **Pothole requests.** The 311 files on the open data portal are record-level and were not fetched; no count of pothole requests was found. Such a count would not measure the streets.
- **Repair times.** No pothole repair target and no measured time to repair was found.
- **Survey coverage.** No source states the share of the network inspected in a given year.
- **Current spending and output.** No budget, spending or paving figure later than 2021 was found; the statewide needs assessment page archived is a landing page with no figures.

## Sources

## Version history

Version 1: first draft, queued for review.

---
slug: louisville
city: Louisville
version: 1
drafted: 2026-12-28
ledger: claims.yaml
---
# Louisville: potholes and pavement condition

## Summary

Louisville Metro Public Works rated every road it maintains in a 2020 automated survey to the ASTM standard for the Pavement Condition Index, and published the results by road class in its paving plan for fiscal years 2022 to 2024. Local roads, the bulk of the network, had a weighted average of {{claim:lou-pci-local-2020}}, lower than the collector and arterial classes. Metro311 publishes its service requests as yearly open datasets, but no count of pothole requests was fetched; such a count would not measure the streets in any case.

No repair target or measured repair time was found.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Louisville Metro is the merged government of the city and Jefferson County, Kentucky. Public Works keeps a pavement management program, begun in fiscal year 2018 according to its paving plan, built on segment-level condition ratings; the plan published in October 2021 gives the condition by road class and council district, the funding assumptions, estimates of unmet need, and lists of roads proposed for paving with each one's index. Pothole repair is now run by the Louisville Metro Department of Transportation, according to a 2026 press report. The Kentucky Transportation Cabinet rates the state-maintained roads in the county separately. This is a regime with a published engineering survey and open request data, but no performance reporting on repairs among the sources fetched.

Residents report potholes through Metro311, whose service requests are published as yearly datasets following an Open311 bulk format and updated weekly, according to the federal data catalog's page for the 2025 dataset. Those records show what residents report and do not measure the pavement.

Four of the sources listed for this dossier, on the louisvilleco.gov domain, turned out to be publications of the City of Louisville, Colorado, a different and much smaller city. They appear in the source list below but were not used for any figure.

## What the pavement survey measures

Public Works has surveyed its roads three times, according to the plan: in 2013 for all classes, in late 2015 for arterials and collectors only, and in 2020 for all roads. The 2020 survey, finished in December 2020, was an automated rating by a consultant using vehicles with cameras, LiDAR and laser crack measurement, rated to ASTM D6433 with the index computed in the PAVER software. The index runs from 0 to 100, with 86 and above described as very good to excellent and 40 and below as very poor.

| Road class | Weighted average PCI, 2020 |
|---|---|
| Local | {{claim:lou-pci-local-2020}} |
| Secondary collector | {{claim:lou-pci-secondary-collector-2020}} |
| Primary collector | {{claim:lou-pci-primary-collector-2020}} |
| Minor arterial | {{claim:lou-pci-minor-arterial-2020}} |
| Major arterial | {{claim:lou-pci-major-arterial-2020}} |

The plan gives no single figure for the whole network, and it does not describe how the averages are weighted. For local roads it also reports {{claim:lou-local-share-above-55-2020}} in 2020; the plan's own bands for that class add to one point more, so the share is provisional. Public Works set as its goal for arterials and collectors {{claim:lou-pci-goal-arterial-collector}}, with fewer than 2 percent below 40, within three years. The 2013 survey put local roads at {{claim:lou-pci-local-2013}}, but the plan does not say how that survey was done, so the two years are not presented as a measured change.

The state's figure is of another network and another kind. The Kentucky Transportation Cabinet's maintenance rating supplement for fiscal year 2023 rates the potholes feature on state-maintained roads in Jefferson County at {{claim:lou-kytc-jefferson-pothole-score-fy23}}, from sample ratings in 2020 to 2022. The supplement does not state the score's scale, and these are state routes, not Metro streets, so it is not compared with the Metro index.

## What residents reported

No count of pothole requests to Metro311 was fetched. The request data are published, but counting pothole requests needs a grouped query on the Louisville portal that this project's fetcher is not yet allowed to make. A count, when it comes, would show how often residents report, which depends on awareness of Metro311 and trust in it, and would not measure the streets. The Department of Transportation told a reporter in 2026 that crews take pothole requests largely in the order they were submitted while also favoring heavily traveled routes.

## Spending and repair performance

| Measure | Figure |
|---|---|
| Paving budget Public Works planned on for each of fiscal years 2022 to 2024 | {{claim:lou-paving-budget-fy22-24}} |
| Lane miles planned for paving in fiscal year 2022 | {{claim:lou-fy22-planned-lane-miles}} |
| Annual paving budget Public Works estimated it needed in 2022 to maintain the roads | {{claim:lou-annual-maintenance-need-2022}} |
| Annual paving budget Public Works recommended for the next fiscal year | {{claim:lou-recommended-paving-budget}} |
| Unmet paving need, Public Works' estimate | {{claim:lou-unmet-need-public-works-2021}} |
| Unfunded paving need at the start of the consultant's five-year model | {{claim:lou-unmet-need-paver-2021}} |
| Paving allocation in the amended budgets for fiscal year 2027 | {{claim:lou-paving-allocation-fy27}} |
| Potholes filled from January 1 to March 20, 2026, as reported in the press | {{claim:lou-potholes-filled-2026-ytd}} |
| Metro-maintained roads resurfaced in 2015, as reported in the press | {{claim:lou-roads-resurfaced-2015}} |

The planning budget was an assumption of steady funding, not an appropriation. The planned lane miles are planned work, and the plan's district rows add to slightly more than its stated total. The two estimates of unmet need differ by roughly a factor of ten: Public Works says it disagrees with its consultant's model, partly because the age of most pavement segments is unknown, but it gives no method for its own figure. The fiscal year 2027 figure is an allocation in the adopted budgets, as announced by Metro Council, not money spent. The 2026 pothole count comes from a press report of a Mayor's Office release that was not fetched, and it counts repairs, not requests or the state of the streets. The 2015 resurfacing count is a press analysis of city data and counts roads, which vary in length.

## What could not be found

- **Residents' reports.** No count of Metro311 pothole requests was fetched, though the request data are published as yearly datasets; a grouped count needs a fetch policy change. Such a count would not measure the streets.
- **Repair targets and repair times.** No published target for repairing a reported pothole and no measured repair time were found.
- **A survey newer than 2020.** No later Metro pavement survey was fetched. The plan suggested re-measuring arterials and collectors every two or three years and local roads every five.
- **A network-wide index.** The plan reports the index by road class and council district only.
- **Spending outcomes.** No record of what was actually spent on paving, or of lane miles actually paved after 2015, was fetched. The budgets and financial reports page returned not found.
- **Sources for another city.** The 2025 street resurfacing protocol, the six-year paving budget map, the street maintenance page and the report-a-pothole page that were listed belong to Louisville, Colorado, and say nothing about Louisville Metro.

## Sources

## Version history

Version 1: first draft, queued for review.

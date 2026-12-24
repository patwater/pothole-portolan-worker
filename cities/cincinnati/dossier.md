---
slug: cincinnati
city: Cincinnati
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Cincinnati: potholes and pavement condition

## Summary

Cincinnati measures its streets with a consultant's Pavement Condition Index survey and reports street rehabilitation spending and output on its transportation department's website. The latest survey, run in August and September 2025, put the network average at {{claim:cin-network-pci-2025}}, in the Fair band, with about {{claim:cin-pci-backlog-share-2025}} in the report's backlog of roads scored below 40. The department's own page shows a capital street rehabilitation budget of {{claim:cin-cip-budget-fy2023}} in fiscal 2023 while the cost of rehabilitating a lane mile rose to {{claim:cin-rehab-cost-per-lane-mile-fy2023}}, and the lane miles rehabilitated each year fell from {{claim:cin-lane-miles-rehabbed-fy2018}} in fiscal 2018 to {{claim:cin-lane-miles-rehabbed-fy2023}} in fiscal 2023.

Pothole repair is run separately, by the Department of Public Services, on the back of resident reports. A 2023 internal audit found the operation ran on paper, with no standard procedure, no routine inspection of streets and no defined performance metric. No yearly count of pothole requests was archived; the only count is from six weeks of the 2023 winter.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Cincinnati's regime is a periodic consultant survey plus department web pages, with an internal auditor. Two departments share the streets: Transportation and Engineering runs the street rehabilitation program and commissions the pavement survey, and Public Services fills potholes. Residents report potholes through 311Cincy by app, web form or phone, and the city has published a pothole dashboard on its CincyInsights portal, built on its open data portal, since December 2016; neither the dashboard nor the dataset behind it was archived in this round. The city's Internal Audit office examined pothole repair in 2023. Highways and their ramps belong to the state and are outside these figures.

## What the pavement survey measures

The 2025 survey was carried out by Roadway Asset Services between August 10 and September 18, 2025, and reported in March 2026. A vehicle with laser crack measurement and right-of-way cameras drove the network, and software rated the distresses in the outside travel lane of each section under ASTM D6433-11, which scores pavement from 0 (failed) to 100 (excellent). Its coverage was {{claim:cin-pci-centerline-miles-rated-2025}}, about 97 percent of the network's centerline miles; the rest was inaccessible, gated, under construction or otherwise not collected.

The network average was {{claim:cin-network-pci-2025}}. The report also starts its budget scenarios from a network PCI of 60.3, a slightly different figure it does not reconcile. The share of rated centerline miles in each band:

| PCI band | Share of rated centerline miles, 2025 |
|---|---|
| Excellent (92 to 100) | {{claim:cin-pci-band-excellent-share-2025}} |
| Very Good (82 to 91) | {{claim:cin-pci-band-very-good-share-2025}} |
| Good (68 to 81) | {{claim:cin-pci-band-good-share-2025}} |
| Fair (50 to 67) | {{claim:cin-pci-band-fair-share-2025}} |
| Poor (35 to 49) | {{claim:cin-pci-band-poor-share-2025}} |
| Very Poor (20 to 34) | {{claim:cin-pci-band-very-poor-share-2025}} |
| Failed (0 to 19) | {{claim:cin-pci-band-failed-share-2025}} |

The report defines its backlog as roads below a PCI of 40 and puts it at about {{claim:cin-pci-backlog-share-2025}}. That cut does not line up with the band table, which splits at 35, and the backlog sentence names a Serious band the table does not have, so the backlog figure cannot be rebuilt from the table. The distress inventory found low-severity potholes on {{claim:cin-asphalt-segments-low-potholes-2025}} and moderate-severity potholes on {{claim:cin-asphalt-segments-moderate-potholes-2025}}. The survey ran in late summer, after the season when most potholes form and are patched, so these shares say little about potholes in winter.

The transportation department's Street Rehabilitation Program page gives a different overall figure, {{claim:cin-page-overall-pci}}, "based on latest data available", without a date. The page says every street is scored every year, by block or segment, and averaged into one score per street. Since the page does not say which year or method the figure comes from, it is reported here as the city's statement and not set against the 2025 survey.

## What residents reported

The only count archived is from a city release in February 2023: from January 1 to February 9, 2023, the city received {{claim:cin-pothole-requests-2023-jan-feb}} for potholes, excluding duplicates. These counts measure how much residents report, which depends on how readily people use 311, how much they trust it and who lives where. They do not measure the pavement and are not used to compare Cincinnati with any other city. The 2023 audit noted that the request system logs several online requests for the same pothole as separate requests, and that the department relies on residents' reports rather than inspecting streets for potholes.

## Spending and repair performance

The 311 page says Public Services crews respond within {{claim:cin-pothole-response-window-weeks}}, often within a few days, and that high volume and bad weather can stretch that. For the same six weeks of 2023, the city's release counts {{claim:cin-pothole-requests-closed-2023-jan-feb}} and {{claim:cin-potholes-repaired-2023-jan-feb}}, more repairs than requests because one request can cover several holes; the release calls these temporary fixes. Counts of repairs measure crew work, not the pavement.

Internal Audit's July 2023 report on pothole repair found no standard operating procedure, a paper process for assigning work, no systematic inspection of streets, and a single performance standard: that potholes be filled within a reasonable amount of time. Each crew of two to four people could be handed up to {{claim:cin-audit-requests-per-crew-2023}}, and in its sample of daily repair logs the audit found {{claim:cin-audit-repair-logs-incomplete-2023}}. The department agreed with most recommendations but disagreed that every street should be inspected and that it could set a time target, saying it cannot predict pothole volume.

Street rehabilitation is the transportation department's work. Its page says it manages {{claim:cin-lane-miles-managed}} of streets, that the program is budgeted at about {{claim:cin-street-rehab-budget-annual}}, and that it rehabilitates about {{claim:cin-lane-miles-rehabbed-per-year-stated}}. Its own table shows less than that range in recent years, and capital budgets below the round figure:

| Fiscal year | Capital Improvement Program budget | Capital Acceleration Plan budget | Rehab cost per lane mile | Lane miles rehabilitated, excluding grants | Preventive maintenance cost per lane mile | Lane miles of preventive maintenance |
|---|---|---|---|---|---|---|
| 2018 | {{claim:cin-cip-budget-fy2018}} | {{claim:cin-cap-budget-fy2018}} | {{claim:cin-rehab-cost-per-lane-mile-fy2018}} | {{claim:cin-lane-miles-rehabbed-fy2018}} | {{claim:cin-preventive-cost-per-lane-mile-fy2018}} | {{claim:cin-lane-miles-preventive-fy2018}} |
| 2019 | {{claim:cin-cip-budget-fy2019}} | {{claim:cin-cap-budget-fy2019}} | {{claim:cin-rehab-cost-per-lane-mile-fy2019}} | {{claim:cin-lane-miles-rehabbed-fy2019}} | {{claim:cin-preventive-cost-per-lane-mile-fy2019}} | {{claim:cin-lane-miles-preventive-fy2019}} |
| 2020 | {{claim:cin-cip-budget-fy2020}} | {{claim:cin-cap-budget-fy2020}} | {{claim:cin-rehab-cost-per-lane-mile-fy2020}} | {{claim:cin-lane-miles-rehabbed-fy2020}} | {{claim:cin-preventive-cost-per-lane-mile-fy2020}} | {{claim:cin-lane-miles-preventive-fy2020}} |
| 2021 | {{claim:cin-cip-budget-fy2021}} | {{claim:cin-cap-budget-fy2021}} | {{claim:cin-rehab-cost-per-lane-mile-fy2021}} | {{claim:cin-lane-miles-rehabbed-fy2021}} | {{claim:cin-preventive-cost-per-lane-mile-fy2021}} | none (pandemic) |
| 2022 | {{claim:cin-cip-budget-fy2022}} | none | {{claim:cin-rehab-cost-per-lane-mile-fy2022}} | {{claim:cin-lane-miles-rehabbed-fy2022}} | {{claim:cin-preventive-cost-per-lane-mile-fy2022}} | {{claim:cin-lane-miles-preventive-fy2022}} |
| 2023 | {{claim:cin-cip-budget-fy2023}} | none | {{claim:cin-rehab-cost-per-lane-mile-fy2023}} | {{claim:cin-lane-miles-rehabbed-fy2023}} | {{claim:cin-preventive-cost-per-lane-mile-fy2023}} | {{claim:cin-lane-miles-preventive-fy2023}} |
| 2024 (estimated) | {{claim:cin-cip-budget-fy2024}} | none | {{claim:cin-rehab-cost-per-lane-mile-fy2024}} | {{claim:cin-lane-miles-rehabbed-fy2024}} | {{claim:cin-preventive-cost-per-lane-mile-fy2024}} | {{claim:cin-lane-miles-preventive-fy2024}} |
| 2025 (estimated) | {{claim:cin-cip-budget-fy2025}} | none | not given | {{claim:cin-lane-miles-rehabbed-fy2025}} | not given | {{claim:cin-lane-miles-preventive-fy2025}} |

The budgets are amounts set aside, rounded to the nearest hundred thousand dollars, not money spent, and the page notes that lane miles finished in one season may be paid for from several earlier budgets. The Capital Acceleration Plan, an extra source of street money, ran until fiscal 2021. The page's notes mark fiscal 2024 and 2025 as estimates and also say fiscal 2025 data is not yet available.

The 2025 survey report modeled the network's future under several budgets. It took the city's annual pavement budget to be {{claim:cin-scenario-annual-budget-2026}}, estimated that about {{claim:cin-steady-state-budget-need-2025}} would hold the network near its current score, and put the cost of treating every road in its current condition at {{claim:cin-fix-all-need-2025}}, most of it mill and overlay. These are model estimates under the consultant's unit costs and a 4 percent yearly inflation assumption, not amounts appropriated or spent.

## What could not be found

- **Yearly pothole request counts and repair times.** The CincyInsights pothole dashboard and the open data dataset behind it were not archived, so there is no count of requests for a full year and no measure of how long requests stay open. The only count covers January 1 to February 9, 2023.
- **Performance against a repair target.** The pothole request page states a response window, but no source reports how often it is met, and the 2023 audit found no defined metric. Whether the department adopted the audit's recommendations is not known from the archive.
- **The date and basis of the city page's overall PCI.** The page does not say which survey year or averaging gives {{claim:cin-page-overall-pci}}, against the 2025 survey's {{claim:cin-network-pci-2025}}.
- **Earlier surveys and a trend.** No earlier pavement survey report was archived, so the 2025 score cannot be set against past ones. A news report cites a department report to council with a different figure; that report was not archived.
- **Actual spending.** Only budgeted amounts were found. Neither the city's approved capital budget document nor any record of spending on pothole repair by Public Services was archived.
- **The condition-rating page.** The city's page explaining its street ratings was not found at fetch (the server answered that the page does not exist).

## Sources

## Version history

Version 1: first draft, queued for review.

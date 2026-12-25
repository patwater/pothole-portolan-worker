---
slug: philadelphia
city: Philadelphia
version: 1
drafted: 2026-12-25
ledger: claims.yaml
---
# Philadelphia: potholes and pavement condition

## Summary

Philadelphia publishes its 311 requests as open data and has had its pothole repairs audited by the City Controller, but no pavement condition survey of its streets was found. Residents made {{claim:philly-311-street-defect-requests-2025}} under the Street Defect service name in 2025, a count of reports and not a measure of the streets. The city's repair standard for potholes is {{claim:philly-pothole-repair-standard}}. The Controller found {{claim:philly-potholes-repaired-within-standard-2015-2016}} from January 2015 to June 2016, and the city's 311 table gives {{claim:philly-311-street-defect-median-days-to-close-2025}} for Street Defect cases made in 2025.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Philadelphia's regime is open data on the demand side and audit on the repair side. The city publishes every service and information request made to Philly311 since December 2014 as record-level open data on OpenDataPhilly, with an SQL interface. This dossier asked that table only for grouped counts and day figures by year, in groups of ten or more, and never retrieved individual records, because those records carry addresses. The Streets Department repairs potholes on city streets; state roads belong to the Pennsylvania Department of Transportation, and defects within eighteen inches of trolley tracks to SEPTA. The City Controller reviewed the department's pothole repair records in November 2016, and that review is the source for the repair times, potholes filled and miles paved below. No pavement management report from the Streets Department was among the sources fetched.

## What the pavement survey measures

No pavement condition survey of Philadelphia's streets was found in a source this dossier could fetch. No index, scale, survey year, share of the network surveyed or survey method can therefore be stated. The request counts in the next section answer a different question and are not a substitute for a survey.

## What residents reported

These counts measure how many requests residents made, which depends on how readily people use 311, how much they trust it to work, and who lives where. They do not measure road condition, and they must not be used to compare Philadelphia with other cities. A query for any 311 service name containing pothole or street defect returned only one name, Street Defect. The Controller's review says the Streets Department sorts street defects into potholes, cave-ins and ditches, so these counts are wider than potholes alone. Duplicates are not stated to be removed.

| Year | Street Defect requests to Philly311 |
|------|-------------------------------------|
| 2019 | {{claim:philly-311-street-defect-requests-2019}} |
| 2020 | {{claim:philly-311-street-defect-requests-2020}} |
| 2021 | {{claim:philly-311-street-defect-requests-2021}} |
| 2022 | {{claim:philly-311-street-defect-requests-2022}} |
| 2023 | {{claim:philly-311-street-defect-requests-2023}} |
| 2024 | {{claim:philly-311-street-defect-requests-2024}} |
| 2025 | {{claim:philly-311-street-defect-requests-2025}} |

In 2026, up to the day the table was queried, it records {{claim:philly-311-street-defect-requests-2026-to-date}}. The year was not over, so that figure belongs to no row of the table.

For the eighteen months it reviewed, January 2015 to June 2016, the Controller started from the Streets Department's case system, Cityworks, which held {{claim:philly-street-defects-reported-2015-2016}} for the period, before narrowing them to the pothole repairs it examined. That figure comes from a different system and period from the 311 table and is not part of its series.

## Spending and repair performance

The city's service page says the Department of Streets typically repairs potholes within three business days, and the Controller's review gives the same standard, counted from reports made by 2 p.m. on a weekday. It is a standard, not a result.

The Controller examined the records for potholes the Streets Department filled from January 2015 to June 2016.

| Measure, January 2015 to June 2016 | Figure |
|---|---|
| Stated repair standard | {{claim:philly-pothole-repair-standard}} |
| Share repaired within the standard | {{claim:philly-potholes-repaired-within-standard-2015-2016}} |
| Repaired outside the standard | {{claim:philly-potholes-repaired-late-2015-2016}} |
| Took more than 100 days | {{claim:philly-potholes-over-100-days-2015-2016}} |

The review excluded state roads, track areas, cave-ins and ditches, converted calendar days to business days, and noted that one Cityworks case can include several potholes and that duplicate entries may skew the times.

The 311 table gives a second, more recent view: the days from request to close for Street Defect cases that had been closed when the table was queried. These are calendar days, not business days, and a close date records when a case was marked closed, not when a hole was filled; the Controller found state-road cases closed in batches long after repair. They do not measure road condition, and they cover potholes, cave-ins and ditches together, so they are not a direct test of the three-day standard.

| Year of request | Median days to close | One in ten closed cases took more than |
|-----------------|----------------------|-----------------------------------------|
| 2019 | {{claim:philly-311-street-defect-median-days-to-close-2019}} | {{claim:philly-311-street-defect-p90-days-to-close-2019}} |
| 2020 | {{claim:philly-311-street-defect-median-days-to-close-2020}} | {{claim:philly-311-street-defect-p90-days-to-close-2020}} |
| 2021 | {{claim:philly-311-street-defect-median-days-to-close-2021}} | {{claim:philly-311-street-defect-p90-days-to-close-2021}} |
| 2022 | {{claim:philly-311-street-defect-median-days-to-close-2022}} | {{claim:philly-311-street-defect-p90-days-to-close-2022}} |
| 2023 | {{claim:philly-311-street-defect-median-days-to-close-2023}} | {{claim:philly-311-street-defect-p90-days-to-close-2023}} |
| 2024 | {{claim:philly-311-street-defect-median-days-to-close-2024}} | {{claim:philly-311-street-defect-p90-days-to-close-2024}} |
| 2025 | {{claim:philly-311-street-defect-median-days-to-close-2025}} | {{claim:philly-311-street-defect-p90-days-to-close-2025}} |

The Controller's review also reports what the Streets Department did, in figures the department supplied. Fiscal years run July to June. The pothole figures count repair work, not the state of the streets or the number of requests.

| Measure | Figure |
|---|---|
| Potholes filled, FY2014 | {{claim:philly-potholes-filled-fy2014}} |
| Potholes filled, FY2015 | {{claim:philly-potholes-filled-fy2015}} |
| Potholes filled, FY2016 | {{claim:philly-potholes-filled-fy2016}} |
| Annual paving goal | {{claim:philly-paving-goal}} |
| Streets paved, FY2016 | {{claim:philly-miles-paved-fy2016}} |

The review says the department had not met its paving goal since at least 2008, because of a smaller workforce and budget cuts.

No spending figure for pothole repair or paving could be stated from the sources fetched.

## What could not be found

- **A pavement condition survey.** No condition index or survey of Philadelphia's streets was found among the sources fetched.
- **Potholes alone in the 311 table.** The only matching service name is Street Defect, which also covers cave-ins and ditches. The archived queries do not separate them, and request counts would not measure the streets in any case.
- **Open cases.** No count of Street Defect cases still open was fetched, so no backlog can be stated.
- **Recent repair performance against the standard.** The Controller's measure of the three-day standard covers January 2015 to June 2016 only; no later measure in business days was found.
- **The Controller's 2019 paving and potholes data release.** Its archived page has an empty download link, so its figures are not held. A news report says it found a paving shortfall; that report is not used here.
- **The city's 311 visualization.** Not retrieved: its site refused the robots.txt request.
- **The 2008 Streets Department pothole report.** The archived copy is a web-archive frame with no text.
- **Spending.** No budget or expenditure figure for street repair or paving was found in the sources fetched.
- **Recent paving output.** No miles-paved figure after FY2016 was found.

## Sources

## Version history

Version 1: first draft, queued for review.

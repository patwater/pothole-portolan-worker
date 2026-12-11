---
slug: chicago
city: Chicago
version: 1
drafted: 2026-12-08
ledger: claims.yaml
---
# Chicago: potholes and pavement condition

## Summary

Chicago publishes a long, detailed public record of the pothole requests its residents make, and it publishes no pavement survey that this dossier could retrieve. The city's 311 feed records {{claim:chi-311-pothole-requests-2025}} in 2025, of which {{claim:chi-311-pothole-requests-nondup-2025}} were not flagged as duplicates. These counts show how many requests were logged. They do not measure the state of the pavement.

The city's own repair metric states a target of {{claim:chi-pothole-repair-target-days}}, in a dataset last changed in 2014. On the day the feed was read, {{claim:chi-311-pothole-open-requests-at-retrieval}} were still open. The engineering side, a pavement survey index or its equivalent, could not be found in any source this dossier was able to fetch, and the audits that may describe it are closed to automated retrieval.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats, and what the sources do not say is listed near the end.

## Data regime

Chicago's regime is demand-heavy. The Chicago Data Portal publishes 311 service requests as record-level open data in two datasets. The current feed covers requests from late 2018 onward and is updated daily. An older dataset, Pot Holes Reported - Historical, covers requests from 2011 through the move to the new 311 system in 2018. This dossier asked each dataset for grouped counts only, by year, status and the city's duplicate flag, and never retrieved individual records, because those records carry addresses.

The Department of Transportation's service page explains that residents report potholes through 311 and that crews work weekends during pothole season. A separate performance dataset on the portal once tracked the average number of days the department took to complete pothole repairs each week, against a stated target. It has not been updated since 2014.

The Office of Inspector General has published audits of the department's pavement management program and of its performance reporting. Their summaries suggest that the department surveyed arterial streets with a pavement index in some years, but the audits themselves could not be retrieved, so nothing in this dossier depends on them.

## What the pavement survey measures

No pavement condition survey of Chicago's streets was found in a source this dossier could fetch. No index, scale, survey year, share of the network surveyed or survey method can therefore be stated. The request counts in the next section answer a different question and are not a substitute for a survey.

## What residents reported

These counts measure how many pothole requests residents made, which depends on how readily people use 311, how much they trust it to work, and who lives where. They do not measure road condition, and they must not be used to compare Chicago with other cities. One pothole can draw several requests, and the city flags many requests as duplicates. The portal returns only groups of ten or more requests, so every figure is a lower bound.

The current feed's request type is labeled Pothole in Street Complaint. The table gives its yearly counts.

| Year | Requests, duplicates included | Requests not flagged as duplicates |
|------|-------------------------------|------------------------------------|
| 2019 | {{claim:chi-311-pothole-requests-2019}} | {{claim:chi-311-pothole-requests-nondup-2019}} |
| 2020 | {{claim:chi-311-pothole-requests-2020}} | {{claim:chi-311-pothole-requests-nondup-2020}} |
| 2021 | {{claim:chi-311-pothole-requests-2021}} | {{claim:chi-311-pothole-requests-nondup-2021}} |
| 2022 | {{claim:chi-311-pothole-requests-2022}} | {{claim:chi-311-pothole-requests-nondup-2022}} |
| 2023 | {{claim:chi-311-pothole-requests-2023}} | {{claim:chi-311-pothole-requests-nondup-2023}} |
| 2024 | {{claim:chi-311-pothole-requests-2024}} | {{claim:chi-311-pothole-requests-nondup-2024}} |
| 2025 | {{claim:chi-311-pothole-requests-2025}} | {{claim:chi-311-pothole-requests-nondup-2025}} |

In 2026, up to the day the feed was read, the feed records {{claim:chi-311-pothole-requests-2026-to-date}}, duplicates included. The year was not over, so that figure belongs to no row of the table.

The historical dataset came from the city's earlier 311 system. Its request type changed its label from Pot Hole in Street to Pothole in Street in 2013 or 2014, and both labels are counted together. Every request in these years is marked either Completed or Completed - Dup, and the portal's description warns that a request may be marked Completed when no pothole was found.

| Year | Requests, duplicates included | Requests marked Completed rather than Completed - Dup |
|------|-------------------------------|------------------------------------------------------|
| 2011 | {{claim:chi-311-pothole-requests-hist-2011}} | {{claim:chi-311-pothole-requests-hist-nondup-2011}} |
| 2012 | {{claim:chi-311-pothole-requests-hist-2012}} | {{claim:chi-311-pothole-requests-hist-nondup-2012}} |
| 2013 | {{claim:chi-311-pothole-requests-hist-2013}} | {{claim:chi-311-pothole-requests-hist-nondup-2013}} |
| 2014 | {{claim:chi-311-pothole-requests-hist-2014}} | {{claim:chi-311-pothole-requests-hist-nondup-2014}} |
| 2015 | {{claim:chi-311-pothole-requests-hist-2015}} | {{claim:chi-311-pothole-requests-hist-nondup-2015}} |
| 2016 | {{claim:chi-311-pothole-requests-hist-2016}} | {{claim:chi-311-pothole-requests-hist-nondup-2016}} |
| 2017 | {{claim:chi-311-pothole-requests-hist-2017}} | {{claim:chi-311-pothole-requests-hist-nondup-2017}} |

The two datasets come from different systems and flag duplicates differently, so the counts from one should not be set against those from the other as a trend. The years 2010 and 2018 are left out because each dataset covers only part of them.

## Spending and repair performance

The historical dataset records, for each completed request, the number of potholes crews filled on the block. Summed by the year each request was made, that field gives the totals below. They count work recorded against requests, not potholes in the street, and they leave out any repair made outside the 311 process. Some yearly sums contain fractions, which a count of potholes should not have, so how crews entered the field is not settled, and these figures stay provisional.

| Year | Potholes filled, as recorded |
|------|------------------------------|
| 2011 | {{claim:chi-potholes-filled-recorded-2011}} |
| 2012 | {{claim:chi-potholes-filled-recorded-2012}} |
| 2013 | {{claim:chi-potholes-filled-recorded-2013}} |
| 2014 | {{claim:chi-potholes-filled-recorded-2014}} |
| 2015 | {{claim:chi-potholes-filled-recorded-2015}} |
| 2016 | {{claim:chi-potholes-filled-recorded-2016}} |
| 2017 | {{claim:chi-potholes-filled-recorded-2017}} |

The city's performance metric for pothole repair states a target of {{claim:chi-pothole-repair-target-days}}. That is a stated goal, not a measured result, and the dataset that carried it was last changed in 2014, so it may no longer be the city's target. The weekly averages in that dataset were not retrieved.

The open requests on the day the feed was read, {{claim:chi-311-pothole-open-requests-at-retrieval}}, are a snapshot. The number moves every day and rises and falls with the seasons.

No spending figure for street repair or resurfacing could be stated.

## What could not be found

- **A pavement condition index or survey.** None was found in a fetchable source. The Inspector General's [2015 audit of the pavement management program](https://devigchicago.igchicago.org/wp-content/uploads/2023/08/CDOT-Pavement-Management-Audit.pdf) and its [2017 follow-up](https://devigchicago.igchicago.org/wp-content/uploads/2023/08/CDOT-Pavement-Management-Audit-Follow-Up.pdf) may describe arterial surveys, but both were refused by the site's robots.txt, so this dossier cannot say whether a survey exists or when it last ran.
- **Measured repair times.** The Inspector General's [audit of the department's performance reporting](https://igchicago.org/wp-content/uploads/2023/08/CDOT-Serv-Reqs-Performance-Reporting-Audit.pdf) was refused in the same way, and the weekly repair-time data behind the stated target was not retrieved.
- **Spending.** The city's Capital Improvement Program summary returned an access error, and the official budget book was not located. A federal-aid project list from the regional planning agency was archived but has not been read for street repair spending. A secondary budget analysis by the Better Government Association was archived only as a pointer to official documents.
- **The duplicate rule.** How the city decides that a request is a duplicate is not documented in any archived source.

## Sources

## Version history

Version 1: first draft, queued for review.

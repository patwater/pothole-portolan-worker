---
slug: baltimore
city: Baltimore
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Baltimore: potholes and pavement condition

## Summary

This first version of the Baltimore dossier carries only two figures, and it says so plainly. The sources most likely to hold Baltimore's pothole requests, repair performance and audit findings, the city's live 311 data layer and two performance audits of the Department of Transportation by the City Comptroller, refused this project's fetcher. What was archived is the city's description of its Repave Baltimore paving program, which gives no figures, and a 2023 story map for a spring service sprint, which gives the sprint's targets: 9,000 potholes (target)[^1] repaired and 9 lane miles (target)[^2] resurfaced in 90 days.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. The list of what could not be found names the documents that would fill each gap.

## Data regime

Baltimore pairs an open request data system with a city paving program. Residents report potholes by phone, through the Balt311 app or on the web, and the requests are published on the Open Baltimore portal; the sprint story map names the two pothole request types there, one for reports from residents and one for potholes the transportation department finds itself. The Department of Transportation plans resurfacing under Repave Baltimore, with multi-year maps of planned street, sidewalk, alley and ramp work; in-house crews resurface roadways and contractors take larger projects. The City Comptroller has audited the department's performance. Two catalog records that were listed for Baltimore turned out to describe the City of Chicago's pothole datasets; they appear in the source list below but nothing in this dossier comes from them.

## What the pavement survey measures

No measured condition figure for Baltimore was found. The Repave Baltimore pages say the department chooses roads by reviewing their condition, community requests and planned projects, but they give no condition index, scale or survey year. A news report says the department's current pavement condition index is more than ten years old and that a new one was promised; neither the old index nor a new one was archived.

## What residents reported

No count of pothole requests was archived. The live 311 data layer refused the fetcher, and the two federal catalog records that were meant to point to Baltimore's older pothole request extract and repair metric describe Chicago's instead. Any count taken later from Baltimore's own data will measure how much residents report, which depends on how readily people use 311, how much they trust it and who lives where. It will not measure the roads, and it must not be used to compare Baltimore with other cities.

## Spending and repair performance

The only figures are targets. On April 13, 2023, the mayor announced a 90-day spring service sprint that aimed to repair 9,000 potholes (target)[^1] and resurface 9 lane miles (target)[^2], alongside graffiti removal and illegal dumping enforcement, with regular reviews of agency progress. The archived story map shows where pothole requests were filled but gives no total, so whether either target was met is not known from it. Targets are not counts of work done.

No figure for potholes filled in a year, lane miles resurfaced, time to repair or road spending was archived.

## What could not be found

- **Pothole requests and repair times.** The live request data layer refused the fetcher under its robots.txt, and the catalog records listed for Baltimore's historical pothole requests and pothole repair metric are Chicago's. No yearly count of requests and no time to repair is available.
- **Pavement condition.** No condition index, survey report or share of roads by condition was archived. A news report says a new citywide index was due; it was not found here.
- **Audits.** The Comptroller's 2020 performance audit of the Department of Transportation and its audit covering fiscal years 2016 and 2017 refused the fetcher under the Comptroller site's robots.txt.
- **Paving output and spending.** No count of lane miles resurfaced or potholes filled by year, and no resurfacing budget, was archived. The Repave Baltimore pages describe the program without figures, and the city budget was not listed.
- **Sprint results.** No report of what the 2023 sprint achieved against its targets was found.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [0ab9cc2](https://github.com/patwater/pothole-portolan-worker/tree/0ab9cc24c065b065e021239069bacf0783052348) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/cities/baltimore/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/cities/baltimore/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/scripts/extract_baltimore.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/scripts/assess_baltimore.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_baltimore.py` and `python3 -I scripts/assess_baltimore.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- 311 Customer Service Requests (current), ArcGIS feature service. <https://services1.arcgis.com/UWYHeuuJISiGmgXx/ArcGIS/rest/services/311_Customer_Service_Requests_current/FeatureServer>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- 311 Service Requests: Pot Holes Reported, Historical. <https://catalog.data.gov/dataset/311-service-requests-pot-holes-reported-historical>, retrieved 2026-12-21, archived copy [sources/f9360987d43759d39c58c16310e2b2ae1381f55ce506f2df94d7c90be22b8224.html](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/sources/f9360987d43759d39c58c16310e2b2ae1381f55ce506f2df94d7c90be22b8224.html).
- Performance Metrics: Transportation, Pothole Repair. <https://catalog.data.gov/dataset/performance-metrics-transportation-pothole-repair>, retrieved 2026-12-21, archived copy [sources/3572dd1371e4db5681407bf38da0a74f109bb03e24390c0c0fb8b6cb8574e2e0.html](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/sources/3572dd1371e4db5681407bf38da0a74f109bb03e24390c0c0fb8b6cb8574e2e0.html).
- Performance audit of the Department of Transportation (August 2020). <https://comptroller.baltimorecity.gov/files/final-dot-perf-audit-report08-12-2020pdf>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Performance audit of the Department of Transportation, FY16 and FY17 (2018). <https://comptroller.baltimorecity.gov/files/audit-report-draft-dot-perf-fy16-fy17-10222018pdf>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Our Plan to Improve the City's Roadways. <https://www.baltimorecity.gov/transportation/repave-baltimore/what-dot-does>, retrieved 2026-12-21, archived copy [sources/8b20ce0811e798a88a887eb06ccee6c3157c0b30b70d0bcc7d93ede133e59e05.html](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/sources/8b20ce0811e798a88a887eb06ccee6c3157c0b30b70d0bcc7d93ede133e59e05.html).
- Repave Baltimore. <https://www.baltimorecity.gov/transportation/repave-baltimore>, retrieved 2026-12-21, archived copy [sources/05a62e500d64d39e4dc8e6f648a951f7e10d191a8847c9bfcf4b100711f4a6ed.html](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/sources/05a62e500d64d39e4dc8e6f648a951f7e10d191a8847c9bfcf4b100711f4a6ed.html).
- Build Better Bmore Spring Service Sprint. <https://storymaps.arcgis.com/stories/bd34f54e7abe40d1a5e0e306a89949a0>, retrieved 2026-12-21, archived copy [sources/fec3969824d57622d21993245295820842a6d381c28a8e24553ac477ad9171fd.html](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/sources/fec3969824d57622d21993245295820842a6d381c28a8e24553ac477ad9171fd.html).
- Baltimore road conditions, potholes and construction. <https://www.thebanner.com/community/transportation/baltimore-road-conditions-potholes-construction-JQEZ6YPC5ZHGHEPWOV4UHZC3BQ/>, retrieved 2026-12-21, archived copy [sources/edfabc5753b5390473bac65306a0bfde5bb3d0262e20880232aaf7121f79b649.html](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/sources/edfabc5753b5390473bac65306a0bfde5bb3d0262e20880232aaf7121f79b649.html).
## Version history

Version 1: first draft, queued for review.

[^1]: Baltimore's spring 2023 service sprint, announced on April 13, 2023, set a target to repair 9,000 potholes in 90 days. Source: <https://storymaps.arcgis.com/stories/bd34f54e7abe40d1a5e0e306a89949a0>, retrieved 2026-12-21. Archived copy: [sources/fec3969824d57622d21993245295820842a6d381c28a8e24553ac477ad9171fd.html](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/sources/fec3969824d57622d21993245295820842a6d381c28a8e24553ac477ad9171fd.html). Method: Read from the overview of the City of Baltimore's Build Better Bmore Spring Service Sprint story map (ArcGIS StoryMaps), from the text in the page's embedded JSON. Caveats: A target, not a count of repairs made. The archived story map shows a map of pothole requests but no total of potholes repaired, so whether the target was met is not known from it. Its pothole map counts resident requests (TRM-Potholes) and potholes the department spotted itself (TRM-Pickup Pothole).

[^2]: Baltimore's spring 2023 service sprint committed to resurfacing 9 lane miles of road in 90 days, from April 13, 2023. Source: <https://storymaps.arcgis.com/stories/bd34f54e7abe40d1a5e0e306a89949a0>, retrieved 2026-12-21. Archived copy: [sources/fec3969824d57622d21993245295820842a6d381c28a8e24553ac477ad9171fd.html](https://github.com/patwater/pothole-portolan-worker/blob/0ab9cc24c065b065e021239069bacf0783052348/sources/fec3969824d57622d21993245295820842a6d381c28a8e24553ac477ad9171fd.html). Method: Read from the overview and the road resurfacing section of the City of Baltimore's Build Better Bmore Spring Service Sprint story map (ArcGIS StoryMaps), which agree. Caveats: A target, not work done. The overview says miles of road and the resurfacing section lane miles; the section's lane-mile wording is used. A lane mile is one lane of road one mile long.

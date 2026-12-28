---
slug: raleigh
city: Raleigh
version: 1
drafted: 2026-12-28
ledger: claims.yaml
---
# Raleigh: potholes and pavement condition

## Summary

Almost nothing about Raleigh's streets could be archived in this round: every page on the city's website refused the fetcher, so no pavement condition rating, pothole request count, repair target or city budget figure is given here. What the archives do show comes from the state. North Carolina's transportation department allocated Raleigh 7,160,857.47 USD (state street aid allocated to the city)[^1] for the 2025/2026 fiscal year, on a certified network of 1,154.86 miles of locally maintained (non-State System) streets[^2].

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Raleigh's Transportation Department maintains the streets the city is responsible for, while roads on the state highway system are the state's. That split is written into the state's street aid program, known as the Powell Bill: each year a municipality certifies the length of the local streets it maintains, files a street listing and, at least every five years, a certified map, and reports how it spent the previous year's aid. The state's allocation report, which was archived, gives each municipality's certified mileage and award. The expenditure reports the cities file were not among the sources.

The city's own pages on street resurfacing, street maintenance and repairs, its budget books, its 2026 bond referendum and its internal audit reports were all listed but answered the fetcher with a refusal. A comparative benchmarking report on asphalt maintenance from the University of North Carolina's School of Government was listed too, but its address no longer exists.

One other archived document is a project whitepaper from the city's smart cities partnership with NC State University. It describes current pavement condition mapping as relying on expensive specialised vehicles and manual work, and proposes research on automating it, with the city's Transportation Department collecting data and formalising levels of condition severity. It is undated and gives no measurement of Raleigh's streets.

## What the pavement survey measures

No pavement condition rating for Raleigh was archived. The city's resurfacing page, where the rating, its scale, the survey cycle and any condition goal were expected, refused the fetcher. No figure is given here, and none is borrowed from another network.

## What residents reported

No count of pothole requests was archived. The search that found this city's sources suggested that residents report potholes through an online service whose pages are individual reports; none was listed, since they are record-level data. Any such count would show how often residents report, not how the streets are, and would not measure them.

## Spending and repair performance

| Measure | Figure |
|---|---|
| State Street-Aid (Powell Bill) allocation to Raleigh, fiscal year 2025/2026 | 7,160,857.47 USD (state street aid allocated to the city)[^1] |
| Locally maintained streets certified for the 2025 allocation | 1,154.86 miles of locally maintained (non-State System) streets[^2] |

The allocation is state aid paid to the city in two halves, in October and January, not the city's own spending. The state's report says the money is to be spent mainly on resurfacing streets within city limits, but it may also pay for maintaining, repairing, building or widening local streets and for bikeways, greenways and sidewalks. Because Raleigh's estimated population is above the threshold of a 2023 session law for the state's largest municipalities, that law sets its amount directly, and it does not follow the per person and per mile rates used for the other municipalities. The report also says the state's 2025-2026 budget had not passed when it was prepared, so a continuation budget set the total available.

The certified mileage counts the streets the city maintains, not the state roads inside its limits, and the report does not say whether the miles are centerline or lane miles. It is a size of the network, not a measure of its condition or of work done.

No pothole repair target, measured repair time, count of potholes filled or miles resurfaced was found.

## What could not be found

- **The city's own pages.** Every raleighnc.gov page listed, including the annual street resurfacing page, the 2024 resurfacing close-out and 2025 rejuvenation releases, the streets maintenance and repairs page, three budget documents, the bond referendum page and the internal audit reports list, answered with a refusal (HTTP 403).
- **A condition rating.** No pavement condition rating, scale, survey year or share of the network surveyed was found.
- **Residents' reports.** No count of pothole requests was found. Such a count would not measure the streets.
- **Repair times and output.** No pothole repair target, measured repair time, potholes filled or miles resurfaced was found.
- **City spending.** No city budget or expenditure figure for street maintenance or resurfacing was found, and the Powell Bill expenditure report the city files with the state was not archived.
- **Comparative benchmarking.** The listed UNC School of Government benchmarking page answered not found (HTTP 404).

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [6a76a68](https://github.com/patwater/pothole-portolan-worker/tree/6a76a681988b1361591ef65ba343524052dd8c11) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/6a76a681988b1361591ef65ba343524052dd8c11/cities/raleigh/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/6a76a681988b1361591ef65ba343524052dd8c11/cities/raleigh/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/6a76a681988b1361591ef65ba343524052dd8c11/scripts/extract_raleigh.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/6a76a681988b1361591ef65ba343524052dd8c11/scripts/assess_raleigh.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/6a76a681988b1361591ef65ba343524052dd8c11/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/6a76a681988b1361591ef65ba343524052dd8c11/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/6a76a681988b1361591ef65ba343524052dd8c11/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_raleigh.py` and `python3 -I scripts/assess_raleigh.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Annual street resurfacing. <https://raleighnc.gov/transportation/services/annual-street-resurfacing>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- City of Raleigh concludes 2024 street resurfacing program. <https://raleighnc.gov/transportation/news/city-raleigh-concludes-2024-street-resurfacing-program>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Raleigh extends street life with 2025 rejuvenation program. <https://raleighnc.gov/transportation/news/raleigh-extends-street-life-2025-rejuvenation-program>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Streets maintenance and repairs. <https://raleighnc.gov/fix-it-report-it-request-it/streets-maintenance-and-repairs>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- City of Raleigh proposed budget FY2027. <https://cityofraleigh0drupal.blob.core.usgovcloudapi.net/drupal-prod/COR11/city-of-raleigh-proposed-budget-fy2027.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- City of Raleigh FY27 budget in brief. <https://cityofraleigh0drupal.blob.core.usgovcloudapi.net/drupal-prod/COR11/city-0f-raleigh-fy27-budget-in-brief.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- FY26 budget, manager's message. <https://cityofraleigh0drupal.blob.core.usgovcloudapi.net/drupal-prod/COR11/fy26-budget-managers-message.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- 2026 bond referendum. <https://raleighnc.gov/government/2026-bond-referendum>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Internal audit reports. <https://raleighnc.gov/government/internal-audit-reports>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Raleigh and NC State smart cities pavement condition mapping. <https://research.ncsu.edu/docs/dsi/Raleigh-NCState-SmartCities-Pavement-Condition-Mapping-KevinHan.pdf>, retrieved 2026-12-28, archived copy [sources/40c25f1c419a6b2c9c9f7018f283d99036d97dc551821a5504a3e0ea6bc63d17.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6a76a681988b1361591ef65ba343524052dd8c11/sources/40c25f1c419a6b2c9c9f7018f283d99036d97dc551821a5504a3e0ea6bc63d17.pdf).
- Powell Bill state street-aid allocation to municipalities (January 2025, revised). <https://connect.ncdot.gov/municipalities/State-Street-Aid/Powell%20Bill/2025%20State%20Street-Aid%20Allocation%20-%20January_rev04.26.pdf>, retrieved 2026-12-28, archived copy [sources/291a978122a4e94622f1d3a8013088465860467e4ad8831a64c71d14313523fc.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6a76a681988b1361591ef65ba343524052dd8c11/sources/291a978122a4e94622f1d3a8013088465860467e4ad8831a64c71d14313523fc.pdf).
- North Carolina Benchmarking Project: asphalt maintenance and repair. <https://benchmarking.sog.unc.edu/reports/asphalt-maintenance-and-repair/>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
## Version history

Version 1: first draft, queued for review.

[^1]: North Carolina allocated Raleigh $7160857.47 in State Street-Aid (Powell Bill) funds for fiscal year 2025/2026, according to the state transportation department's allocation report. Source: <https://connect.ncdot.gov/municipalities/State-Street-Aid/Powell%20Bill/2025%20State%20Street-Aid%20Allocation%20-%20January_rev04.26.pdf>, retrieved 2026-12-28. Archived copy: [sources/291a978122a4e94622f1d3a8013088465860467e4ad8831a64c71d14313523fc.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6a76a681988b1361591ef65ba343524052dd8c11/sources/291a978122a4e94622f1d3a8013088465860467e4ad8831a64c71d14313523fc.pdf). Method: Read from Raleigh's row of the allocation table; the population award (5,991,899.49) and mileage award (1,168,957.98) add to the total, and the October and January halves (3,580,428.74 and 3,580,428.73) equal it. Caveats: The state's allocation report, not a city publication; an allocation of state aid to the city, not the city's own spending, and the report says the funds are to be spent primarily on resurfacing streets but may also go to other street, bikeway, greenway and sidewalk work. Raleigh is above the 400,000 population threshold for which a 2023 session law sets the amount, so its award does not follow the per capita and per mile rates that apply to other municipalities. The report says the 2025-2026 state budget had not passed, so a continuation budget set the amount available.

[^2]: Raleigh certified 1154.86 miles of non-State System streets for the 2025 Powell Bill allocation, according to the state transportation department's allocation report. Source: <https://connect.ncdot.gov/municipalities/State-Street-Aid/Powell%20Bill/2025%20State%20Street-Aid%20Allocation%20-%20January_rev04.26.pdf>, retrieved 2026-12-28. Archived copy: [sources/291a978122a4e94622f1d3a8013088465860467e4ad8831a64c71d14313523fc.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6a76a681988b1361591ef65ba343524052dd8c11/sources/291a978122a4e94622f1d3a8013088465860467e4ad8831a64c71d14313523fc.pdf). Method: Read from the certified non-system mileage column of Raleigh's row in the allocation table. Caveats: The length of streets the city certifies as its own responsibility, which excludes state-system roads inside the city. The report does not say whether these are centerline or lane miles. A size of the network, not a measure of its condition or of work done.

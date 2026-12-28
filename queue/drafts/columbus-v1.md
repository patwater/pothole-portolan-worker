---
slug: columbus
city: Columbus
version: 1
drafted: 2026-12-28
ledger: claims.yaml
---
# Columbus: potholes and pavement condition

## Summary

Columbus states a repair standard but, in the sources fetched, publishes no measure of its pavement. The city's stated record is 90 percent of reported potholes filled within 3 days (average, lower bound)[^1], and its budgets show what it sets aside for resurfacing and spends on the division that patches potholes. No pavement condition index, no count of residents' pothole reports and no data behind the repair standard were found.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Streets in Columbus, Ohio, are kept by the Department of Public Service, whose Infrastructure Management division employs the street maintenance crews who patch potholes, plow snow and sweep streets. The city maintains its own streets and portions of three state routes inside the city; the interstates are the Ohio Department of Transportation's. The city's pages do not agree on how many lane miles that is: the resurfacing page, the report-a-pothole page, the department's questions page and the operating budget's city profile each give a different total. Resurfacing is funded mainly through voted general obligation bonds in the capital program, and the city publishes yearly street lists for its resurfacing contracts and a map of resurfacing since 2015. This is a budget-and-service-page regime: the city reports what it funds and how it works, not the state of the streets.

## What the pavement survey measures

No pavement condition figure for Columbus was found in the sources fetched. The page on how streets are chosen for resurfacing returned not found, and two press reports that were listed as leads, one on a citywide high-tech street survey in 2023 and one on pothole counts in 2024, refused the fetch. The department's questions page says only that a street put forward for resurfacing is assessed and prioritized with other streets.

## What residents reported

Residents report potholes to the city's 311 Service Center, which forwards each request to the Street Maintenance Section. The department also sends its own street maintenance investigators to find and report potholes, so crews work from both. No count of 311 pothole requests was fetched. A count would show how often residents report, which depends on awareness of 311 and trust in it, and would not measure the streets.

## Spending and repair performance

The report-a-pothole page gives the city's record as 90 percent of reported potholes filled within 3 days (average, lower bound)[^1], a lower bound, since the page says over. The page gives no period, no count and no underlying data, and does not say whether the figure covers requests from residents, potholes found by investigators, or both, so it is the city's own account rather than a measured result. It adds that the crews who fill potholes are the same staff who plow, sweep and mow, and that cold patch used in winter is temporary until hot patch can be laid in warmer months.

| Measure | Figure |
|---|---|
| Infrastructure Management division, street construction, maintenance and repair fund, actual spending in 2024 | 42,187,527 USD (actual expenditure)[^2] |
| The same division and fund, proposed for 2026 | 46,845,347 USD (proposed budget)[^3] |
| Resurfacing Projects category in the 2025 capital budget, revised in July 2025 | 35,106,062 USD (capital budget, revised)[^4] |
| Recurring resurfacing project, estimated 2026 cost | 20,000,000 USD (estimated cost)[^5] |
| Potholes fixed from January 1 to mid-April 2014, as reported in the press | 87,000 potholes fixed (approximate)[^6] |

The division's figures are not a pothole budget: the same crews and fund also cover snow and ice removal, street sweeping and other street work, and the 2026 figure is from the proposed budget, not the adopted one. The 2025 resurfacing figure is budget authority, including money carried over from earlier years, not money spent. The 2026 resurfacing figure is an estimate for a recurring project that covers milling and resurfacing, pavement repairs, curb ramps, curbs and markings. The 2014 count, from a WOSU report citing the city after an unusually snowy and cold winter, counts repairs, not requests and not the state of the streets. The operating budget's performance measures for the department cover refuse, recycling, inspections and bridges, and none for potholes or resurfacing.

## What could not be found

- **Any pavement condition index.** No condition survey, index, scale or share of the network surveyed was found. The street selection page returned not found, and the press report on a 2023 citywide street survey refused the fetch.
- **Residents' reports.** No count of 311 pothole requests was fetched. Such a count would not measure the streets.
- **Data behind the repair standard.** No period, count or method stands behind the stated three-day fill rate, and no measured repair times were found.
- **Lane miles maintained.** The city's own pages give different totals, so none is reported here.
- **Recent repair counts.** The only count of potholes repaired is from 2014, in the press. An old city release on an intensified repair effort returned not found.
- **Adopted 2026 figures.** Only the proposed 2026 operating budget was fetched.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [5be4b8f](https://github.com/patwater/pothole-portolan-worker/tree/5be4b8f88f5454c29dcad5e424f478b0941286bb) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/cities/columbus/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/cities/columbus/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/scripts/extract_columbus.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/scripts/assess_columbus.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_columbus.py` and `python3 -I scripts/assess_columbus.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Street selection for resurfacing. <https://www.columbus.gov/publicservice/streets/Street-Selection-for-Resurfacing/>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Street resurfacing projects. <https://columbus.gov/Business-Development/Design-Construction/Street-Road-Projects/Street-Resurfacing-Projects>, retrieved 2026-12-28, archived copy [sources/1c007386c462c54bafd7d32d999250d8d6ddeff516f9f3b186c88e8af08b6079.html](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/1c007386c462c54bafd7d32d999250d8d6ddeff516f9f3b186c88e8af08b6079.html).
- Report a pothole. <https://columbus.gov/Services/Parking-Street-Services/Report-a-Pothole>, retrieved 2026-12-28, archived copy [sources/d071caa84c1ea3f3b74a347c911022f2378a93730af8fce011a359e99dd19f09.html](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/d071caa84c1ea3f3b74a347c911022f2378a93730af8fce011a359e99dd19f09.html).
- Public Service common questions. <https://www.columbus.gov/Government/Departments/Public-Service-3/Public-Service-Common-Questions>, retrieved 2026-12-28, archived copy [sources/b769aec75d7daf0254408847f74c8b85dce963c0bc269e254b155d9ebd2b3acf.html](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/b769aec75d7daf0254408847f74c8b85dce963c0bc269e254b155d9ebd2b3acf.html).
- 2025-2030 Capital Improvements Program. <https://www.columbus.gov/files/sharedassets/city/v/3/finance/document-library/capital-improvements/2025-2030-cip.pdf>, retrieved 2026-12-28, archived copy [sources/8a1ce1d00068c60f4bc50795f5e0a77361f7a959943c456c5d48eb11c006b3d0.pdf](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/8a1ce1d00068c60f4bc50795f5e0a77361f7a959943c456c5d48eb11c006b3d0.pdf).
- 2025 Capital Improvement Budget. <https://www.columbus.gov/files/sharedassets/city/v/3/finance/document-library/capital-improvements/2025-capital-improvement-budget.pdf>, retrieved 2026-12-28, archived copy [sources/1614c2d014a090becf76c0a08e564f9d0014e858b31c4cad55e42f9e3c32d0b6.pdf](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/1614c2d014a090becf76c0a08e564f9d0014e858b31c4cad55e42f9e3c32d0b6.pdf).
- FY2026 proposed operating budget. <https://www.columbus.gov/files/sharedassets/city/v/2/finance/budget/2026/fy2026-proposed-operating-budget.pdf>, retrieved 2026-12-28, archived copy [sources/e95d7ce330abdab4aaee714d302a094d4424383f14ac2d612856021c438259ba.pdf](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/e95d7ce330abdab4aaee714d302a094d4424383f14ac2d612856021c438259ba.pdf).
- City of Columbus to start intensified pothole repair effort. <https://www.columbus.gov/Templates/Detail.aspx?id=58496>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Cities turn to high-tech street surveys (Axios Columbus, September 2023). <https://www.axios.com/local/columbus/2023/09/25/columbus-high-tech-street-survey>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- All those pesky Columbus potholes, counted (Axios Columbus, April 2024). <https://www.axios.com/local/columbus/2024/04/12/local-potholes-odot-report>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Columbus road crews fix 87,000 potholes (WOSU, April 2014). <https://www.wosu.org/news/2014-04-15/columbus-road-crews-fix-87-000-potholes>, retrieved 2026-12-28, archived copy [sources/7e80b8cbf5c15303d9b434ec5682a05245ab04641ba94266b3449fade0e0e78d.html](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/7e80b8cbf5c15303d9b434ec5682a05245ab04641ba94266b3449fade0e0e78d.html).
## Version history

Version 1: first draft, queued for review.

[^1]: The City of Columbus says that, on average, over 90 percent of reported potholes are filled within 3 days of being reported. Source: <https://columbus.gov/Services/Parking-Street-Services/Report-a-Pothole>, retrieved 2026-12-28. Archived copy: [sources/d071caa84c1ea3f3b74a347c911022f2378a93730af8fce011a359e99dd19f09.html](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/d071caa84c1ea3f3b74a347c911022f2378a93730af8fce011a359e99dd19f09.html). Method: Read from the Pothole Patching Policy and Practice section of the city's report-a-pothole page (an average of over N% being filled within D days of being reported). Caveats: The city's own description, with no period, no count of potholes and no underlying data; a lower bound (over). Potholes are found both through 311 requests and by the department's own investigators, and the page does not say which reports the figure covers.

[^2]: Columbus's Infrastructure Management division, whose crews repair potholes, spent $42,187,527 from the street construction, maintenance and repair fund in 2024, according to the FY2026 proposed operating budget. Source: <https://www.columbus.gov/files/sharedassets/city/v/2/finance/budget/2026/fy2026-proposed-operating-budget.pdf>, retrieved 2026-12-28. Archived copy: [sources/e95d7ce330abdab4aaee714d302a094d4424383f14ac2d612856021c438259ba.pdf](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/e95d7ce330abdab4aaee714d302a094d4424383f14ac2d612856021c438259ba.pdf). Method: Read from the 2024 Actual column of the Infrastructure Management row under the Street Construction, Maintenance, and Repair Fund in the Public Service financial summary by fund. Caveats: The division also does snow and ice removal, street sweeping and other street work, so the figure is not a pothole budget; it is the division's spending in the street construction, maintenance and repair fund only.

[^3]: The FY2026 proposed operating budget gives Columbus's Infrastructure Management division $46,845,347 in the street construction, maintenance and repair fund for 2026. Source: <https://www.columbus.gov/files/sharedassets/city/v/2/finance/budget/2026/fy2026-proposed-operating-budget.pdf>, retrieved 2026-12-28. Archived copy: [sources/e95d7ce330abdab4aaee714d302a094d4424383f14ac2d612856021c438259ba.pdf](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/e95d7ce330abdab4aaee714d302a094d4424383f14ac2d612856021c438259ba.pdf). Method: Read from the 2026 Proposed column of the same row; the division's expense breakdown by category (personnel, materials, services, other, capital) adds up to it. Caveats: A proposed budget, not the adopted budget or money spent. The division also does snow and ice removal, street sweeping and other street work, so the figure is not a pothole budget; it is the division's spending in the street construction, maintenance and repair fund only.

[^4]: Columbus's 2025 Capital Improvement Budget carries $35,106,062 in its Resurfacing Projects category, including carryover from earlier years. Source: <https://www.columbus.gov/files/sharedassets/city/v/3/finance/document-library/capital-improvements/2025-capital-improvement-budget.pdf>, retrieved 2026-12-28. Archived copy: [sources/1614c2d014a090becf76c0a08e564f9d0014e858b31c4cad55e42f9e3c32d0b6.pdf](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/1614c2d014a090becf76c0a08e564f9d0014e858b31c4cad55e42f9e3c32d0b6.pdf). Method: Read from the Resurfacing Projects category total in the Department of Public Service section of the 2025 Capital Improvement Budget dated July 28, 2025; the six project totals add up to it. Caveats: A budget authority, not money spent, and it includes carryover from earlier years alongside new bond funding. It covers resurfacing, not pothole patching.

[^5]: Columbus's capital program in the FY2026 proposed operating budget gives its recurring street resurfacing project an estimated 2026 cost of $20,000,000, funded by voted general obligation bonds. Source: <https://www.columbus.gov/files/sharedassets/city/v/2/finance/budget/2026/fy2026-proposed-operating-budget.pdf>, retrieved 2026-12-28. Archived copy: [sources/e95d7ce330abdab4aaee714d302a094d4424383f14ac2d612856021c438259ba.pdf](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/e95d7ce330abdab4aaee714d302a094d4424383f14ac2d612856021c438259ba.pdf). Method: Read from the Resurfacing project entry of the Capital Improvements Program section of the proposed operating budget (Type: Recurring; Estimated 2026 Cost). Caveats: An estimate in a proposed budget, not an appropriation or money spent. The work includes mill and resurface, pavement repairs, ramps, curbs and markings.

[^6]: WOSU reported in April 2014 that Columbus road crews had fixed nearly 87,000 potholes since the beginning of 2014, citing the city. Source: <https://www.wosu.org/news/2014-04-15/columbus-road-crews-fix-87-000-potholes>, retrieved 2026-12-28. Archived copy: [sources/7e80b8cbf5c15303d9b434ec5682a05245ab04641ba94266b3449fade0e0e78d.html](https://github.com/patwater/pothole-portolan-worker/blob/5be4b8f88f5454c29dcad5e424f478b0941286bb/sources/7e80b8cbf5c15303d9b434ec5682a05245ab04641ba94266b3449fade0e0e78d.html). Method: Read from the WOSU report published April 15, 2014; its two period counts (43,733 from January 1 to March 16 and 43,063 in the month from March 17) add to just under the total. Caveats: A press report of a city statement, twelve years old and after an unusually snowy winter. It counts repairs, not requests and not the state of the streets.

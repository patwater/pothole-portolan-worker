---
slug: denver
city: Denver
version: 1
drafted: 2026-12-13
ledger: claims.yaml
---
# Denver: potholes and pavement condition

## Summary

Denver publishes a service goal for pothole requests but, in the sources fetched, no pavement condition report of its own. The only condition figure found comes secondhand: in a trade association's statewide summary, the city reported a pavement condition index of 76 PCI points[^1]. No count of residents' pothole reports and no record of how often the service goal is met were fetched.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Denver's streets are maintained by its Department of Transportation and Infrastructure. Residents report potholes through the city's non-emergency service line, which routes each case to the department, and the department publishes a goal in business days for each common type of request. The city auditor's 2025 audit of that service line found that the routing and resolution of cases between it and the departments it serves was informal and lacked central oversight; it gives no pothole figures, and request counts would not measure the streets in any case. No city pavement management report was found among the fetched sources. The condition and paving figures here come from the Colorado Asphalt Pavement Association's 2025 summary of local agency paving programs, which compiles what each agency reported to its survey.

## What the pavement survey measures

The association's summary lists Denver with a pavement condition index of 76 PCI points[^1]. The summary does not give the index's scale, how Denver surveyed its streets, what share of the network was surveyed or when; it records only the year of Denver's answer. The figure is therefore provisional and is not compared with any other agency's index in the same table, since agencies' indices are not necessarily computed the same way.

## What residents reported

No count of pothole requests to the city's service line was fetched. Such a count would show how often residents report, not the state of the streets.

## Spending and repair performance

| Measure | Figure |
|---|---|
| Service goal for a pothole request | 5 business days (service goal for pothole requests)[^2] |
| Annual asphalt program reported for the association's 2025 summary | 23,700,000 USD[^3] |

The service goal is in business days and, by the department's own account, reflects historical average completion times rather than a promise; actual times vary with staffing, equipment, weather and the volume of requests. The paving figure is a budgeted program for mill and overlay, preventive treatment and crack seal as reported to the association, not audited spending, and it does not cover pothole patching. The department's street maintenance page says crews patch potholes with hot asphalt in warm weather and with temporary cold asphalt in winter.

## What could not be found

- **A city condition report.** No pavement condition report or distribution published by the city was fetched.
- **Residents' reports.** No count of pothole requests was fetched; the next step is the service request data in Denver's open data catalog. Such a count would not measure the streets.
- **Repair times achieved.** No record of how often the pothole service goal is met was found.
- **Audited spending.** No city budget or expenditure figure for street maintenance was found in the sources fetched.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [b24ab6f](https://github.com/patwater/pothole-portolan-worker/tree/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/cities/denver/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/cities/denver/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/scripts/extract_denver.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/scripts/assess_denver.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_denver.py` and `python3 -I scripts/assess_denver.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Denver 311 and select agency case management (audit). <https://www.denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Auditors-Office/Audit-Services/Audit-Reports/Denver-311-and-Select-Agency-Case-Management>, retrieved 2026-12-13, archived copy [sources/83c855120b2ae7e2f2230e38401318a85f60f93ae6090cd4dc6387abbeff55d1.html](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/sources/83c855120b2ae7e2f2230e38401318a85f60f93ae6090cd4dc6387abbeff55d1.html).
- Resident level of service for DOTI requests. <https://www.denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Department-of-Transportation-and-Infrastructure/Resident-Level-of-Service-for-DOTI-Requests>, retrieved 2026-12-13, archived copy [sources/d37f72f35cbfa9e31cc5f6982d6c054269d564bc35c14699a23c4a336c34cb9b.html](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/sources/d37f72f35cbfa9e31cc5f6982d6c054269d564bc35c14699a23c4a336c34cb9b.html).
- Street maintenance and improvement. <https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Department-of-Transportation-and-Infrastructure/Programs-Services/Street-Maintenance>, retrieved 2026-12-13, archived copy [sources/50eb7825e1a95bb55de400ae188b1e7fd2da3d53c9ff20686d9a69d06bd33cfd.html](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/sources/50eb7825e1a95bb55de400ae188b1e7fd2da3d53c9ff20686d9a69d06bd33cfd.html).
- Streets. <https://denvergov.org/Vehicles-Parking/Streets>, retrieved 2026-12-13, archived copy [sources/d146a3d0aa9b3697eb2a73b73b56a874bc6f3a8229cd31c9dd1ab68e3216a151.html](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/sources/d146a3d0aa9b3697eb2a73b73b56a874bc6f3a8229cd31c9dd1ab68e3216a151.html).
- Data and maps. <https://www.denvergov.org/Government/Data-and-Maps>, retrieved 2026-12-13, archived copy [sources/f65dcde62df8babf344024a143b2215c6e32c0d92b82be3353924542127e3c5e.html](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/sources/f65dcde62df8babf344024a143b2215c6e32c0d92b82be3353924542127e3c5e.html).
- Auditor's Office 2025 annual report. <https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Auditors-Office/Audit-Services/2025-Annual-Report>, retrieved 2026-12-13, archived copy [sources/5f6a1b1ebbf3cab4f5359271d576bc896364dcb5e1cbb4b017a94487daa3d0a1.html](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/sources/5f6a1b1ebbf3cab4f5359271d576bc896364dcb5e1cbb4b017a94487daa3d0a1.html).
- Transportation Infrastructure Summary 2025. <https://capa.memberclicks.net/assets/docs/Transportation%20Infrastructure%20Summary%202025.pdf>, retrieved 2026-12-13, archived copy [sources/a661d1158baf78e4a74ddf17519c1508a5bf1c2e7d103c8fff4f9d2e5a5f61b0.pdf](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/sources/a661d1158baf78e4a74ddf17519c1508a5bf1c2e7d103c8fff4f9d2e5a5f61b0.pdf).
## Version history

Version 1: first draft, queued for review.

[^1]: Denver reported a Pavement Condition Index of 76 for its 5,897 paved lane miles, in the Colorado Asphalt Pavement Association's 2025 summary of local agency paving programs. Source: <https://capa.memberclicks.net/assets/docs/Transportation%20Infrastructure%20Summary%202025.pdf>, retrieved 2026-12-13. Archived copy: [sources/a661d1158baf78e4a74ddf17519c1508a5bf1c2e7d103c8fff4f9d2e5a5f61b0.pdf](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/sources/a661d1158baf78e4a74ddf17519c1508a5bf1c2e7d103c8fff4f9d2e5a5f61b0.pdf). Method: Read from Denver's row of the summary table (paved lane miles, year, annual asphalt program, dollars per lane mile, PCI); the budget divided by the lane miles reproduces the per-mile column. Caveats: The figures are Denver's answers to the Colorado Asphalt Pavement Association's survey of local agencies, as compiled in the association's 2025 summary, not a city publication. The summary does not say how or when Denver's index was surveyed, and agencies' indices are not necessarily comparable.

[^2]: Denver's Department of Transportation and Infrastructure sets a level of service goal of 5 business days for pothole requests, according to its resident level of service page. Source: <https://www.denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Department-of-Transportation-and-Infrastructure/Resident-Level-of-Service-for-DOTI-Requests>, retrieved 2026-12-13. Archived copy: [sources/d37f72f35cbfa9e31cc5f6982d6c054269d564bc35c14699a23c4a336c34cb9b.html](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/sources/d37f72f35cbfa9e31cc5f6982d6c054269d564bc35c14699a23c4a336c34cb9b.html). Method: Read from the Street Maintenance row for Pothole in the department's table of level of service goals; the page says the goals are in business days. Caveats: A goal, not a measured repair time. The page says the goals reflect historical average completion times and that actual resolution times vary with staffing, fleet, weather and request volume.

[^3]: Denver reported an annual asphalt program of $23,700,000 (mill and overlay, preventive treatment and crack seal), or $4,019 per paved lane mile, in the Colorado Asphalt Pavement Association's 2025 summary. Source: <https://capa.memberclicks.net/assets/docs/Transportation%20Infrastructure%20Summary%202025.pdf>, retrieved 2026-12-13. Archived copy: [sources/a661d1158baf78e4a74ddf17519c1508a5bf1c2e7d103c8fff4f9d2e5a5f61b0.pdf](https://github.com/patwater/pothole-portolan-worker/blob/b24ab6fd1d82d9c5414c12da4306e6a2381c2a88/sources/a661d1158baf78e4a74ddf17519c1508a5bf1c2e7d103c8fff4f9d2e5a5f61b0.pdf). Method: Read from Denver's row of the summary table; the per-lane-mile figure was checked against budget divided by lane miles. Caveats: The figures are Denver's answers to the Colorado Asphalt Pavement Association's survey of local agencies, as compiled in the association's 2025 summary, not a city publication. A budgeted program figure, not audited expenditure, and it covers paving treatments only, not pothole patching.

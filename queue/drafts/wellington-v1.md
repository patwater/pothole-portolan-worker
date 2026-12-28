---
slug: wellington
city: Wellington
version: 1
drafted: 2026-12-28
ledger: claims.yaml
---
# Wellington: potholes and pavement condition

## Summary

New Zealand requires every council to report a road condition measure, smooth travel exposure, in its annual report, and Wellington City Council is one of them. This version could not retrieve its figures. Every source on the council's own website was refused to this bot, so no condition figure, request count or response time for Wellington appears below.

What remains is financial and national. Stats NZ's local authority statistics give the council's operating expenditure on roading as 42,052 thousand New Zealand dollars[^1] in the year ended June 2015 and 87,131 thousand New Zealand dollars[^2] in the year ended June 2025, in dollars of each year. Two reports of the Auditor-General add context on how councils renew their roads.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Wellington's regime is a New Zealand council regime of mandatory performance measures with national oversight. Under the Non-Financial Performance Measures Rules 2013 set by the Secretary for Local Government, every council reports smooth travel exposure, which the Auditor-General describes as the share of vehicle travel on local roads below a defined roughness threshold, in the statement of service performance in its annual report. The Auditor-General audits those statements each year. The council's long-term plan is where its targets would be set. Stats NZ collects each council's finances by activity, roading among them, and Figure.NZ republishes them as charts.

This version holds none of the council's own documents. Its annual reports for 2021/22 to 2023/24, its long-term plan, its road maintenance pages and a 2020 road network report hosted on a national transport projects site were all refused, because the sites returned an error when asked for their robots.txt files.

## What the pavement survey measures

No condition figure for Wellington's roads was retrieved. The smooth travel exposure results and targets in the council's annual reports and long-term plan are the measures a later version should read. The Auditor-General's 2023 insights report says a few councils received qualified audit opinions on that measure for 2022/23, for problems with traffic data or outdated roughness surveys, and Wellington City Council was not among them. Its qualified opinions that year concerned greenhouse gas reporting and complaint counts for water services.

## What residents reported

No count of residents' reports about potholes or road faults was retrieved. The council's annual report is the likely place for any such figure, but it could not be fetched. Any count of reports would show how much residents report, not the state of the roads.

## Spending and repair performance

Stats NZ gives Wellington City Council's total operating expenditure on roading as follows.

| Year ended June | Operating expenditure on roading |
|---|---|
| 2015 | 42,052 thousand New Zealand dollars[^1] |
| 2023 | 67,962 thousand New Zealand dollars[^3] |
| 2024 | 78,511 thousand New Zealand dollars[^4] |
| 2025 | 87,131 thousand New Zealand dollars[^2] |

These are operating costs, not capital renewal, and Stats NZ's roading activity also covers bridges, cycle lanes, verges and footpaths. They are in dollars of each year, not adjusted for inflation. Stats NZ notes that two councils' figures for the June 2024 year were imputed from their annual plans, without saying which.

The Auditor-General's 2014 report on water and roads quotes the council's own estimate that its assets were decaying at about 2 million New Zealand dollars per week[^5]. That estimate covers all of the council's assets, not roads alone, and comes with no method. Nationally, the Auditor-General's 2023 report says councils' renewals of roading infrastructure were 69 percent of depreciation (all New Zealand councils)[^6] in 2022/23, and attributes the fall from earlier years to councils revising their depreciation estimates rather than to lower renewal spending. That ratio covers all councils and is not Wellington's own.

No repair time target, measured repair time or count of potholes repaired was retrieved.

## What could not be found

- **The council's annual reports.** The 2021/22, 2022/23 and 2023/24 annual reports, which should carry smooth travel exposure and any other road measures the council reports, were refused at fetch.
- **The long-term plan.** Its targets for the road measures and its road renewal budgets were refused at fetch.
- **Road maintenance pages.** The council's pages on road maintenance and resurfacing were refused at fetch.
- **A national road network report.** A 2020 report on Wellington's road network, hosted on a transport projects site whose publisher was not confirmed, was refused at fetch.
- **Capital spending on roads.** Only operating expenditure was archived; capital renewal by year was not.
- **Residents' reports and repair times.** No request count or response time was retrieved. A request count would not measure the roads in any case.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [6c7dade](https://github.com/patwater/pothole-portolan-worker/tree/6c7dade20e7b6fac7f2f9c86bdcd21917510673a) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/cities/wellington/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/cities/wellington/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/scripts/extract_wellington.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/scripts/assess_wellington.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_wellington.py` and `python3 -I scripts/assess_wellington.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Annual Report 2023/24, Volume 1. <https://wellington.govt.nz/-/media/your-council/plans-policies-and-bylaws/plans-and-policies/annualreport/2023-24/annual-report-2023-24-volume-1.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Annual Report 2022/23, Volume 1. <https://wellington.govt.nz:443/-/media/your-council/plans-policies-and-bylaws/plans-and-policies/annualreport/2022-23/annual-report-2022-23-volume-1.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Annual Report 2021/22, Volume 1. <https://wellington.govt.nz:443/-/media/your-council/plans-policies-and-bylaws/plans-and-policies/annualreport/2021-22/annual-report-2021-2022-volume-1.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Long-term Plan 2024-34. <https://wellington.govt.nz/your-council/plans-policies-and-bylaws/plans-and-reports/long-term-plan/long-term-plan-2024-34>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Road maintenance. <https://wellington.govt.nz/parking-roads-and-transport/roads/road-works/road-maintenance>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Why we resurface roads. <https://wellington.govt.nz/parking-roads-and-transport/roads/road-works/road-maintenance/why-we-resurface-roads>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Wellington CC final combined report 2020. <https://www.transportprojects.org.nz/assets/Modules/DocumentGrid/Wellington-CC-FINAL-combined-report-2020.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Insights into local government 2023. <https://oag.parliament.nz/2024/local-govt/docs/insights-into-local-government-2023.pdf>, retrieved 2026-12-28, archived copy [sources/0ede905e3bbe8d57987604ef679100c55fe8da55b770890f64b47563b9ba5539.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/sources/0ede905e3bbe8d57987604ef679100c55fe8da55b770890f64b47563b9ba5539.pdf).
- Water and roads: Funding and management challenges. <https://www.oag.parliament.nz/2014/assets/docs/water-and-roads.pdf>, retrieved 2026-12-28, archived copy [sources/3e0cee176b354436b262dbefa4102bc2c54e6655f407232c3b94e637cf23b99f.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/sources/3e0cee176b354436b262dbefa4102bc2c54e6655f407232c3b94e637cf23b99f.pdf).
- Income and expenditure on roading by Wellington City Council. <https://figure.nz/chart/WltFQOK08buwxX0v-CFo6wyL828n8nwMt>, retrieved 2026-12-28, archived copy [sources/99d7f7b0ac3911377efcd29686cf02514630e8352e47ddd8a96b93ff6751b94c.html](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/sources/99d7f7b0ac3911377efcd29686cf02514630e8352e47ddd8a96b93ff6751b94c.html).
## Version history

Version 1: first draft, queued for review.

[^1]: Wellington City Council's total operating expenditure on roading was 42,052 thousand New Zealand dollars in the year ended June 2015, in Stats NZ's local authority financial statistics as charted by Figure.NZ. Source: <https://figure.nz/chart/WltFQOK08buwxX0v-CFo6wyL828n8nwMt>, retrieved 2026-12-28. Archived copy: [sources/99d7f7b0ac3911377efcd29686cf02514630e8352e47ddd8a96b93ff6751b94c.html](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/sources/99d7f7b0ac3911377efcd29686cf02514630e8352e47ddd8a96b93ff6751b94c.html). Method: Read from the data table of the Figure.NZ chart: '2015 Total operating expenditure 42,052' (NZD thousands); the chart's embedded data gives the same value. Caveats: Stats NZ's figures, compiled from the council's census return and annual report, as republished by Figure.NZ, not read from the council's own accounts. Operating expenditure only, not capital renewal. Stats NZ's roading activity also covers bridges, cycle lanes, verges and footpaths, and the figures are in dollars of each year, not adjusted for inflation.

[^2]: Wellington City Council's total operating expenditure on roading was 87,131 thousand New Zealand dollars in the year ended June 2025, in Stats NZ's local authority financial statistics as charted by Figure.NZ. Source: <https://figure.nz/chart/WltFQOK08buwxX0v-CFo6wyL828n8nwMt>, retrieved 2026-12-28. Archived copy: [sources/99d7f7b0ac3911377efcd29686cf02514630e8352e47ddd8a96b93ff6751b94c.html](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/sources/99d7f7b0ac3911377efcd29686cf02514630e8352e47ddd8a96b93ff6751b94c.html). Method: Read from the data table of the Figure.NZ chart: '2025 Total operating expenditure 87,131' (NZD thousands); the chart's embedded data gives the same value. Caveats: same as note [^1].

[^3]: Wellington City Council's total operating expenditure on roading was 67,962 thousand New Zealand dollars in the year ended June 2023, in Stats NZ's local authority financial statistics as charted by Figure.NZ. Source: <https://figure.nz/chart/WltFQOK08buwxX0v-CFo6wyL828n8nwMt>, retrieved 2026-12-28. Archived copy: [sources/99d7f7b0ac3911377efcd29686cf02514630e8352e47ddd8a96b93ff6751b94c.html](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/sources/99d7f7b0ac3911377efcd29686cf02514630e8352e47ddd8a96b93ff6751b94c.html). Method: Read from the data table of the Figure.NZ chart: '2023 Total operating expenditure 67,962' (NZD thousands); the chart's embedded data gives the same value. Caveats: same as note [^1].

[^4]: Wellington City Council's total operating expenditure on roading was 78,511 thousand New Zealand dollars in the year ended June 2024, in Stats NZ's local authority financial statistics as charted by Figure.NZ. Source: <https://figure.nz/chart/WltFQOK08buwxX0v-CFo6wyL828n8nwMt>, retrieved 2026-12-28. Archived copy: [sources/99d7f7b0ac3911377efcd29686cf02514630e8352e47ddd8a96b93ff6751b94c.html](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/sources/99d7f7b0ac3911377efcd29686cf02514630e8352e47ddd8a96b93ff6751b94c.html). Method: Read from the data table of the Figure.NZ chart: '2024 Total operating expenditure 78,511' (NZD thousands); the chart's embedded data gives the same value. Caveats: Stats NZ's figures, compiled from the council's census return and annual report, as republished by Figure.NZ, not read from the council's own accounts. Operating expenditure only, not capital renewal. Stats NZ's roading activity also covers bridges, cycle lanes, verges and footpaths, and the figures are in dollars of each year, not adjusted for inflation. Stats NZ notes that two councils' figures for the June 2024 year were imputed from their annual plans; the page does not say which.

[^5]: Wellington City Council estimated that its assets were decaying at a rate of 2 million New Zealand dollars each week, in a case study in the Auditor-General's 2014 report on water and roads. Source: <https://www.oag.parliament.nz/2014/assets/docs/water-and-roads.pdf>, retrieved 2026-12-28. Archived copy: [sources/3e0cee176b354436b262dbefa4102bc2c54e6655f407232c3b94e637cf23b99f.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/sources/3e0cee176b354436b262dbefa4102bc2c54e6655f407232c3b94e637cf23b99f.pdf). Method: Read from case study 8 of the report: 'Wellington City Council estimates that its assets are decaying at a rate of $... million each week'. Caveats: The council's own round estimate for all of its assets, not roads alone, quoted by the Auditor-General without a method. More than ten years old.

[^6]: Across New Zealand's councils, renewals of roading infrastructure were 69 percent of depreciation in 2022/23, down from a peak of 92 percent in 2017/18, according to the Auditor-General. Source: <https://oag.parliament.nz/2024/local-govt/docs/insights-into-local-government-2023.pdf>, retrieved 2026-12-28. Archived copy: [sources/0ede905e3bbe8d57987604ef679100c55fe8da55b770890f64b47563b9ba5539.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6c7dade20e7b6fac7f2f9c86bdcd21917510673a/sources/0ede905e3bbe8d57987604ef679100c55fe8da55b770890f64b47563b9ba5539.pdf). Method: Read from paragraph 4.40 of the Auditor-General's Insights into local government: 2023. Caveats: A national figure for all councils, not for Wellington City Council. The Auditor-General attributes the fall in 2022/23 to councils revising their depreciation estimates rather than to lower renewal spending.

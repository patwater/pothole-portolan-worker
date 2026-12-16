---
slug: austin
city: Austin
version: 1
drafted: 2026-12-13
ledger: claims.yaml
---
# Austin: potholes and pavement condition

## Summary

Austin grades its streets from A (excellent) to F (failed) and reports the share graded satisfactory against a goal. The fiscal year 2025 grades put 70.2 per cent of lane miles graded A to C[^1], short of the city's goal, with 907 lane miles graded F[^2]. Arterials fared worst of the three road classes. No count of residents' pothole reports and no repair times could be fetched.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Austin publishes street condition as a city performance measure and in its open data portal, and its Transportation and Public Works department presented a Right of Way Asset Management Plan to council in January 2026. That presentation is the source for every condition figure here. The open data portal lists yearly aggregated condition tables and a draft table by council district, but the pages fetched describe those tables without holding their values, and the segment-level condition layer is closed to automated fetching by the site's robots.txt. The catalog entries for the city's strategic measure of street grades answered "not found" when fetched, and so did the entry for residents' service requests to the department. Such request counts would not measure the streets in any case; they show how often residents report.

## What the pavement survey measures

The department grades each street on a letter scale: A excellent, B good, C fair, D poor and F failed. Grades A to C count as satisfactory and D and F as unsatisfactory. The presentation does not describe the survey; the city's open data description of its condition tables says a contract vendor surveys a third to a half of the city each year and that each year's figure combines the three most recent surveys. The share of the network surveyed in any one year is not stated.

| Measure, fiscal year 2025 | Figure |
|---|---|
| Lane miles graded satisfactory (A to C) | 70.2 per cent of lane miles graded A to C[^1] |
| Lane miles graded F | 907 lane miles graded F[^2] |
| Arterials graded satisfactory | 58 per cent of arterials graded satisfactory[^3] |
| City goal | 80 per cent of streets fair or better (goal)[^4] |

The satisfactory share was recomputed from the lane miles in each grade and matches the figure on the slide. The same slide gives the shares for collectors and residential streets, which are higher than for arterials; it does not say whether the class shares are of lane miles or of segments, so that figure is provisional. The grade is the city's own scale and is not converted to any other index.

## What residents reported

No count of residents' pothole reports could be fetched. The department's service request dataset entry and its "report a pothole" page both answered "not found", so this dossier says nothing about how many potholes Austin residents report.

## Spending and repair performance

For fiscal year 2026 the department planned 885 lane miles planned[^5] of street maintenance, nearly all of it surface treatments (crack seal, fog seal and seal coat), with the rest overlay. That is a plan, not work done. The presentation also gives an average cost per lane mile for each treatment, from crack seal at the low end to full reconstruction at the high end; those are unit costs rather than spending and are not used as a budget figure.

## What could not be found

- **Residents' reports.** No count of pothole service requests was fetched.
- **Repair times.** No figure for how quickly potholes are repaired was found.
- **Street maintenance spending.** No budget or expenditure total for street maintenance was found in the sources fetched.
- **A series over time.** Only one fiscal year of street grades is available from the fetched sources; the open data portal's yearly aggregated tables were described but not fetched.
- **Survey method in the city's own report.** The presentation does not describe how the grades are assigned.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [39d973e](https://github.com/patwater/pothole-portolan-worker/tree/39d973e3dac11876280eea5394447bcd21cb42b3) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/cities/austin/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/cities/austin/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/scripts/extract_austin.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/scripts/assess_austin.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_austin.py` and `python3 -I scripts/assess_austin.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Strategic measure, street segment condition data aggregated (dataset). <https://data.amerigeoss.org/dataset/strategic-measure-street-segment-condition-data-aggregated>, retrieved 2026-12-13, archived copy [sources/c1387258d21a40edcf3eba5bb3a67f490f5143b23c0d7c8370aa15d7ef154a25.html](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/sources/c1387258d21a40edcf3eba5bb3a67f490f5143b23c0d7c8370aa15d7ef154a25.html).
- M.E.8 percentage of street network lane miles in fair to excellent condition (dataset). <https://catalog.data.gov/dataset/m-e-8-percentage-of-street-network-lane-miles-in-fair-to-excellent-condition>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- M.E.8 number and percentage of lane miles in fair to excellent condition (dataset). <https://catalog.data.gov/dataset/m-e-8-number-and-percentage-of-street-network-lane-miles-in-fair-to-excellent-condition>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Street conditions by council district, draft (dataset). <https://catalog.data.gov/dataset/street-conditions-by-council-district-draft>, retrieved 2026-12-13, archived copy [sources/7ba9161d0faad2781f5a251729adb0932b558a23e2aee351fa485d1e6014edc8.html](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/sources/7ba9161d0faad2781f5a251729adb0932b558a23e2aee351fa485d1e6014edc8.html).
- Street condition scores feature service. <https://services.arcgis.com/0L95CJ0VTaxqcmED/ArcGIS/rest/services/TRANSPORTATION_pw_street_condition_scores/FeatureServer>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- 311 service requests, Austin Transportation and Public Works (dataset). <https://catalog.data.gov/dataset/311-service-requests-austin-transportation-and-public-works-64c42>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Street preventative maintenance. <https://austintexas.gov/page/street-preventative-maintenance>, retrieved 2026-12-13, archived copy [sources/143235cd6da7b1349175cbed5087c50ee19c0ea6d6864dc5868b5a7dc836c35f.html](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/sources/143235cd6da7b1349175cbed5087c50ee19c0ea6d6864dc5868b5a7dc836c35f.html).
- Council document 465119. <https://services.austintexas.gov/edims/document.cfm?id=465119>, retrieved 2026-12-13, archived copy [sources/ffb2a78b864e04bd7ff11c9f4e73c07983d9c0624593afeed73f5bcdeee65d05.pdf](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/sources/ffb2a78b864e04bd7ff11c9f4e73c07983d9c0624593afeed73f5bcdeee65d05.pdf).
- Where can I report a pothole or other street maintenance issue. <https://www.austintexas.gov/faq/where-can-i-report-pothole-or-other-street-maintenance-issue>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
## Version history

Version 1: first draft, queued for review.

[^1]: 70.2 per cent of Austin's street lane miles were graded satisfactory (A to C) in FY25, against a goal of 80 per cent, according to the city's January 2026 asset management plan. Source: <https://services.austintexas.gov/edims/document.cfm?id=465119>, retrieved 2026-12-13. Archived copy: [sources/ffb2a78b864e04bd7ff11c9f4e73c07983d9c0624593afeed73f5bcdeee65d05.pdf](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/sources/ffb2a78b864e04bd7ff11c9f4e73c07983d9c0624593afeed73f5bcdeee65d05.pdf). Method: Read from the Streets Condition slide of the RAMP presentation; recomputed from the lane miles by grade, which give the same share. Caveats: The grade table covers 7,952 lane miles; the same presentation gives the network as 7,979 lane miles. City-maintained streets only; state highways are not included.

[^2]: 907 lane miles of Austin's streets were graded F (failed) and 1,464 D (poor) in FY25, according to the city's January 2026 asset management plan. Source: <https://services.austintexas.gov/edims/document.cfm?id=465119>, retrieved 2026-12-13. Archived copy: [sources/ffb2a78b864e04bd7ff11c9f4e73c07983d9c0624593afeed73f5bcdeee65d05.pdf](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/sources/ffb2a78b864e04bd7ff11c9f4e73c07983d9c0624593afeed73f5bcdeee65d05.pdf). Method: Read from the lane-miles column of the Streets Condition slide of the RAMP presentation. Caveats: The grade table covers 7,952 lane miles; the same presentation gives the network as 7,979 lane miles. City-maintained streets only; state highways are not included. Together D and F make up 29.8 per cent of graded lane miles.

[^3]: 58 per cent of Austin's arterial streets were graded satisfactory in FY25, against 70 per cent of collectors and 74 per cent of residential streets, according to the city's January 2026 asset management plan. Source: <https://services.austintexas.gov/edims/document.cfm?id=465119>, retrieved 2026-12-13. Archived copy: [sources/ffb2a78b864e04bd7ff11c9f4e73c07983d9c0624593afeed73f5bcdeee65d05.pdf](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/sources/ffb2a78b864e04bd7ff11c9f4e73c07983d9c0624593afeed73f5bcdeee65d05.pdf). Method: Read from the Condition by Functional Class panel of the Streets Condition slide. Caveats: The slide does not say whether the shares are of lane miles or of segments. The grade table covers 7,952 lane miles; the same presentation gives the network as 7,979 lane miles. City-maintained streets only; state highways are not included.

[^4]: Austin's goal is to keep at least 80 per cent of its streets in fair or better condition, according to the city's street maintenance program page. Source: <https://austintexas.gov/page/street-preventative-maintenance>, retrieved 2026-12-13. Archived copy: [sources/143235cd6da7b1349175cbed5087c50ee19c0ea6d6864dc5868b5a7dc836c35f.html](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/sources/143235cd6da7b1349175cbed5087c50ee19c0ea6d6864dc5868b5a7dc836c35f.html). Method: Read from the street maintenance program page; the RAMP presentation gives the same goal. Caveats: A goal, not a measurement.

[^5]: Austin planned 885 lane miles of street maintenance for FY26, mostly crack seal, fog seal and seal coat, according to the city's January 2026 asset management plan. Source: <https://services.austintexas.gov/edims/document.cfm?id=465119>, retrieved 2026-12-13. Archived copy: [sources/ffb2a78b864e04bd7ff11c9f4e73c07983d9c0624593afeed73f5bcdeee65d05.pdf](https://github.com/patwater/pothole-portolan-worker/blob/39d973e3dac11876280eea5394447bcd21cb42b3/sources/ffb2a78b864e04bd7ff11c9f4e73c07983d9c0624593afeed73f5bcdeee65d05.pdf). Method: Read from the Planned FY26 Maintenance list on the Streets slide; the four treatments were checked to sum to the total. Caveats: A plan, not work done. Crack seal 200, fog seal 250, seal coat 275 and overlay 160 lane miles; the slide labels them miles and the overview lane miles.

---
slug: los-angeles
city: Los Angeles
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Los Angeles: potholes and pavement condition

## Summary

No measure of Los Angeles's pavement condition was archived for this first dossier, so it cannot say how good or bad the city's pavement is. What it can say comes from the Bureau of Street Services (StreetsLA) and the mayor's office, and it is about crew work after storms. During the winter storms of early 2024, StreetsLA made 13,287 individual pothole repairs[^1] in about five weeks. After the December 2025 holiday storm, the mayor's office put the potholes repaired by February 2026 at 10,000 potholes repaired (more than)[^2], and said that StreetsLA planned to repave at least 120 lane miles (goal)[^3] by the end of the year.

No count of pothole reports, no repair time and no spending figure was archived either. What could not be found is listed near the end, with where each figure is likely to be.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats.

## Data regime

Los Angeles has an open portal regime that this round did not reach. StreetsLA maintains the city's streets and publishes statistics and maps of its work on its own site. Residents report potholes through MyLA311, by phone, online or in the app, and the city publishes MyLA311 service requests as open data from 2016 on, though a count of requests does not measure street condition; an older dataset for 2013 and 2014 covers only how calls came in and how long callers waited. MyLA311 moved to a new platform in 2025, and requests made before the end of March that year were not carried over to it, so a series that spans the change has to join two systems. Search found a pavement condition index dataset and a 2020 map layer of index scores for the city, but the catalog entry archived for the dataset turned out to belong to San Francisco, and the other two condition sources could not be retrieved.

## What the pavement survey measures

No measure of Los Angeles's pavement condition was archived. A Pavement Condition Index dataset was the lead, but the catalog page archived under its name is San Francisco Public Works' dataset, and nothing is taken from it. A historical index dataset and a 2020 map layer of index scores could not be retrieved, and StreetsLA's page explaining how streets are rated returned "not found". When a Los Angeles figure is found, it will need the index's scale, the survey year, the share of streets surveyed and how segment scores were combined into a citywide figure, whether by length, area or count.

StreetsLA does state how often it means to resurface. On average it resurfaces select streets, the major arterials and corridors, every 15 to 20 years between resurfacings, on average[^4], and local streets, mostly residential, every 25 to 30 years between resurfacings, on average[^5]. Those are planning cycles, not measurements of the pavement. Between resurfacings it uses slurry seal on streets already in fair to good shape and large asphalt repairs, or patching, where a short stretch has failed.

## What residents reported

No count of pothole reports was archived. MyLA311 service request data is published from 2016 on, but no aggregate count was drawn from it in this round, and the platform change in 2025 means older and newer requests sit in different systems. The mayor's office urges residents to report potholes through 311, so any count will rise and fall with how many people use it as well as with the potholes themselves. A count will measure how much residents report, which depends on app adoption, trust in the city's response and who lives where. It will not measure the condition of the streets, and it must not be used to compare Los Angeles with other cities.

## Spending and repair performance

**Storm response, 2024.** StreetsLA's statistics page reports its pothole work during the winter storms from early February to mid-March 2024: 8,937 pothole service requests closed[^6], 13,287 individual pothole repairs[^1] and 169,220 square feet of pothole repair[^7]. Each closed request began as a resident's report, and one request can lead to several repairs, which is why repairs outnumber requests. These figures count crew work during one storm period; they are not an annual total.

**Storm response, 2025 to 2026.** In a release posted in late February 2026, the mayor's office put the potholes crews had repaired since the record-breaking holiday storm of the previous December at 10,000 potholes repaired (more than)[^2]. The figure is a rounded lower bound, and the release does not say how repairs were counted.

**Repaving.** The same release says StreetsLA plans to repave at least 120 lane miles (goal)[^3] of city streets by the end of 2026. That is a goal, not miles repaved, and no figure for miles actually repaved in any year was archived.

No spending figure for pothole repair or resurfacing, and no measure of how quickly potholes are repaired, was archived.

## What could not be found

- **Pavement condition.** No Los Angeles Pavement Condition Index figure was archived. The page archived as the city's index dataset is San Francisco's; the historical index dataset could not be reached after three tries; the 2020 map layer refused automated access; and StreetsLA's page on how streets are rated returned "not found".
- **Pothole report counts.** The MyLA311 service request dataset from 2016 on was not queried. An aggregate query on it would give yearly counts of pothole requests, which would not measure condition, only reporting.
- **Repair times.** No figure for how long StreetsLA takes to repair a reported pothole was found.
- **Miles repaved.** StreetsLA's series of miles paved each year was not archived. A March 2026 news analysis reports that paving has fallen sharply over the past decade, which makes this the most important missing series; the analysis is journalism and is used here only as a lead to the city's own data.
- **Spending and audits.** No budget, spending or City Controller audit figure on street resurfacing or pothole repair was archived.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [b71cff2](https://github.com/patwater/pothole-portolan-worker/tree/b71cff211450c496aa072233a205933b8caf56d0) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/cities/los-angeles/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/cities/los-angeles/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/scripts/extract_los_angeles.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/scripts/assess_los_angeles.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_los_angeles.py` and `python3 -I scripts/assess_los_angeles.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Streets data, Pavement Condition Index (PCI) scores (dataset). <https://catalog.data.gov/dataset/streets-data-pavement-condition-index-pci-scores>, retrieved 2026-12-13, archived copy [sources/e3c705bd3a1cc626f38b032d335b99b78c38614ad8d88d2f8d11a5156450f650.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/e3c705bd3a1cc626f38b032d335b99b78c38614ad8d88d2f8d11a5156450f650.html).
- Streets data, historical PCI scores (dataset). <https://catalog-old.data.gov/dataset/streets-data-historical-pavement-condition-index-pci-scores>, not retrieved (attempted 2026-12-17); see the section on what could not be found.
- PCI October 2020 feature service. <https://services1.arcgis.com/PTh9WC0Sf2WS7AAq/ArcGIS/rest/services/PCI_Oct_2020/FeatureServer/layers>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- StreetsLA current statistics and data. <https://streets.lacity.gov/resources/current-statistics-and-data>, retrieved 2026-12-13, archived copy [sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html).
- How streets are rated. <https://streetsla.lacity.org/node/33>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- 311 call center service request data, archived 2013 to 2014. <https://catalog.data.gov/dataset/311-call-center-service-request-data-archived-2013-2014>, retrieved 2026-12-13, archived copy [sources/12c665a45c421004738cf09fc0f2809fb7aad60459a8ba9bab04cb91a18e075b.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/12c665a45c421004738cf09fc0f2809fb7aad60459a8ba9bab04cb91a18e075b.html).
- MyLA311 frequently asked questions. <https://lacity.gov/myla311/myla311-frequently-asked-questions>, retrieved 2026-12-13, archived copy [sources/e2b680a90e8e79694f0f92f433d500eb3a823ab24519316a0b75a7dae7122822.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/e2b680a90e8e79694f0f92f433d500eb3a823ab24519316a0b75a7dae7122822.html).
- Mayor Bass announces a surge of resources to fill potholes. <https://mayor.lacity.gov/news/city-crews-work-mayor-bass-announces-surge-resources-fill-potholes-citywide>, retrieved 2026-12-13, archived copy [sources/3e563cf5d9e8681808b44b1c224ce10b6456332c8a5ef0c2e43b1372cea44ecd.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/3e563cf5d9e8681808b44b1c224ce10b6456332c8a5ef0c2e43b1372cea44ecd.html).
- L.A.'s pothole problem is getting worse (Crosstown, March 2026). <https://xtown.la/2026/03/19/l-a-s-pothole-problem-is-getting-worse-the-city-isnt-equipped-to-fill-them/>, retrieved 2026-12-13, archived copy [sources/04fe93564e9e8ff9a586a77a71b0babc81f518f43f6ca1108a60f7d978db1ce1.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/04fe93564e9e8ff9a586a77a71b0babc81f518f43f6ca1108a60f7d978db1ce1.html).
## Version history

Version 1: first draft, queued for review.

[^1]: StreetsLA reports 13,287 individual pothole repairs during its winter storm response from February 4 to March 12, 2024. Source: <https://streets.lacity.gov/resources/current-statistics-and-data>, retrieved 2026-12-13. Archived copy: [sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html). Method: Read from the Winter Storm Emergency Response Statistics table (2/4/24 through 3/12/24) on StreetsLA's Current Statistics and Data page, potholes row; the page's mobile view of the table gives the same figures. Caveats: Emergency response figures for one winter storm period, not a year. StreetsLA does not say how a repair relates to a service request (one request can lead to several repairs). Counts of crew work, not a measure of pavement condition.

[^2]: The mayor's office said on February 21, 2026 that city crews had repaired more than 10,000 potholes since the December holiday storm. Source: <https://mayor.lacity.gov/news/city-crews-work-mayor-bass-announces-surge-resources-fill-potholes-citywide>, retrieved 2026-12-13. Archived copy: [sources/3e563cf5d9e8681808b44b1c224ce10b6456332c8a5ef0c2e43b1372cea44ecd.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/3e563cf5d9e8681808b44b1c224ce10b6456332c8a5ef0c2e43b1372cea44ecd.html). Method: Read from the mayor's release 'City Crews At Work: Mayor Bass Announces Surge in Resources to Fill Potholes Citywide', posted 02/21/2026. Caveats: A rounded lower bound in a press release; the release does not give an exact count or say how repairs are counted. The storm is dated only as 'this past December'.

[^3]: The mayor's office said in February 2026 that StreetsLA plans to repave at least 120 lane miles of city streets by the end of 2026. Source: <https://mayor.lacity.gov/news/city-crews-work-mayor-bass-announces-surge-resources-fill-potholes-citywide>, retrieved 2026-12-13. Archived copy: [sources/3e563cf5d9e8681808b44b1c224ce10b6456332c8a5ef0c2e43b1372cea44ecd.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/3e563cf5d9e8681808b44b1c224ce10b6456332c8a5ef0c2e43b1372cea44ecd.html). Method: Read from the mayor's release of 02/21/2026, which writes the figure as 'at least 120+ lane miles'. Caveats: A stated plan, not miles repaved. The release gives no baseline and does not say whether lane miles of partial-width paving count.

[^4]: StreetsLA says it resurfaces select streets (major arterial streets and corridors) on average every 15 to 20 years. Source: <https://streets.lacity.gov/resources/current-statistics-and-data>, retrieved 2026-12-13. Archived copy: [sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html). Method: Read from the Pavement Preservation section of StreetsLA's Current Statistics and Data page. Caveats: An average cycle as StreetsLA states it, not a measured interval and not a measure of condition. The page does not say over what years the average holds.

[^5]: StreetsLA says it resurfaces local streets (typically residential streets) on average every 25 to 30 years. Source: <https://streets.lacity.gov/resources/current-statistics-and-data>, retrieved 2026-12-13. Archived copy: [sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html). Method: same as note [^4]. Caveats: same as note [^4].

[^6]: StreetsLA reports closing 8,937 pothole service requests during its winter storm response from February 4 to March 12, 2024. Source: <https://streets.lacity.gov/resources/current-statistics-and-data>, retrieved 2026-12-13. Archived copy: [sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html). Method: same as note [^1]. Caveats: Emergency response figures for one winter storm period, not a year. StreetsLA does not say how a repair relates to a service request (one request can lead to several repairs). Counts of crew work, not a measure of pavement condition. Requests closed count work done on residents' reports; they are not a count of reports made.

[^7]: StreetsLA reports repairing 169,220 square feet of potholes during its winter storm response from February 4 to March 12, 2024. Source: <https://streets.lacity.gov/resources/current-statistics-and-data>, retrieved 2026-12-13. Archived copy: [sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html](https://github.com/patwater/pothole-portolan-worker/blob/b71cff211450c496aa072233a205933b8caf56d0/sources/3c89a519f054a26afaa3eeacb28e0890eee003ee5fbbdee73386ccf7465ef3c1.html). Method: same as note [^1]. Caveats: same as note [^1].

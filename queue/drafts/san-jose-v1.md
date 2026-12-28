---
slug: san-jose
city: San Jose
version: 1
drafted: 2026-12-28
ledger: claims.yaml
---
# San Jose: potholes and pavement condition

## Summary

San Jose's streets are scored on the Pavement Condition Index used across the Bay Area, and the county transportation authority's 2025 monitoring report gives the city an annual network score of 74 PCI points[^1] in 2024. None of the city's own pavement, budget or backlog documents could be archived, because the city's website refused the fetcher, so the spending, backlog and pothole repair figures here come from two 2021 local news articles that restate city figures. No count of pothole requests and no repair time target or measured repair time were found.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

San Jose's Department of Transportation maintains the city's streets. Bay Area cities report pavement condition through the Metropolitan Transportation Commission's StreetSaver system, and the Santa Clara Valley Transportation Authority, the county's congestion management agency, republishes each county jurisdiction's score in its monitoring report, drawing on the commission's data and staff. The commission's Vital Signs page gives the regional picture, but its city figures sit in charts drawn by scripts and could not be read from the archived page.

The city runs an open data portal. Its pavement index dataset page says the city assesses all city streets every few years with a contracted electronic assessment vehicle and estimates the index by an algorithm in the years between; the dataset itself is a map layer of street segments and was not fetched. A paving projects archive is published the same way. A 311 service request dataset holds one file per year of requests of every type.

Every page on the city's main website, and most of the commission's pages, answered the fetcher's robots.txt request with a refusal, so no city report, council memo, audit or budget document was archived. Where the city's figures appear here, they come from San Jose Spotlight, a local nonprofit newsroom, in articles from April and June 2021.

## What the pavement survey measures

The county report defines the Pavement Condition Index as a score from zero to a hundred based on the number and severity of distresses seen in a visual inspection, where zero is failed and a hundred is new. Its Table 1 gives San Jose's annual network score as 73 PCI points[^2] in 2023 and 74 PCI points[^1] in 2024. The report does not say what share of the network was inspected in either year, and it does not explain how a single year's score is formed for streets not inspected that year, though the city's dataset page says the off years are estimated.

| Measure | Figure |
|---|---|
| San Jose annual network PCI, 2024 | 74 PCI points[^1] |
| San Jose annual network PCI, 2023 | 73 PCI points[^2] |
| Bay Area average PCI, 2024 (three-year moving average) | 67 PCI points[^3] |
| Regional PCI goal for local roadways | 75 PCI points (regional goal)[^4] |

The regional average is a three-year moving average computed by the commission, so it is regional context and is not set against the city's annual score as a comparison. The regional goal applies to the Bay Area as a whole; the report does not say who set it or when.

In June 2021 San Jose Spotlight reported that city data gave an average index of 67 PCI points[^5] and that the city aimed to lift that average to a goal of 70 PCI points (city goal)[^6]. The article does not say which survey year or which kind of average that figure is, so it is not read together with the county report's annual scores as a trend.

## What residents reported

Residents report potholes through San Jose 311, by app, website or phone. For 2025 the open data portal lists 341,441 rows in the 311 service request file (all request types)[^7]. The page does not say how many of those concern potholes, and the files were not fetched, since they are record-level data; a pothole count would need an aggregate query that the project has not yet set up for this portal. A count of requests shows how much residents report, which depends on app adoption, habit and trust, and it does not measure the streets.

## Spending and repair performance

None of these figures comes from a city document; each is a 2021 news report of a city figure, and all are provisional.

| Measure | Figure |
|---|---|
| Pavement maintenance budget, 2021 financial year | 120.3 million USD[^8] |
| Pavement maintenance budget, 2012 financial year | 19.3 million USD[^9] |
| Deferred pavement maintenance backlog, 2021 | 526 million USD (deferred pavement maintenance)[^10] |
| Potholes filled in 2020, by a spokesperson's estimate | 8,000 potholes filled (estimate)[^11] |
| Three-year paving plan begun in the winter of 2020 to 2021 | 686 miles of streets planned for repaving[^12] |
| Paving planned for 2021 | 216 miles of streets planned for repaving[^13] |

The budget figures are budgets, not audited spending, and the article says the largest rise came when county sales tax funds began to flow in the 2020 financial year. The backlog figure is the pavement share of the city's estimate of deferred infrastructure maintenance, a measure of work not yet done rather than money spent. The pothole figure is a rounded estimate given by the department's spokesperson; it counts repairs, not the state of the streets. The paving plans are plans, not miles delivered, and the two articles disagree: the June article gives a smaller figure for the streets the city planned to pave over the next three years, and neither explains the difference.

No repair time target for potholes and no measured repair time was found.

## What could not be found

- **The city's own documents.** Every page on the city's main website, including the pavement page, city documents and news releases, was refused by its robots.txt answer, so no city pavement report, budget, audit or backlog report was archived.
- **The commission's city tables.** The Metropolitan Transportation Commission's index page, its jurisdiction tables for 2021 and 2022 data and its latest release were refused in the same way, and Vital Signs gives its city figures only in script-drawn charts.
- **Pothole requests.** The 311 files on the open data portal are record-level and were not fetched; no count of pothole requests was found. Such a count would not measure the streets.
- **Repair times.** No pothole repair target and no measured time to repair was found.
- **Survey coverage.** No source states the share of the network inspected in a given year.
- **Current spending and output.** No budget, spending or paving figure later than 2021 was found; the statewide needs assessment page archived is a landing page with no figures.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [55eb2ed](https://github.com/patwater/pothole-portolan-worker/tree/55eb2edb2b6a3573eaf24dae90184abe04bfa450) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/cities/san-jose/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/cities/san-jose/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/scripts/extract_san_jose.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/scripts/assess_san_jose.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_san_jose.py` and `python3 -I scripts/assess_san_jose.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Pavement. <https://www.sanjoseca.gov/your-government/departments-offices/transportation/streets/pavement>, not retrieved (attempted 2026-12-24); see the section on what could not be found.
- City document 108034 (title not shown in search). <https://sanjoseca.gov/home/showpublisheddocument/108034/638384974271870000>, not retrieved (attempted 2026-12-24); see the section on what could not be found.
- City news item 6452. <https://www.sanjoseca.gov/Home/Components/News/News/6452/4765>, not retrieved (attempted 2026-12-24); see the section on what could not be found.
- Pavement Condition Index (PCI). <https://mtc.ca.gov/operations/programs-projects/streets-roads-arterials/pavement-condition-index>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- PCI table, 2022 data. <https://es.mtc.ca.gov/sites/default/files/documents/2023-11/PCI_table-2022_data.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- PCI table, 2021 data. <https://zh-tw.mtc.ca.gov/sites/default/files/documents/2022-11/PCI_table-2021_data.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Bay Area pavement earns mid marks as condition of county roads, city streets stagnates. <https://mtc.ca.gov/news/bay-area-pavement-earns-mid-marks-condition-county-roads-city-streets-stagnates>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Vital Signs, street pavement condition. <https://vitalsigns.mtc.ca.gov/indicators/street-pavement-condition>, retrieved 2026-12-28, archived copy [sources/08f318cd33cd45ec4043fced0ca4eca9811eb4662f2ae0bddbbf4712db01273a.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/08f318cd33cd45ec4043fced0ca4eca9811eb4662f2ae0bddbbf4712db01273a.html).
- 2025 Transportation System Monitoring Program, street pavement. <https://www.vta.org/programs/congestion-management-agency/2025-tsmp/street-pavement>, retrieved 2026-12-28, archived copy [sources/99276e6590c43ae7e337b82839b3c46c2260863e518931a5654d30a8d7385733.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/99276e6590c43ae7e337b82839b3c46c2260863e518931a5654d30a8d7385733.html).
- Pavement Conditions Index (dataset page). <https://data.sanjoseca.gov/dataset/pavement-conditions-index>, retrieved 2026-12-28, archived copy [sources/97af70affeb9651f41a34f507a54bfcd2c8dc7bf22a7902a833bdb88aa7b717c.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/97af70affeb9651f41a34f507a54bfcd2c8dc7bf22a7902a833bdb88aa7b717c.html).
- 311 Service Request Data (dataset page). <https://data.sanjoseca.gov/dataset/311-service-request-data>, retrieved 2026-12-28, archived copy [sources/502e3eb439e100839a5b74f43f1923e7c3ac50139ec34b7e053161414062d9aa.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/502e3eb439e100839a5b74f43f1923e7c3ac50139ec34b7e053161414062d9aa.html).
- Paving Projects Archive (dataset page). <https://data.sanjoseca.gov/dataset/paving-projects-archive>, retrieved 2026-12-28, archived copy [sources/1408c30e96617d9c3c3cfadae8a7658d03cdd8d20a967272a6749c644db02b40.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/1408c30e96617d9c3c3cfadae8a7658d03cdd8d20a967272a6749c644db02b40.html).
- Local Streets and Roads Needs Assessment. <https://www.counties.org/ongoing-issue/local-streets-and-roads-needs-assessment/>, retrieved 2026-12-28, archived copy [sources/41b8bffdc6d83901198bb37c3247cc668b601c759ce6ac8a402740050a196ac1.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/41b8bffdc6d83901198bb37c3247cc668b601c759ce6ac8a402740050a196ac1.html).
- Where are the worst roads in San Jose?. <https://sanjosespotlight.com/where-are-the-worst-roads-in-san-jose/>, retrieved 2026-12-28, archived copy [sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html).
- San Jose's maintenance backlog growing despite major efforts. <https://sanjosespotlight.com/san-joses-maintenance-backlog-growing-despite-major-efforts/>, retrieved 2026-12-28, archived copy [sources/892ce2a2164981be1a7e5f764c040d35e1a1c1c983bdb263130fa7fbfedb7ed0.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/892ce2a2164981be1a7e5f764c040d35e1a1c1c983bdb263130fa7fbfedb7ed0.html).
## Version history

Version 1: first draft, queued for review.

[^1]: San Jose's annual network Pavement Condition Index was 74 in 2024, according to the Santa Clara Valley Transportation Authority's 2025 monitoring report. Source: <https://www.vta.org/programs/congestion-management-agency/2025-tsmp/street-pavement>, retrieved 2026-12-28. Archived copy: [sources/99276e6590c43ae7e337b82839b3c46c2260863e518931a5654d30a8d7385733.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/99276e6590c43ae7e337b82839b3c46c2260863e518931a5654d30a8d7385733.html). Method: Read from San Jose's row of Table 1 (annual network PCI for 2023 and 2024 and the change); 74 minus 73 reproduces the change column of 1. Caveats: Compiled by the county congestion management agency from MTC data and MTC staff, not published by the city in the sources fetched. The column is labelled annual, unlike MTC's three-year moving average, and the report does not say how a single year's score is formed for streets not surveyed that year. The report's text on the table counts decreases for 2022 to 2023 while the table shows 2023 to 2024.

[^2]: San Jose's annual network Pavement Condition Index was 73 in 2023, according to the Santa Clara Valley Transportation Authority's 2025 monitoring report. Source: <https://www.vta.org/programs/congestion-management-agency/2025-tsmp/street-pavement>, retrieved 2026-12-28. Archived copy: [sources/99276e6590c43ae7e337b82839b3c46c2260863e518931a5654d30a8d7385733.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/99276e6590c43ae7e337b82839b3c46c2260863e518931a5654d30a8d7385733.html). Method: same as note [^1]. Caveats: same as note [^1].

[^3]: MTC Vital Signs reports the average PCI across Bay Area streets in 2024 as 67. Source: <https://vitalsigns.mtc.ca.gov/indicators/street-pavement-condition>, retrieved 2026-12-28. Archived copy: [sources/08f318cd33cd45ec4043fced0ca4eca9811eb4662f2ae0bddbbf4712db01273a.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/08f318cd33cd45ec4043fced0ca4eca9811eb4662f2ae0bddbbf4712db01273a.html). Method: Read from the page headline for the region, cross-checked against the regional performance sentence. Caveats: Regional context only, not a comparison between cities. A three-year moving average, unlike the annual network score in the county report.

[^4]: The Pavement Condition Index goal established for the Bay Area's local roadways is 75, according to the Santa Clara Valley Transportation Authority's 2025 monitoring report. Source: <https://www.vta.org/programs/congestion-management-agency/2025-tsmp/street-pavement>, retrieved 2026-12-28. Archived copy: [sources/99276e6590c43ae7e337b82839b3c46c2260863e518931a5654d30a8d7385733.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/99276e6590c43ae7e337b82839b3c46c2260863e518931a5654d30a8d7385733.html). Method: Read from the report's peer county comparison sentence, cross-checked against the earlier sentence naming the goal of 75 (Good). Caveats: A regional goal, not a San Jose target, and not a measurement. The report does not say who established it or when.

[^5]: San Jose had an average pavement condition index of 67 according to city data, as San Jose Spotlight reported in June 2021. Source: <https://sanjosespotlight.com/where-are-the-worst-roads-in-san-jose/>, retrieved 2026-12-28. Archived copy: [sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html). Method: Read from the article's sentence on city data; the goal sentence starts from the same figure. Caveats: Reported by San Jose Spotlight, a local nonprofit newsroom, restating city figures; not a city publication, and the city document behind it was not fetched. The article does not say which year's survey or which average (one year or several) the figure is, so it is not set beside the county report's annual scores as a trend.

[^6]: San Jose's goal, as San Jose Spotlight reported in June 2021, was to lift its average PCI score from 67 to 70. Source: <https://sanjosespotlight.com/where-are-the-worst-roads-in-san-jose/>, retrieved 2026-12-28. Archived copy: [sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html). Method: Read from the article's sentence on the goal of lifting the average PCI score. Caveats: Reported by San Jose Spotlight, a local nonprofit newsroom, restating city figures; not a city publication, and the city document behind it was not fetched. The article gives no target year for the goal itself; elsewhere it says the city projected an average of that level in ten years.

[^7]: San Jose's open data portal lists its 2025 file of 311 service requests, of all request types, as holding 341,441 rows. Source: <https://data.sanjoseca.gov/dataset/311-service-request-data>, retrieved 2026-12-28. Archived copy: [sources/502e3eb439e100839a5b74f43f1923e7c3ac50139ec34b7e053161414062d9aa.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/502e3eb439e100839a5b74f43f1923e7c3ac50139ec34b7e053161414062d9aa.html). Method: Read from the dataset page's entry for the 2025 Service Requests CSV (static file, updated December 9, 2026). Caveats: Requests of every type, not pothole requests; the page does not say how many are about potholes or whether a row is one request. A count of what residents report, which depends on app adoption and habit, not a measure of the streets. The file itself was not fetched (rule 7).

[^8]: San Jose's budget for pavement maintenance was $120.3 million in the 2021 financial year, as San Jose Spotlight reported in June 2021. Source: <https://sanjosespotlight.com/where-are-the-worst-roads-in-san-jose/>, retrieved 2026-12-28. Archived copy: [sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html). Method: Read from the article's sentence on the pavement maintenance budget over the past decade. Caveats: Reported by San Jose Spotlight, a local nonprofit newsroom, restating city figures; not a city publication, and the city document behind it was not fetched. A budget, not audited expenditure. The same sentence gives a larger figure for the 2020 financial year, so the series did not rise every year.

[^9]: San Jose's budget for pavement maintenance was $19.3 million in the 2012 financial year, as San Jose Spotlight reported in June 2021. Source: <https://sanjosespotlight.com/where-are-the-worst-roads-in-san-jose/>, retrieved 2026-12-28. Archived copy: [sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html). Method: same as note [^8]. Caveats: same as note [^8].

[^10]: About $526 million of San Jose's infrastructure maintenance backlog was attributed to pavement maintenance in 2021, as San Jose Spotlight reported. Source: <https://sanjosespotlight.com/where-are-the-worst-roads-in-san-jose/>, retrieved 2026-12-28. Archived copy: [sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html). Method: Read from the article's breakdown of the citywide backlog (total, roads and roadway lighting, then pavement maintenance). Caveats: Reported by San Jose Spotlight, a local nonprofit newsroom, restating city figures; not a city publication, and the city document behind it was not fetched. The article says the figure was down from the amount reported in 2018. An estimate of deferred work, not spending.

[^11]: San Jose filled around 8,000 potholes in 2020, by a transportation department spokesperson's estimate reported by San Jose Spotlight in June 2021. Source: <https://sanjosespotlight.com/where-are-the-worst-roads-in-san-jose/>, retrieved 2026-12-28. Archived copy: [sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/10dcae5679cbb20037f172a9ead681b894b73f656195351a5708a01f11bf8910.html). Method: Read from the article's sentence on quick pothole filling ('last year', in an article of June 2021). Caveats: Reported by San Jose Spotlight, a local nonprofit newsroom, restating city figures; not a city publication, and the city document behind it was not fetched. A spokesperson's rounded estimate. A count of repairs, not a measure of the pavement or of requests.

[^12]: San Jose's three-year paving plan begun in the winter of 2020 to 2021 aimed to repave 686 miles of city streets, as San Jose Spotlight reported in April 2021. Source: <https://sanjosespotlight.com/san-joses-maintenance-backlog-growing-despite-major-efforts/>, retrieved 2026-12-28. Archived copy: [sources/892ce2a2164981be1a7e5f764c040d35e1a1c1c983bdb263130fa7fbfedb7ed0.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/892ce2a2164981be1a7e5f764c040d35e1a1c1c983bdb263130fa7fbfedb7ed0.html). Method: Read from the article's sentence on the three-year maintenance program; its figure for 2021 alone (216 miles) is smaller, as it should be. Caveats: Reported by San Jose Spotlight, a local nonprofit newsroom, restating city figures; not a city publication, and the city document behind it was not fetched. A plan, not miles delivered. The June 2021 article gives a different figure (325 miles) for the streets the city planned to pave in the next three years, and neither article explains the gap; the two may count different treatments.

[^13]: San Jose's paving plan covered 216 miles of city streets in 2021, as San Jose Spotlight reported in April 2021. Source: <https://sanjosespotlight.com/san-joses-maintenance-backlog-growing-despite-major-efforts/>, retrieved 2026-12-28. Archived copy: [sources/892ce2a2164981be1a7e5f764c040d35e1a1c1c983bdb263130fa7fbfedb7ed0.html](https://github.com/patwater/pothole-portolan-worker/blob/55eb2edb2b6a3573eaf24dae90184abe04bfa450/sources/892ce2a2164981be1a7e5f764c040d35e1a1c1c983bdb263130fa7fbfedb7ed0.html). Method: Read from the article's sentence on the plan for 2021, which splits it between major and local streets. Caveats: Reported by San Jose Spotlight, a local nonprofit newsroom, restating city figures; not a city publication, and the city document behind it was not fetched. A plan for the year, not miles delivered.

---
slug: kansas-city
city: Kansas City
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Kansas City: potholes and pavement condition

## Summary

Kansas City, Missouri, publishes its 311 pothole requests on Open Data KC, and one figure could be checked from it: the city's Pothole Tracker 2022 dataset held 41,139 rows (311 pothole requests)[^1] when it was counted in December 2026. That count records what residents reported to 311; it does not measure road condition. No pavement condition survey, repair standard, response time or spending figure could be archived, because the city's own website refused this project's fetcher, so this first version says much more about what is missing than about the streets.

The number below carries a footnote with its source address, retrieval date, archived copy, method and caveats.

## Data regime

Kansas City's regime appears to be an open data portal with a city website that could not be read. Open Data KC on data.kcmo.org has published 311 pothole datasets by year (one for 2019 and one for 2022 were found), and a 2022 chart of pothole complaints resolved, published through Datawrapper, names the city's Pothole Tracker 2022 dataset as its source. The portal answered an aggregate count query, so the size of that dataset is known, but its columns were not read, so the share resolved and the time to close are not yet known. Request counts do not measure the state of the road. Public Works runs a Street Preservation Program and a report-a-pothole page on kcmo.gov, but that site answered every request from this fetcher with a refusal under its robots.txt rules, so neither a condition rating nor a repair standard could be archived. A 2019 dataset of pothole requests, linked from a local news story, no longer answered at its address.

## What the pavement survey measures

Nothing could be archived. No pavement condition index, rating scale, survey year, share of the network surveyed or survey method was found in the archived sources. The Street Preservation Program page, which may carry a condition rating, is on kcmo.gov and was refused under robots.txt.

## What residents reported

Open Data KC's Pothole Tracker 2022 dataset held 41,139 rows (311 pothole requests)[^1] when an aggregate count was taken in late December 2026; no records were read. The chart that cites the dataset describes it as the pothole complaints filed with Kansas City's 311 center in 2022. The count was not checked against the dataset's columns, so it is not confirmed that every row is one request opened that year, or that duplicate reports of the same hole are removed. A count like this measures how much residents report, which depends on how readily people use the service, how much they trust it and who lives where. It does not measure road condition, and it must not be used to compare Kansas City with other cities.

## Spending and repair performance

No figure could be archived. A 2019 local news story quotes a Public Works spokesperson saying that crews do not fill holes in the order they are reported, but favor busy streets and stretches with many holes; that is journalism, kept as a lead to confirm against a city source, not a claim here. No budget line for street resurfacing or pothole repair, no count of potholes filled from a city source, and no time to close a pothole request was found.

## What could not be found

- **Pavement condition.** The Street Preservation Program page on kcmo.gov, the likely home of a condition rating and of lane miles treated, was refused under robots.txt.
- **The repair standard.** The report-a-pothole page and the 311 page on kcmo.gov were refused the same way.
- **Request detail.** The Pothole Tracker 2022 dataset's columns were not read, so requests by status, the share resolved and the time to close are unknown. The 2019 Pothole Requests dataset answered "not found". No dataset for the years after 2022 was archived.
- **Spending.** No budget document or street resurfacing appropriation was archived.
- **Resident survey.** The city's citizen satisfaction survey, which may ask about street maintenance, was not found. A satisfaction score would record opinion and does not measure the road in any case.
- **City documents.** Two kcmo.gov documents that came up in searches for potholes, of unconfirmed subject, were refused under robots.txt.
- **Third-party reports.** The ICMA page on Kansas City's 311 data held no figures in its archived text, and the 2022 chart loads its values from a spreadsheet that was not archived.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [18d6ff9](https://github.com/patwater/pothole-portolan-worker/tree/18d6ff9a1d7479d38b7a225abd0408a8d1433a04) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/cities/kansas-city/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/cities/kansas-city/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/scripts/extract_kansas_city.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/scripts/assess_kansas_city.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_kansas_city.py` and `python3 -I scripts/assess_kansas_city.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Street Preservation Program. <https://www.kcmo.gov/city-hall/departments/public-works/street-preservation-program>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Report a pothole. <https://kcmo.gov/i-want-to/report-a-pothole>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- 311. <https://www.kcmo.gov/city-hall/311>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Public Works. <https://www.kcmo.gov/city-hall/departments/public-works>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- City document 649. <https://kcmo.gov/home/showpublisheddocument/649/636953491950100000>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- City document 3876. <https://kcmo.gov/home/showpublisheddocument/3876/637183198422370000>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Kansas City, MO 311 data report. <https://icma.org/documents/kansas-city-mo-311-data-report>, retrieved 2026-12-13, archived copy [sources/8e97cf7a7e8542a39d3604bf65177a994e9996f387377b7a0d847226bf033247.html](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/sources/8e97cf7a7e8542a39d3604bf65177a994e9996f387377b7a0d847226bf033247.html).
- 2022 Kansas City pothole complaints resolved (chart). <https://datawrapper.dwcdn.net/egd3V/1/>, retrieved 2026-12-13, archived copy [sources/b3bb02d57b2ad6577954086586856fe05a58a0ad08cba51056be2115e4fd5d7b.html](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/sources/b3bb02d57b2ad6577954086586856fe05a58a0ad08cba51056be2115e4fd5d7b.html).
- How KCMO decides where to patch first (KSHB). <https://www.kshb.com/news/local-news/got-a-pothole-this-is-how-kcmo-decides-where-to-patch-first>, retrieved 2026-12-13, archived copy [sources/671548fb9d9381426126d31c4f8cd1e5520b0f97056513e1ed688dc1549992ca.html](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/sources/671548fb9d9381426126d31c4f8cd1e5520b0f97056513e1ed688dc1549992ca.html).
- Open Data KC, Pothole Tracker 2022: total row count. <https://data.kcmo.org/resource/frqd-pm5w.json?%24select=count%28%2A%29>, retrieved 2026-12-21, archived copy [sources/8cb3bc2d9802d64f9a932101ac1a7f9c6aa7cff41dd96b5859525267fb008eb5.json](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/sources/8cb3bc2d9802d64f9a932101ac1a7f9c6aa7cff41dd96b5859525267fb008eb5.json).
- Open Data KC, 2019 Pothole Requests: total row count. <https://data.kcmo.org/resource/suq8-xyy7.json?%24select=count%28%2A%29>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
## Version history

Version 1: first draft, queued for review.

[^1]: Open Data KC's Pothole Tracker 2022 dataset of 311 pothole requests held 41,139 rows when counted on 21 December 2026. Source: <https://data.kcmo.org/resource/frqd-pm5w.json?%24select=count%28%2A%29>, retrieved 2026-12-21. Archived copy: [sources/8cb3bc2d9802d64f9a932101ac1a7f9c6aa7cff41dd96b5859525267fb008eb5.json](https://github.com/patwater/pothole-portolan-worker/blob/18d6ff9a1d7479d38b7a225abd0408a8d1433a04/sources/8cb3bc2d9802d64f9a932101ac1a7f9c6aa7cff41dd96b5859525267fb008eb5.json). Method: Socrata count(*) query on Open Data KC dataset frqd-pm5w, archived as a single count with no records. The dataset's name and its scope (pothole complaints filed with Kansas City's 311 center in 2022) come from the archived 2022 chart, which cites it as its source. Caveats: A count of rows, not checked against the dataset's columns: whether each row is one request, whether every row was opened in 2022 and whether duplicates are removed are not stated. It counts what residents reported, which depends on 311 use, trust and demographics; it does not measure road condition and must not be used to compare cities.

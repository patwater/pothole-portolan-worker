---
slug: vancouver
city: Vancouver
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Vancouver: potholes and pavement condition

## Summary

Vancouver publishes a pavement condition rating for its streets and its 3-1-1 service requests as open data, but only the datasets' descriptions could be archived; the values themselves, and every city web page, were refused to this project's fetcher. The descriptions say how the pavement is measured: a Pavement Condition Index (PCI) survey carried out in 2020 by an outside contractor, on a cycle the city puts at 3 to 4 years between pavement condition surveys (city's stated range)[^1]. This first version therefore reports how Vancouver measures its streets, not what the measurement found, and it has no request count, repair figure or spending figure. A request count would not measure the pavement in any case.

The number below carries a footnote with its source address, retrieval date, archived copy, method and caveats.

## Data regime

Vancouver's regime is an open data portal. The city's portal lists a pavement condition rating dataset for 2020 and a 3-1-1 service requests dataset from 2022 on, with an archive of requests from 2009 to 2021. The portal's pages are drawn by script, so the archived copies hold no visible text, but each carries a machine-readable description of its dataset, which is what this dossier draws on. The portal's data interface, which would give values and record counts, refused this fetcher under robots.txt, and so did the city's main website, vancouver.ca, including two records releases that came up in searches for pavement and potholes. A pre-aggregated 3-1-1 case volume dataset no longer answered at its address. Counts from the 3-1-1 data, once read, will not measure road condition.

## What the pavement survey measures

The pavement condition rating dataset describes a survey of 2020 that reports the overall pavement condition of the network as a PCI. The index considers both surface and structural distresses, and its distress ratings follow the ASTM D6433 standard. An external contractor hired by the city collected the data with a semi-automated process, from one lane on local roads and one lane in each direction on arterial roads; each segment's PCI is averaged over the segment, and the results are extrapolated to the whole network. The city says pavement condition data is collected on a cycle of 3 to 4 years between pavement condition surveys (city's stated range)[^1].

Segments are rated in five classes, defined in words: Very Good (fit for the future), Good (adequate, in the middle of its expected service life), Fair (requires attention), Poor (approaching the end of its service life) and Very Poor (unfit for sustained service). The description gives no PCI value at which one class ends and the next begins.

Two limits matter for anyone using the figures later. The survey leaves out the Major Road Network, which TransLink surveys and for which the portal points to a separate dataset, and because only one or two travel lanes were surveyed, a segment's rating may not represent its full width. No index value, mean PCI or share of the network in each class could be read, so this dossier reports no measured condition for Vancouver.

## What residents reported

No count of pothole requests could be read. The 3-1-1 datasets hold the requests that call for a city department to provide a service, from the start of the case management system in June 2009; the system was upgraded in August 2022 and requests since then are refreshed daily. Call types marked as obsolete have been replaced by others over the years, so a pothole series across that change would need care, and the addresses of some request types are withheld for privacy. Any count taken from these datasets will measure how much residents report, which depends on how readily people use 3-1-1, how much they trust it and who lives where. It will not measure road condition, and it must not be used to compare Vancouver with other cities.

## Spending and repair performance

No figure could be archived. No repair standard, count of potholes filled, response time, street rehabilitation budget or capital plan line was found among the archived sources.

## What could not be found

- **Pavement condition values.** The 2020 rating's values, its distribution by class and its record count were behind the portal's data interface, which refused under robots.txt. The Major Road Network rating dataset was not listed.
- **Pothole requests.** Request counts by call type and their close times, in both 3-1-1 datasets, were behind the same interface. The case volume dataset answered "not found".
- **City pages and releases.** The data and maps page and two records releases on vancouver.ca, whose subjects are unconfirmed, were refused under robots.txt.
- **Repair performance and spending.** No repair standard, count of potholes filled, budget or capital plan for street rehabilitation was archived.
- **Audit.** No audit of street maintenance was archived.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [8525df6](https://github.com/patwater/pothole-portolan-worker/tree/8525df6f747e4ce450ac025aa7041f05d217ed89) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/8525df6f747e4ce450ac025aa7041f05d217ed89/cities/vancouver/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/8525df6f747e4ce450ac025aa7041f05d217ed89/cities/vancouver/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/8525df6f747e4ce450ac025aa7041f05d217ed89/scripts/extract_vancouver.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/8525df6f747e4ce450ac025aa7041f05d217ed89/scripts/assess_vancouver.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/8525df6f747e4ce450ac025aa7041f05d217ed89/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/8525df6f747e4ce450ac025aa7041f05d217ed89/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/8525df6f747e4ce450ac025aa7041f05d217ed89/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_vancouver.py` and `python3 -I scripts/assess_vancouver.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- 3-1-1 service requests (dataset). <https://opendata.vancouver.ca/explore/dataset/3-1-1-service-requests/>, retrieved 2026-12-13, archived copy [sources/692b82e5dd3096af469752725b92076415a3548a2bf06e0ab2db856011376d38.html](https://github.com/patwater/pothole-portolan-worker/blob/8525df6f747e4ce450ac025aa7041f05d217ed89/sources/692b82e5dd3096af469752725b92076415a3548a2bf06e0ab2db856011376d38.html).
- 3-1-1 service requests 2009 to 2021 (dataset). <https://opendata.vancouver.ca/explore/dataset/3-1-1-service-requests-2009-2021>, retrieved 2026-12-13, archived copy [sources/2a59a88c40c0f6e94f16522e06291b7a87083a32bd4b85d7eeed1a9a201bc51d.html](https://github.com/patwater/pothole-portolan-worker/blob/8525df6f747e4ce450ac025aa7041f05d217ed89/sources/2a59a88c40c0f6e94f16522e06291b7a87083a32bd4b85d7eeed1a9a201bc51d.html).
- 3-1-1 case volume (dataset). <https://opendata.vancouver.ca/explore/dataset/3-1-1-case-volume/information/>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Pavement condition rating (dataset). <https://opendata.vancouver.ca/explore/dataset/pavement-condition-rating/>, retrieved 2026-12-13, archived copy [sources/ddc29fd6a24e994f66248b5227a2c5677b3c3b1419fcfa83c55279de217b43a7.html](https://github.com/patwater/pothole-portolan-worker/blob/8525df6f747e4ce450ac025aa7041f05d217ed89/sources/ddc29fd6a24e994f66248b5227a2c5677b3c3b1419fcfa83c55279de217b43a7.html).
- Data and maps. <https://vancouver.ca/your-government/data-and-maps.aspx>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Records release 2024-313. <https://vancouver.ca/files/cov/2024-313-release.pdf>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Records release 2023-464. <https://vancouver.ca/files/cov/2023-464-release.pdf>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- City of Vancouver Open Data Portal: dataset metadata for pavement-condition-rating. <https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/pavement-condition-rating>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- City of Vancouver Open Data Portal: dataset metadata for 3-1-1-service-requests. <https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/3-1-1-service-requests>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- City of Vancouver Open Data Portal: dataset metadata for 3-1-1-service-requests-2009-2021. <https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/3-1-1-service-requests-2009-2021>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
## Version history

Version 1: first draft, queued for review.

[^1]: The City of Vancouver says its pavement condition data is collected every 3 to 4 years, in the description of its pavement condition rating dataset (survey of 2020). Source: <https://opendata.vancouver.ca/explore/dataset/pavement-condition-rating/>, retrieved 2026-12-13. Archived copy: [sources/ddc29fd6a24e994f66248b5227a2c5677b3c3b1419fcfa83c55279de217b43a7.html](https://github.com/patwater/pothole-portolan-worker/blob/8525df6f747e4ce450ac025aa7041f05d217ed89/sources/ddc29fd6a24e994f66248b5227a2c5677b3c3b1419fcfa83c55279de217b43a7.html). Method: Read from the description in the schema.org Dataset record of the open data portal's 'Pavement condition rating 2020' page: 'Pavement condition data is collected every 3-4 years.' The value is the low end of the stated range. Caveats: A stated practice, not a record of past survey dates; the only survey year the archived page names is 2020. The survey covers one lane on local roads and one lane in each direction on arterials, extrapolated to the whole network, and leaves out the Major Road Network, which TransLink surveys.

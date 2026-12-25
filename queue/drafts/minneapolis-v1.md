---
slug: minneapolis
city: Minneapolis
version: 1
drafted: 2026-12-25
ledger: claims.yaml
---
# Minneapolis: potholes and pavement condition

## Summary

Minneapolis surveys its pavement with an automated data collection van, and its Public Works department says a full survey of the city takes 4 years (survey cycle, one section of the city a year)[^1]. That is the only figure in the sources archived for this version. No condition score from the survey, no count of residents' pothole reports, no repair time and no spending figure was archived.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Minneapolis Public Works maintains the city's streets, measures their pavement with its own survey and repairs potholes with its own crews. Residents report potholes by calling or emailing 311, through the 311 phone app or on the city website. A university geoportal lists a 2019 dataset of the city's 311 requests, but the archived copy of that record holds only a browser verification page, and the city's open data page could not be retrieved. The regime, as archived, is a measured survey whose results are not in hand and a reporting channel whose counts are not in hand.

## What the pavement survey measures

Public Works collects pavement condition data by driving an automated data collection van along the streets. The project page says the work is split into four phases, one a year, so that a full cycle takes 4 years (survey cycle, one section of the city a year)[^1]. A resources page calls the sections quadrants and links a map of them. The city says it uses the data to prioritize reconstruction and rehabilitation, so that the pavements most in need are served sooner, and that the van also scans sections of city-maintained park trails.

The archived pages do not name the index the survey produces, its scale, the year the cycle began or any result. No condition figure can therefore be given for Minneapolis in this version.

## What residents reported

No count of pothole requests was archived. The city's 311 request data would give one, but such a count shows how often residents report, which depends on app use, trust and who lives where, and it would not measure the streets.

## Spending and repair performance

No spending figure, count of potholes patched, repair time or repair target was archived. The city's potholes page describes the repair practice in words. Crews fill and patch potholes year-round. In winter they fill the worst with a temporary cold mix, and from spring, when the asphalt plants open, they patch with the hot mix used for new roads. The page says patches should be placed in dry holes, and that the city prevents potholes by crack sealing, seal coating, overlays and reconstruction.

## What could not be found

- **Survey results.** The archived pages describe how the pavement survey is run but give no index name, scale, average, distribution or survey year. The quadrant map linked from the resources page was not archived.
- **Residents' reports.** The city's open data page was not retrieved because its robots.txt answered with a redirect, and the archived catalog record of the 2019 311 dataset holds only a browser verification page. No count of pothole requests was found. Such a count would not measure the streets.
- **Repair times and patch counts.** No repair time, repair target or count of potholes patched was found in the archives. Two Star Tribune articles that point to the city's yearly patch count and to repair times by area could not be retrieved, because their site turned away the request for its robots.txt as too many requests.
- **Spending.** No budget or expenditure figure for street maintenance, paving or pothole repair was among the sources fetched.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [1acd274](https://github.com/patwater/pothole-portolan-worker/tree/1acd274cffc5eb0902cc94edda4b10ff48619b80) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/cities/minneapolis/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/cities/minneapolis/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/scripts/extract_minneapolis.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/scripts/assess_minneapolis.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_minneapolis.py` and `python3 -I scripts/assess_minneapolis.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Pavement condition data collection. <https://www.minneapolismn.gov/government/projects/pavement-condition-data-collection>, retrieved 2026-12-24, archived copy [sources/8e5017cf29d8b4505f47f180f1f1450c7e6601637105f502b14237f792db11f5.html](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/sources/8e5017cf29d8b4505f47f180f1f1450c7e6601637105f502b14237f792db11f5.html).
- Pavement condition data collection resources. <https://www.minneapolismn.gov/government/projects/pavement-condition-data-collection/pavement-condition-data-collection-resources>, retrieved 2026-12-24, archived copy [sources/4b9eb36dbce9eab67b15f359cc583695c0823a2738ba24ca07baa8b5528fecc7.html](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/sources/4b9eb36dbce9eab67b15f359cc583695c0823a2738ba24ca07baa8b5528fecc7.html).
- Potholes. <https://www.minneapolismn.gov/getting-around/parking-driving/pothole/>, retrieved 2026-12-24, archived copy [sources/7a94f33ea96771b057546cbff80f7d9629b6206817200884ca888e2e2a3c7b7a.html](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/sources/7a94f33ea96771b057546cbff80f7d9629b6206817200884ca888e2e2a3c7b7a.html).
- Open data. <https://www.minneapolismn.gov/government/government-data/open-data/>, not retrieved (attempted 2026-12-24); see the section on what could not be found.
- Public 311, 2019 (catalog record). <https://geo.btaa.org/catalog/8d885bc0bdcb44748c35f25a2ac710ca_0>, retrieved 2026-12-24, archived copy [sources/04cb7f50740261bcc22cc2bdfe299521deffb9fe9def6ddf9165307e9d6edca1.html](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/sources/04cb7f50740261bcc22cc2bdfe299521deffb9fe9def6ddf9165307e9d6edca1.html).
- Minneapolis sets record for potholes following snowy 2023. <https://www.startribune.com/minneapolis-sets-record-for-potholes-following-snowy-2023/600338572>, not retrieved (attempted 2026-12-24); see the section on what could not be found.
- Where you live in Minneapolis matters for pothole fixes. <https://www.startribune.com/where-you-live-in-minneapolis-matters-for-pothole-fixes/253991331>, not retrieved (attempted 2026-12-24); see the section on what could not be found.
## Version history

Version 1: first draft, queued for review.

[^1]: Minneapolis Public Works says its pavement condition data collection, done by driving an automated data collection van along the streets, takes 4 years to complete, with data collected in a different section of the city each year. Source: <https://www.minneapolismn.gov/government/projects/pavement-condition-data-collection>, retrieved 2026-12-24. Archived copy: [sources/8e5017cf29d8b4505f47f180f1f1450c7e6601637105f502b14237f792db11f5.html](https://github.com/patwater/pothole-portolan-worker/blob/1acd274cffc5eb0902cc94edda4b10ff48619b80/sources/8e5017cf29d8b4505f47f180f1f1450c7e6601637105f502b14237f792db11f5.html). Method: Read from the project page: 'This project is broken into four phases. It will take four years to complete. Each year we will collect data in a different section of Minneapolis.' The number of phases equals the number of years, and the resources page calls the sections quadrants. Caveats: Describes how the survey is organized, not what it found: the page gives no condition score, no index name or scale and no start year for the cycle. The quadrant map it links was not archived.

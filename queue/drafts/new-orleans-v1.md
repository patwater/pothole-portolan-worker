---
slug: new-orleans
city: New Orleans
version: 1
drafted: 2026-12-25
ledger: claims.yaml
---
# New Orleans: potholes and pavement condition

## Summary

New Orleans states how many potholes its Department of Public Works filled each year from 2011 to 2016, and little else about potholes in the sources fetched. The only condition figure is secondhand: the Office of Inspector General wrote in 2022 that a pavement analysis the City published in 2016 showed 65 per cent of streets rated poor or very poor[^1]. No count of residents' pothole requests, no repair target and no measured repair time were fetched.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

The Department of Public Works' Maintenance Division fills potholes. Residents report them by calling 311 or online through NOLA 311, which the Orleans Parish Communications District operates; the request goes to the Maintenance Division, and the department refers a pothole caused by utility, cable or water lines to the agency responsible. The City publishes calls to the 311 call centre from 2012 onward as open data, according to a federal catalog record of the dataset, but no count from that dataset was fetched, and such a count would show how often residents report, not the state of the streets.

Oversight comes from the Office of Inspector General, which published an inspection of how the department handles pothole requests made through NOLA 311 on 10 March 2022. Only the inspection's summary page was fetched, not the report. Street repair beyond pothole filling runs through RoadworkNola, a joint effort of Public Works and the Sewerage and Water Board, and the City's public infrastructure page lists road projects under Public Works, FEMA-funded Recovery Roads and Paths to Progress. No figure from those programmes was fetched.

## What the pavement survey measures

The Inspector General's summary says that a pavement analysis the City published in 2016 showed 65 per cent of streets rated poor or very poor[^1]. The analysis itself was not fetched. Its index, its rating bands, whether the share is of street miles or of segments, what share of the network was surveyed and how are not stated, so the figure is provisional and is not compared with any other city's. It is also a 2016 figure, and the summary says the City has repaired streets through RoadworkNola since then.

## What residents reported

No count of pothole requests to NOLA 311 was fetched. The open dataset of 311 calls exists, but an aggregate query on it has not yet been archived. Such a count would show how often residents report, which depends on 311 use, trust and demographics, not the state of the streets.

## Spending and repair performance

The department's potholes page lists the potholes it filled each year. These count repair work, not the state of the streets or the number of requests. The page does not say whether the years are calendar or fiscal years, and although it was updated in October 2026 it gives no year after 2016.

| Year | Potholes filled by Public Works |
|------|---------------------------------|
| 2011 | 54,637 potholes filled[^2] |
| 2012 | 60,401 potholes filled[^3] |
| 2013 | 31,100 potholes filled[^4] |
| 2014 | 25,348 potholes filled[^5] |
| 2015 | 78,054 potholes filled[^6] |
| 2016 | 114,876 potholes filled[^7] |

The same page gives a running total since May 2010: 360,000 potholes filled (running total, stated as over)[^8]. The page says the City has filled over that many, so it is a lower bound, and the page does not say when it was counted; the six yearly figures above are consistent with it.

The page also says the City's ability to fill a pothole may be limited by the budget. No repair target, no measured repair time and no spending figure for pothole repair or street work was found in the sources fetched.

## What could not be found

- **The 2016 pavement analysis.** Only the Inspector General's one-line account of it was fetched; its index, bands and method are unknown.
- **The Inspector General's full inspection.** The report and its brief were not fetched, so its findings on repair times and verification are not used here.
- **Residents' requests.** No aggregate count from the 311 calls dataset was fetched. Such a count would not measure the streets.
- **A repair target or measured repair time.** None was found on the City's pages that were fetched.
- **Potholes filled after 2016.** The department's page stops at 2016.
- **Spending.** No city or federal figure for pothole repair, RoadworkNola or the Recovery Roads programme was fetched, so city and federal money cannot be set apart.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [e6d9b9d](https://github.com/patwater/pothole-portolan-worker/tree/e6d9b9d5da6806dfa725a20cc5406ceba673c08a) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/cities/new-orleans/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/cities/new-orleans/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/scripts/extract_new_orleans.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/scripts/assess_new_orleans.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_new_orleans.py` and `python3 -I scripts/assess_new_orleans.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Potholes. <https://nola.gov/next/public-works/topics/potholes/>, retrieved 2026-12-24, archived copy [sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html).
- Inspection of NOLA 311 pothole repairs. <https://nolaoig.gov/?p=2892>, retrieved 2026-12-24, archived copy [sources/48a0e7ec147bf1e5bf24fe2609a684cb5606ef3c34ac143dab1b3811d3c22434.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/48a0e7ec147bf1e5bf24fe2609a684cb5606ef3c34ac143dab1b3811d3c22434.html).
- 311 OPCD calls (2012 to present), catalog record. <https://catalog.data.gov/dataset/311-opcd-calls-2012-present>, retrieved 2026-12-24, archived copy [sources/cf7a1a6c580e9d3cd54d94527fccb23491b57709b0130006a43d2534a824f03c.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/cf7a1a6c580e9d3cd54d94527fccb23491b57709b0130006a43d2534a824f03c.html).
- NOLA 311. <https://nola.gov/next/311/>, retrieved 2026-12-24, archived copy [sources/4ecbf4c03814c16f00ac659711c021cbc8a155c4682f90db3b98acb57244dcf5.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/4ecbf4c03814c16f00ac659711c021cbc8a155c4682f90db3b98acb57244dcf5.html).
- Public infrastructure. <https://nola.gov/next/mayor-s-office-of-community-engagement/topics/resources-for-neighborhoods/public-infrastructure/>, retrieved 2026-12-24, archived copy [sources/c110f6faba5d99d52af5e40b3aa824df3c25f49cda03bdfac1f3caf7c89fa889.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/c110f6faba5d99d52af5e40b3aa824df3c25f49cda03bdfac1f3caf7c89fa889.html).
## Version history

Version 1: first draft, queued for review.

[^1]: A pavement analysis the City of New Orleans published in 2016 showed 65 percent of the city's streets in poor or very poor condition, according to the Office of Inspector General's March 2022 inspection of 311 pothole repairs. Source: <https://nolaoig.gov/?p=2892>, retrieved 2026-12-24. Archived copy: [sources/48a0e7ec147bf1e5bf24fe2609a684cb5606ef3c34ac143dab1b3811d3c22434.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/48a0e7ec147bf1e5bf24fe2609a684cb5606ef3c34ac143dab1b3811d3c22434.html). Method: Read from the summary paragraph of the Inspector General's page for the inspection. Caveats: Secondhand: the Inspector General's one-line account of a city analysis that was not fetched. The index, its rating bands, whether shares are of street miles or segments, and how the streets were surveyed are not stated. A 2016 figure; the page says the City has since repaired streets through RoadworkNola, a joint programme of Public Works and the Sewerage and Water Board, so it may not describe the streets now.

[^2]: New Orleans' Department of Public Works filled 54,637 potholes in 2011, according to the department's potholes page. Source: <https://nola.gov/next/public-works/topics/potholes/>, retrieved 2026-12-24. Archived copy: [sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html). Method: Read from the line for 2011 in the list of yearly totals on the department's potholes page. Caveats: A count of potholes the Department of Public Works filled, as the department states it. It measures repair work, not road condition or residents' requests. The page does not say whether the years are calendar or fiscal years, nor whether potholes on state roads or those referred to utilities are included. It was last updated in October 2026 but gives no year after 2016.

[^3]: New Orleans' Department of Public Works filled 60,401 potholes in 2012, according to the department's potholes page. Source: <https://nola.gov/next/public-works/topics/potholes/>, retrieved 2026-12-24. Archived copy: [sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html). Method: Read from the line for 2012 in the list of yearly totals on the department's potholes page. Caveats: same as note [^2].

[^4]: New Orleans' Department of Public Works filled 31,100 potholes in 2013, according to the department's potholes page. Source: <https://nola.gov/next/public-works/topics/potholes/>, retrieved 2026-12-24. Archived copy: [sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html). Method: Read from the line for 2013 in the list of yearly totals on the department's potholes page. Caveats: same as note [^2].

[^5]: New Orleans' Department of Public Works filled 25,348 potholes in 2014, according to the department's potholes page. Source: <https://nola.gov/next/public-works/topics/potholes/>, retrieved 2026-12-24. Archived copy: [sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html). Method: Read from the line for 2014 in the list of yearly totals on the department's potholes page. Caveats: same as note [^2].

[^6]: New Orleans' Department of Public Works filled 78,054 potholes in 2015, according to the department's potholes page. Source: <https://nola.gov/next/public-works/topics/potholes/>, retrieved 2026-12-24. Archived copy: [sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html). Method: Read from the line for 2015 in the list of yearly totals on the department's potholes page. Caveats: same as note [^2].

[^7]: New Orleans' Department of Public Works filled 114,876 potholes in 2016, according to the department's potholes page. Source: <https://nola.gov/next/public-works/topics/potholes/>, retrieved 2026-12-24. Archived copy: [sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html). Method: Read from the line for 2016 in the list of yearly totals on the department's potholes page. Caveats: same as note [^2].

[^8]: New Orleans had filled over 360,000 potholes since May 2010, according to the Department of Public Works' potholes page. Source: <https://nola.gov/next/public-works/topics/potholes/>, retrieved 2026-12-24. Archived copy: [sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html](https://github.com/patwater/pothole-portolan-worker/blob/e6d9b9d5da6806dfa725a20cc5406ceba673c08a/sources/36612a1c6e933d930145bac5014040aa8dec239afdad05103f28ed1de66a24bc.html). Method: Read from the opening paragraph of the department's potholes page and compared with the sum of the yearly figures for 2011 to 2016 (364,416). Caveats: A count of potholes the Department of Public Works filled, as the department states it. It measures repair work, not road condition or residents' requests. The page does not say whether the years are calendar or fiscal years, nor whether potholes on state roads or those referred to utilities are included. It was last updated in October 2026 but gives no year after 2016. A lower bound as stated. The six yearly figures for 2011 to 2016 sum to 364,416, which is consistent with it; the page does not say when the total was counted.

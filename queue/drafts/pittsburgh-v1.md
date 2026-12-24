---
slug: pittsburgh
city: Pittsburgh
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Pittsburgh: potholes and pavement condition

## Summary

This first version of the Pittsburgh dossier is thin, and says so. The city rates every street with an Overall Condition Index and uses it to build its yearly paving list, but none of the archived pages gives a score, a scale or a survey year. No count of pothole requests could be archived, because the federal catalog record that pointed to the city's request data no longer exists. What the archived pages do give is how the paving list is put together and when crews work in each part of the city in 2026.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. The list of what could not be found is the longest part of this dossier, and it names the documents that would fill it.

## Data regime

Pittsburgh splits its street work between two departments and keeps its request data outside City Hall. The Department of Mobility and Infrastructure plans the paving programme, and the Department of Public Works' Street Maintenance Bureau handles street resurfacing, snow and ice removal and street sweeping across five public works divisions. Residents report street problems, potholes included, to the city's 311 Response Center online or by phone. The 311 records are published by the Western Pennsylvania Regional Data Center rather than by the city, but the catalog entry this project found for them returned an error, so none was archived. The City Controller audits city departments, and the Controller's list names a 2020 audit of the public works snow and ice removal and street pothole maintenance programmes and a 2022 audit of the Department of Mobility and Infrastructure; neither report was archived in this round.

## What the pavement survey measures

No measured condition figure was found. The paving programme page says every street in Pittsburgh has an Overall Condition Index score based on its physical condition, and that a street whose score falls past a threshold gets more priority on the yearly paving list. It gives neither the scores, the scale, the threshold, the survey method nor the year of the survey, and it does not say how much of the network has been rated recently.

## What residents reported

No count of pothole or street requests was archived. The 311 data that would hold one is published by the regional data center, and the catalog record pointing to it returned an error when fetched. Any count taken from it later will measure how much residents report, which depends on how readily people use 311, how much they trust it and who lives where. It will not measure road condition, and it must not be used to compare Pittsburgh with other cities.

## Spending and repair performance

The yearly paving list rests on three criteria: each street's condition score; its use, with streets sorted into 3 street use categories[^1], since the busiest wear fastest; and an equity adjustment that raises the score used for streets in neighborhoods of higher need, so that they move up the list. Community groups, council members and residents' reports feed potential problems to the department's engineers, who draw up the list.

The 2026 paving season works through the city's 9 Council Districts[^2] in turn, each for about two weeks, from May 4 to September 4 in 2026[^3]. The schedule says when crews will be in each district, not how many streets or miles they will pave. A map on the same page shows the roads repaved from 2021 to 2025, but its figures were not in the archived page.

## What could not be found

- **Pavement condition.** No Overall Condition Index scores, scale, threshold, survey year or coverage. A department report on street condition, or the data behind the paving map, would supply them.
- **Pothole requests.** The federal catalog record for the city's request data returned an error, and the regional data center's own dataset was not listed. No yearly count of pothole requests, and no time to close them, is available.
- **Pothole repair performance.** No figure for potholes filled or repair times was found. The Controller's 2020 audit of the street pothole maintenance programme, linked from the Controller's list, is the most likely source and was not archived.
- **Paving output.** No count of miles or streets paved in any year; the five-year paving map's data were not in the archived page.
- **Spending.** No paving or pothole budget figure was archived. The city's capital budget and the Controller's 2022 audit of the Department of Mobility and Infrastructure are the likely sources.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [ebbe4ba](https://github.com/patwater/pothole-portolan-worker/tree/ebbe4baab96d1098b39a97181cd196129aa8a56a) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/cities/pittsburgh/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/cities/pittsburgh/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/scripts/extract_pittsburgh.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/scripts/assess_pittsburgh.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_pittsburgh.py` and `python3 -I scripts/assess_pittsburgh.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- 311 data (Western Pennsylvania Regional Data Center, catalog record). <https://catalog.data.gov/dataset/311-data>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Pittsburgh Paving Program. <https://www.pittsburghpa.gov/Resident-Services/Road-Maintenance/Paving-Schedule/Pittsburgh-Paving-Program>, retrieved 2026-12-21, archived copy [sources/fa97a4e44e539afb8b8a0a731f14bbbd7cf8a207bd9deed65986f0ade8ab912e.html](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/sources/fa97a4e44e539afb8b8a0a731f14bbbd7cf8a207bd9deed65986f0ade8ab912e.html).
- Street Maintenance. <https://www.pittsburghpa.gov/Resident-Services/Road-Maintenance/Street-Maintenance>, retrieved 2026-12-21, archived copy [sources/ae3d4c07fd29cff31c32aded4e1121c0aaa12bad7fe7d76a3fe53165160404a9.html](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/sources/ae3d4c07fd29cff31c32aded4e1121c0aaa12bad7fe7d76a3fe53165160404a9.html).
- Performance Audits, City Controller. <https://www.pittsburghpa.gov/City-Government/City-Controllers-Office/Audits-Reports/Performance-Audits>, retrieved 2026-12-21, archived copy [sources/2d533fe9f47b68ed15cb5099586ef7f0d3f6c755b3b0f0c90dc2f5b61db67b39.html](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/sources/2d533fe9f47b68ed15cb5099586ef7f0d3f6c755b3b0f0c90dc2f5b61db67b39.html).
## Version history

Version 1: first draft, queued for review.

[^1]: Pittsburgh's paving list, as described for the 2026 season, sorts streets into 3 use categories: Primary, Secondary and Tertiary. Source: <https://www.pittsburghpa.gov/Resident-Services/Road-Maintenance/Paving-Schedule/Pittsburgh-Paving-Program>, retrieved 2026-12-21. Archived copy: [sources/fa97a4e44e539afb8b8a0a731f14bbbd7cf8a207bd9deed65986f0ade8ab912e.html](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/sources/fa97a4e44e539afb8b8a0a731f14bbbd7cf8a207bd9deed65986f0ade8ab912e.html). Method: Read from the City of Pittsburgh Department of Mobility and Infrastructure page Pittsburgh Paving Program (last updated 13 April 2026) (the text says three). Caveats: One of three selection criteria, beside each street's Overall Condition Index and an equity adjustment that raises the OCI score used for streets in neighborhoods of higher need. The page gives no OCI values, scale or threshold.

[^2]: Pittsburgh's 2026 paving rotation schedules resurfacing in each of its 9 Council Districts in turn. Source: <https://www.pittsburghpa.gov/Resident-Services/Road-Maintenance/Paving-Schedule/Pittsburgh-Paving-Program>, retrieved 2026-12-21. Archived copy: [sources/fa97a4e44e539afb8b8a0a731f14bbbd7cf8a207bd9deed65986f0ade8ab912e.html](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/sources/fa97a4e44e539afb8b8a0a731f14bbbd7cf8a207bd9deed65986f0ade8ab912e.html). Method: Count of distinct Council Districts in the 2026 paving rotation schedule on the City of Pittsburgh Department of Mobility and Infrastructure page Pittsburgh Paving Program (last updated 13 April 2026). Caveats: A schedule of when crews work in each district, not a count of streets or miles to be paved.

[^3]: Pittsburgh's 2026 paving rotation runs from May 4 to September 4, district by district. Source: <https://www.pittsburghpa.gov/Resident-Services/Road-Maintenance/Paving-Schedule/Pittsburgh-Paving-Program>, retrieved 2026-12-21. Archived copy: [sources/fa97a4e44e539afb8b8a0a731f14bbbd7cf8a207bd9deed65986f0ade8ab912e.html](https://github.com/patwater/pothole-portolan-worker/blob/ebbe4baab96d1098b39a97181cd196129aa8a56a/sources/fa97a4e44e539afb8b8a0a731f14bbbd7cf8a207bd9deed65986f0ade8ab912e.html). Method: First start date and last end date in the 2026 paving rotation schedule on the City of Pittsburgh Department of Mobility and Infrastructure page Pittsburgh Paving Program (last updated 13 April 2026), in the page's order. Caveats: Planned dates, which the page does not say are final; each district's slot lasts about two weeks.

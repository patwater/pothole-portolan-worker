---
slug: washington-dc
city: Washington, DC
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Washington, DC: potholes and pavement condition

## Summary

This first version of the Washington, DC dossier is mostly a map of what is missing. The District's Department of Transportation (DDOT) and its 311 service publish open data on pavement surveys and service requests, but none of the archived sources holds a current figure for either. The one figure found is a rule that protects new pavement: DDOT closes recently restored or repaved streets to excavation for 5 years[^1], except in emergencies.

Two catalog entries that were expected to hold DC's Pavement Condition Index turned out to belong to Montgomery County, Maryland, and nothing was taken from them.

## Data regime

DC appears to have an open data regime with nothing yet drawn from it here. DDOT maintains the District's streets and runs a pavement map service whose archived layer list includes Pavement Condition Index (PCI) layers for fiscal years 2012, 2013 and 2014 and an International Roughness Index layer for fiscal year 2014, with each street segment tagged by ward, ANC and quadrant. The list holds no values, and its newest condition layer is more than a decade old. Residents request pothole repairs through the Mayor's Citywide Call Center at 311 or online, and the Office of Unified Communications publishes each year's service requests as an open dataset; the archived catalog entry for 2026 describes the dataset but gives no counts. Counts of 311 requests do not measure road condition and will be kept apart from any survey figure.

## What the pavement survey measures

No measurement of DC's pavement was found in the archived sources. DDOT's map service shows that the District has rated its streets on a PCI and on roughness in past years, but the layer list gives no scores, no scale, no survey method and no share of the network surveyed. The catalog entries filed as DC's PCI datasets describe Montgomery County, Maryland's PCI instead, so their scale and method are not used here.

## What residents reported

No count of pothole requests was found. The District's 311 service request datasets are published by year, but only the catalog description of the 2026 dataset was archived. A count drawn from those datasets would measure how much residents report, which depends on how readily people use 311 and who lives where; it would not measure the roads, and it must not be used to compare DC with other cities.

## Spending and repair performance

DDOT describes a pothole repair as a quick, temporary repair to extend the life of the driving surface until the street is milled and repaved. Its request repairs page lists the streets that are closed to excavation for 5 years[^1] after restoration or repaving, a rule that keeps utility cuts out of new pavement. No repair time standard, count of potholes filled, resurfacing output or spending figure was found.

## What could not be found

- **DC's own Pavement Condition Index.** The two archived catalog entries for a PCI dataset (the current edition and the 2022 edition) belong to Montgomery County, Maryland, not DDOT. A third, for 2019, returned "not found". DDOT's PavementConditionIndex feature service could not be reached after three attempts failed on temporary network errors.
- **Current condition figures.** DDOT's pavement map service lists PCI layers only for fiscal years 2012 to 2014, with no values in the archived layer list.
- **Pothole requests and repair times.** No count of pothole service requests or their resolution times was archived. The 2025 dataset's catalog entry returned "not found", and the 2026 entry gives no counts. Grouped statistics from the 311 service requests feature service, by service type and year, would supply both without any record-level data, though such counts would not measure the pavement.
- **Repair standards and performance.** No DDOT target for pothole repair time, and no performance report on it, was archived.
- **Plans and spending.** DDOT's Transportation Asset Management Plan, its PaveDC paving plan and its budget are linked from its website but were not archived, so no resurfacing output, backlog or spending figure is given.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [2817243](https://github.com/patwater/pothole-portolan-worker/tree/28172438e7c1991223ac5ee54b0f49cab54197f1) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/cities/washington-dc/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/cities/washington-dc/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/scripts/extract_washington_dc.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/scripts/assess_washington_dc.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_washington_dc.py` and `python3 -I scripts/assess_washington_dc.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- 311 City Service Requests in 2026 (dataset). <https://catalog.data.gov/dataset/311-city-service-requests-in-2026>, retrieved 2026-12-13, archived copy [sources/8f8edc57e213cae114e747fd8865d1c88b7b7afa03b86a46710b2a24c1d4fbc2.html](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/sources/8f8edc57e213cae114e747fd8865d1c88b7b7afa03b86a46710b2a24c1d4fbc2.html).
- 311 City Service Requests in 2025 (dataset). <https://catalog-beta.data.gov/dataset/311-city-service-requests-in-2025>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Pavement Condition Index (dataset). <https://catalog.data.gov/dataset/pavement-condition-index>, retrieved 2026-12-13, archived copy [sources/b799c02f7b251f3ce618536c42e8dc56f70a0c9f4911767f00ae52d12ad3ea0f.html](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/sources/b799c02f7b251f3ce618536c42e8dc56f70a0c9f4911767f00ae52d12ad3ea0f.html).
- Pavement Condition Index 2022 (dataset). <https://catalog.data.gov/dataset/pavement-condition-index-2022>, retrieved 2026-12-13, archived copy [sources/e2183196096cb60bb65f178515508f930b7de0f925210a5f4ee5380889db9a60.html](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/sources/e2183196096cb60bb65f178515508f930b7de0f925210a5f4ee5380889db9a60.html).
- Pavement Condition Index 2019 (dataset). <https://catalog.data.gov/dataset/pavement-condition-index-2019>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- PavementConditionIndex feature service. <https://rh.dcgis.dc.gov/dcgis/rest/services/DDOT/PavementConditionIndex/FeatureServer>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- DDOT Pavement map service layers. <https://maps2.dcgis.dc.gov/DCGIS/rest/services/DDOT/Pavement/MapServer/layers>, retrieved 2026-12-13, archived copy [sources/f74abf7675c5c724ca55f1ca1623820351110e84ce11b65898d6935f5ecc987f.html](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/sources/f74abf7675c5c724ca55f1ca1623820351110e84ce11b65898d6935f5ecc987f.html).
- Request repairs. <https://ddot.dc.gov/page/request-repairs>, retrieved 2026-12-13, archived copy [sources/12f2051b708d95a4d91e51cb1cafaaca36eefe1e0cf68a102cc64270997bf839.html](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/sources/12f2051b708d95a4d91e51cb1cafaaca36eefe1e0cf68a102cc64270997bf839.html).
## Version history

Version 1: first draft, queued for review.

[^1]: DDOT closes streets that have recently been restored or repaved to excavation for 5 years, except in emergencies. Source: <https://ddot.dc.gov/page/request-repairs>, retrieved 2026-12-13. Archived copy: [sources/12f2051b708d95a4d91e51cb1cafaaca36eefe1e0cf68a102cc64270997bf839.html](https://github.com/patwater/pothole-portolan-worker/blob/28172438e7c1991223ac5ee54b0f49cab54197f1/sources/12f2051b708d95a4d91e51cb1cafaaca36eefe1e0cf68a102cc64270997bf839.html). Method: Read from DDOT's request repairs page, which links a list of streets under the moratorium (the text says five). Caveats: A rule protecting new pavement from utility cuts, not a measure of condition or repair. The page gives no count of streets under the moratorium.

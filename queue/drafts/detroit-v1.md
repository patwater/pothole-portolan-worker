---
slug: detroit
city: Detroit
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Detroit: potholes and pavement condition

## Summary

This first version of the Detroit dossier carries almost no figures, and it says so plainly. The documents most likely to hold Detroit's pavement condition, pothole repair practice and road spending are on the city's own website, which refused this project's fetcher. What was archived is the open data catalog's description of the Improve Detroit request data, which residents use to report potholes, and a regional planning page whose condition figures cover all of Southeast Michigan rather than Detroit.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. The list of what could not be found names the documents that would fill each gap.

## Data regime

Detroit pairs an app-based request system with state-mandated asset management reporting. Residents report potholes and other non-emergency problems through Improve Detroit, a mobile app and website run on the SeeClickFix platform and shared by 10 city departments[^1], public works among them. Each request is published on the city's open data portal as one record with its type, a short description, its status, and when it was opened, acknowledged and closed; addresses are withheld for a short list of sensitive request types, which does not include potholes. Michigan requires road agencies to file transportation asset management plans, and Detroit's 2025 plan is posted on the city's website, but the site's robots.txt refused the fetcher, as it did for the public works department's pothole repair page and its budget answers to the City Council. The Southeast Michigan Council of Governments (SEMCOG) collects pavement ratings across the region each year.

## What the pavement survey measures

No measured condition figure for Detroit was found. SEMCOG, with the state and local agencies, rates roads across Southeast Michigan each summer and fall using the Pavement Surface Evaluation and Rating (PASER) system, a visual inspection that scores road sections from one, the worst, to ten, the best, and groups them as good, fair or poor. Its page reports region-wide shares of roads in poor condition, which are not Detroit's figures and are not repeated here. Detroit's 2025 asset management plan would be expected to give the city's own ratings by road class and the share of the network rated, but it could not be archived.

## What residents reported

No count of pothole requests was archived. The catalog page describes the Improve Detroit data and links downloads of it, but the files themselves were not fetched, so no yearly count or time to close can be given. Any count taken from them later will measure how much residents report, which depends on how readily people use the app, how much they trust it and who lives where. It will not measure road condition, and it must not be used to compare Detroit with other cities.

## Spending and repair performance

No repair, paving output or spending figure was archived. The public works department's pothole repair page and its answers to council budget questions for fiscal year 2024, both of which might give pothole and paving figures, were refused by the city's website.

## What could not be found

- **Pavement condition.** Detroit's 2025 transportation asset management plan, the most likely source of PASER ratings by road class and the share of the network rated, was refused by the city's robots.txt. SEMCOG's archived page gives region-wide shares only.
- **Pothole requests and close times.** The Improve Detroit data files were not archived; only the catalog page was. No yearly count of pothole requests and no time to close is available.
- **Pothole repair practice.** The public works pothole repair page was refused by the city's robots.txt, so no repair standard or target is known.
- **Paving output and spending.** No figure for miles paved, potholes filled, the street fund or road bond spending was archived. The public works department's fiscal year 2024 budget answers were refused, and the city budget was not listed.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [35ab633](https://github.com/patwater/pothole-portolan-worker/tree/35ab633f1daa60062a802582d5c8649b2f3ab774) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/35ab633f1daa60062a802582d5c8649b2f3ab774/cities/detroit/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/35ab633f1daa60062a802582d5c8649b2f3ab774/cities/detroit/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/35ab633f1daa60062a802582d5c8649b2f3ab774/scripts/extract_detroit.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/35ab633f1daa60062a802582d5c8649b2f3ab774/scripts/assess_detroit.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/35ab633f1daa60062a802582d5c8649b2f3ab774/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/35ab633f1daa60062a802582d5c8649b2f3ab774/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/35ab633f1daa60062a802582d5c8649b2f3ab774/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_detroit.py` and `python3 -I scripts/assess_detroit.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Improve Detroit Issues. <https://detroitdata.org/dataset/improve-detroit-issues1>, retrieved 2026-12-21, archived copy [sources/9f728891283e236d397bbcb350b02ca0f589c50b6f0b3590bcadf0285dde3147.html](https://github.com/patwater/pothole-portolan-worker/blob/35ab633f1daa60062a802582d5c8649b2f3ab774/sources/9f728891283e236d397bbcb350b02ca0f589c50b6f0b3590bcadf0285dde3147.html).
- City of Detroit Transportation Asset Management Plan, 2025. <https://detroitmi.gov/sites/detroitmi.localhost/files/2025-06/2025%20COD%20TAMP%20Final.pdf>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Pothole Repair. <https://detroitmi.gov/departments/department-public-works/street-maintenance/pothole-repair>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Response from DPW to a council member on the FY24 budget. <https://detroitmi.gov/sites/detroitmi.localhost/files/2023-05/Response%20from%20DPW%20-%20CM%20Young%20-%20FY24%20Budget.pdf>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Pavement condition (SEMCOG regional data). <https://www.semcog.org/regional-planning-and-projects/transportation-mobility/infrastructure-borders/pavement/>, retrieved 2026-12-21, archived copy [sources/2e77eb9570311ebdb4c29a5abfdf385275f25f2e00d26608722bb9aa014c9609.html](https://github.com/patwater/pothole-portolan-worker/blob/35ab633f1daa60062a802582d5c8649b2f3ab774/sources/2e77eb9570311ebdb4c29a5abfdf385275f25f2e00d26608722bb9aa014c9609.html).
## Version history

Version 1: first draft, queued for review.

[^1]: The Improve Detroit request dataset page, as updated in 2026, names 10 City of Detroit departments that use the app to take non-emergency requests, potholes among them. Source: <https://detroitdata.org/dataset/improve-detroit-issues1>, retrieved 2026-12-21. Archived copy: [sources/9f728891283e236d397bbcb350b02ca0f589c50b6f0b3590bcadf0285dde3147.html](https://github.com/patwater/pothole-portolan-worker/blob/35ab633f1daa60062a802582d5c8649b2f3ab774/sources/9f728891283e236d397bbcb350b02ca0f589c50b6f0b3590bcadf0285dde3147.html). Method: Count of the departments listed on the Improve Detroit Issues dataset page on DetroitData, the City of Detroit's open data catalog (DWSD, DPD, GSD, BSEED, DPW, PLA, PDD, Demolition, CRIO, DDOT); the technology department, which administers the system, is listed separately and not counted. Caveats: The page says which department handles potholes only implicitly (public works is among those listed). It gives no count of requests; the data files it links were not archived. Counts from them would measure how much residents report, not road condition.

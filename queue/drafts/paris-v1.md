---
slug: paris
city: Paris
version: 1
drafted: 2026-12-13
ledger: claims.yaml
---
# Paris: potholes and pavement condition

## Summary

Paris publishes no measure of the condition of its streets in the sources fetched, and the national audit court says the city lacks a complete diagnosis of the condition of its ring road's roadway. What the city does publish is how many problems residents report through its Dans Ma Rue app. In the latest year the road services handled 62,598 requests[^1] from the app, and 6.1 per cent[^2] of them concerned the roadway. These are counts of reports and do not measure the streets.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Residents report problems in public space through Dans Ma Rue, an app the city launched in 2014 that sends each report to the service responsible. The road and transport directorate summarizes those reports each year in a one-page section of the city's annual activity report. The reports are also published record by record as an open dataset, on the city's own portal and on the national portal data.gouv.fr; this dossier uses only the city's published totals. The Cour des comptes, the national audit court, reviewed road policy across the Ile-de-France region in a report published in September 2025.

## What the pavement survey measures

No pavement condition survey or index for the city's streets was found. The Cour des comptes report says that for the boulevard périphérique, the ring road the city owns, Paris has no complete diagnosis of the roadway's surface or structure. It reports that the city acquired a computer-aided road management tool and ran a survey whose data had yet to be put to use, and that the city plans resurfacing on a theoretical renewal cycle rather than on the roads' measured condition. The court adds that, given the age of the surface layers, the roadway is likely in poor condition, all else equal; that is the court's inference, not a measurement.

## What residents reported

| Measure | Figure |
|---|---|
| Dans Ma Rue reports handled by the road services, latest year | 62,598 requests[^1] |
| Share of those about the roadway, latest year | 6.1 per cent[^2] |
| Roadway reports, earlier year with counts by category | 4,206 requests about the roadway[^3] |

The roadway category (Chaussée) covers any defect in the carriageway, so it includes potholes but is not limited to them. The road services' total also takes in street furniture, lighting, signs, works sites and other categories. The city's own page says raw counts should be weighed against each district's area and population. Because these figures record what residents chose to report, they do not indicate the condition of the streets and are not compared with any other city.

## Spending and repair performance

The Cour des comptes report states the city's road spending for one year, split between operating and investment budgets and with the ring road shown apart. Those figures are in euros, and euro amounts are held back from this dossier until its checks can carry them. No pothole repair count or repair time was found.

## What could not be found

- **Condition.** No pavement condition survey or index for the city's streets.
- **Pothole reports.** The published totals do not separate potholes from other roadway defects; the city's open dataset may allow a count by type, which a later run could take as an aggregate.
- **Repairs.** No count of potholes repaired and no repair times.
- **Spending.** The audit court's spending figures are held back until euro amounts can be carried.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [23f86f3](https://github.com/patwater/pothole-portolan-worker/tree/23f86f3b9a1f2121bb0d836d6e161e31396a503b) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/cities/paris/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/cities/paris/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/scripts/extract_paris.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/scripts/assess_paris.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_paris.py` and `python3 -I scripts/assess_paris.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Dans Ma Rue, anomalies signalées (dataset). <https://www.data.gouv.fr/datasets/dans-ma-rue-anomalies-signalees>, retrieved 2026-12-13, archived copy [sources/84d9119114a73af2d2bdad4b709a69ecf86f041802423a19eacb329e15bff14e.html](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/sources/84d9119114a73af2d2bdad4b709a69ecf86f041802423a19eacb329e15bff14e.html).
- Dans Ma Rue dataset information. <https://www.data.gouv.fr/datasets/dans-ma-rue-anomalies-signalees/informations>, retrieved 2026-12-13, archived copy [sources/bd82742c5ea5e19d2b4388dd83978be5a642a5d63c65dd731f15a5de2d348161.html](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/sources/bd82742c5ea5e19d2b4388dd83978be5a642a5d63c65dd731f15a5de2d348161.html).
- Plan de voirie, chaussées (dataset discussion page). <https://www.data.gouv.fr/datasets/plan-de-voirie-chaussees/discussions>, retrieved 2026-12-13, archived copy [sources/4c0b38fd9e5f8e30c2d92e2628fdfd9a5fd48ea6bc78262208c2219427b89eed.html](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/sources/4c0b38fd9e5f8e30c2d92e2628fdfd9a5fd48ea6bc78262208c2219427b89eed.html).
- Rapport d'activité 2023, DansMaRue pages. <https://cdn.paris.fr/paris/2024/12/12/paris_ra2023-dans-ma-rue-1-page-08-10-copie-OTCQ.pdf>, retrieved 2026-12-13, archived copy [sources/9300dfa12c3f8ea9d509abd6d6079c2f50c21f74302f29d14ed27a81d1e5dfe1.pdf](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/sources/9300dfa12c3f8ea9d509abd6d6079c2f50c21f74302f29d14ed27a81d1e5dfe1.pdf).
- Rapport d'activité 2022, DansMaRue pages. <https://cdn.paris.fr/paris/2023/11/21/paris_ra2022-dans-ma-rue-1-page-14-11-copie-dWYF.pdf>, retrieved 2026-12-13, archived copy [sources/6b3caafb9b2277e95670c3b932169a082b7b2356c64dac8dde5c2a9c5ebf33b5.pdf](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/sources/6b3caafb9b2277e95670c3b932169a082b7b2356c64dac8dde5c2a9c5ebf33b5.pdf).
- Problème de voirie, qui prévenir ?. <https://www.paris.fr/dansmarue>, retrieved 2026-12-13, archived copy [sources/d3c44d3554411d4a6a4e1ec114b34c1909b3a4de926a44fb5057e9820fe869db.html](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/sources/d3c44d3554411d4a6a4e1ec114b34c1909b3a4de926a44fb5057e9820fe869db.html).
- Politique routière en Ile-de-France (September 2025). <https://www.ccomptes.fr/sites/default/files/2025-09/20250926-Politique-routiere-Ile-de-France.pdf>, retrieved 2026-12-13, archived copy [sources/2f6c074e02d0a1eaba09b04c722cb634fdf6e4dcc39ad945f8027f9f37869f12.pdf](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/sources/2f6c074e02d0a1eaba09b04c722cb634fdf6e4dcc39ad945f8027f9f37869f12.pdf).
- City document, November 2022. <https://cdn.paris.fr/paris/2022/11/15/93ef57281f2d5b81c4c224954214d740.pdf>, retrieved 2026-12-13, archived copy [sources/be93dc78c659b7166bfa857c7238e58c46d0c9e113a47716d64e17c3999ad71d.pdf](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/sources/be93dc78c659b7166bfa857c7238e58c46d0c9e113a47716d64e17c3999ad71d.pdf).
## Version history

Version 1: first draft, queued for review.

[^1]: Residents of Paris filed 62,598 requests in 2023 through the Dans Ma Rue app that fell to the road services or their partners. Source: <https://cdn.paris.fr/paris/2024/12/12/paris_ra2023-dans-ma-rue-1-page-08-10-copie-OTCQ.pdf>, retrieved 2026-12-13. Archived copy: [sources/9300dfa12c3f8ea9d509abd6d6079c2f50c21f74302f29d14ed27a81d1e5dfe1.pdf](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/sources/9300dfa12c3f8ea9d509abd6d6079c2f50c21f74302f29d14ed27a81d1e5dfe1.pdf). Method: Read from the trend text on the city's 2023 annual report page on Dans Ma Rue, which matches the last bar of the road services series in the chart. Caveats: Reports through Dans Ma Rue, the city's app for problems in public space, are counts of what residents reported, not a measure of the streets; the city's own page says raw counts should be weighed against each district's area and population. The count covers every road service category, from street furniture and lighting to signs and works sites, not only the roadway.

[^2]: In 2023, 6.1 per cent of Dans Ma Rue requests handled by the road services in Paris were about the roadway (Chaussée). Source: <https://cdn.paris.fr/paris/2024/12/12/paris_ra2023-dans-ma-rue-1-page-08-10-copie-OTCQ.pdf>, retrieved 2026-12-13. Archived copy: [sources/9300dfa12c3f8ea9d509abd6d6079c2f50c21f74302f29d14ed27a81d1e5dfe1.pdf](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/sources/9300dfa12c3f8ea9d509abd6d6079c2f50c21f74302f29d14ed27a81d1e5dfe1.pdf). Method: Read from the category chart on the city's 2023 annual report page on Dans Ma Rue, row 'Chaussée'. Caveats: Reports through Dans Ma Rue, the city's app for problems in public space, are counts of what residents reported, not a measure of the streets; the city's own page says raw counts should be weighed against each district's area and population. The 2023 page gives shares only, not counts by category. The roadway category covers any defect in the carriageway, not potholes alone.

[^3]: Residents of Paris filed 4,206 requests about the roadway (Chaussée) through the Dans Ma Rue app in 2021, among reports handled by the road services. Source: <https://cdn.paris.fr/paris/2022/11/15/93ef57281f2d5b81c4c224954214d740.pdf>, retrieved 2026-12-13. Archived copy: [sources/be93dc78c659b7166bfa857c7238e58c46d0c9e113a47716d64e17c3999ad71d.pdf](https://github.com/patwater/pothole-portolan-worker/blob/23f86f3b9a1f2121bb0d836d6e161e31396a503b/sources/be93dc78c659b7166bfa857c7238e58c46d0c9e113a47716d64e17c3999ad71d.pdf). Method: Read from the category chart on the city's 2021 annual report page on Dans Ma Rue, row 'Chaussée'; its share of the road services' total on the same page was recomputed and matches the rounded percentage shown. Caveats: Reports through Dans Ma Rue, the city's app for problems in public space, are counts of what residents reported, not a measure of the streets; the city's own page says raw counts should be weighed against each district's area and population. The roadway category covers any defect in the carriageway, not potholes alone. The total handled by the road services that year was 55,937. The archived file is titled for a 2020 cycling page, though its contents are the 2021 Dans Ma Rue page.

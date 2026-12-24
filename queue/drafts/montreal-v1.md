---
slug: montreal
city: Montreal
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Montreal: potholes and pavement condition

## Summary

Montreal publishes more pothole and pavement data than most cities, as open datasets of pavement condition surveys, of mechanised pothole filling and of 311 requests, but none of the files themselves could be read for this dossier, because the servers that hold them refused this project's fetcher under their robots.txt rules. What remains are the city's own statements about its programs. It puts its yearly pothole repairs at 120,000 to 200,000 potholes repaired a year on the arterial network (city's stated range)[^1], on the arterial network alone, and its condition dataset lists 6 pavement survey campaigns[^2] carried out by instrumented vehicles. No condition score, request count for potholes or spending figure could be archived, and a request count would not measure the pavement in any case.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. The sources are in French; the methods are given in English.

## Data regime

Montreal's regime is an open data portal. The city publishes its datasets on its own portal and mirrors them on Données Québec, the provincial portal, which is where the catalog pages used here were archived. Three datasets matter: the pavement condition indicators from periodic survey campaigns, the GPS log of potholes filled by the central road service's mechanised vehicles, and the 311 requests from 2014 to date. Their catalog pages describe each dataset in detail, but the data files on the city's portal and the provincial portal's data interface both refused this fetcher under robots.txt, so no values could be read. Responsibility is split: the central road infrastructure service runs the mechanised filling, concentrated on the arterial network, while the boroughs manage citizen requests and carry out repairs of their own, each with its own procedures. Request counts from the 311 data would not measure the state of the pavement in any case.

## What the pavement survey measures

Montreal measures pavement condition with survey campaigns by multifunction vehicles, and its condition dataset lists 6 pavement survey campaigns[^2]: the complete network in 2010 and in 2015; the arterial network in 2018 and 2020 and again in 2024; and the local network in 2022. The city follows the provincial municipal affairs ministry's reading of condition. The main indicator is the Pavement Condition Index (PCI), computed from surface distress under the ASTM D6433 standard; the ride indicator, the International Roughness Index (IRI) under ASTM E1926, is optional. The data dictionary gives each surveyed street segment a PCI value, an interpretation of that value that depends on the road's place in the hierarchy, an IRI value and its interpretation, the segment's length and the survey date.

No index value could be read. The share of the network in each condition class, the mean PCI, the cut-offs between classes and the share of the network covered by each campaign are all in the survey files, which were refused, so this dossier reports no measured condition for Montreal. A 2020 to 2022 condition map in PDF is listed on the catalog page and was not archived.

## What residents reported

No count of pothole requests could be read. The 311 dataset holds requests from 2014 to date, but its files were refused. Its description gives one figure for scale, across every type of request: from an annual average of one million calls, the city creates 750,000 311 requests a year (all request types)[^3], the rest being general questions answered on the spot. It names no year for that average, and it does not single out potholes. The description warns that boroughs record and process requests differently, use categories of their own, and set their own target times, so request counts are not uniform across the city. Counts of requests measure how much residents ask for, which depends on how readily people call, how much they trust the service and who lives where. They do not measure road condition, and they must not be used to compare Montreal with other cities.

## Spending and repair performance

The city's road maintenance page puts the number of potholes it repairs each year at 120,000 to 200,000 potholes repaired a year on the arterial network (city's stated range)[^1]. That is a range with no year attached, and it covers only the arterial network; the boroughs' own repairs are not in it. Holes are cleaned, filled with asphalt mix and compacted. In winter the city uses cold asphalt for urgent but temporary repairs, and hot mix from spring onward.

Since December 2016 the central road infrastructure service has filled potholes with all-in-one mechanised vehicles that log a GPS point at each filling, working first on the arterial network. The published records leave out manual repairs and the boroughs' work, and the raw rows hold duplicates, because a vehicle can fill several nearby holes without moving; a corrected summary table exists but was not archived.

For preventive maintenance, the city seals cracks: those under a threshold of 1.9 centimetres of crack width[^4] get an asphalt and rubber compound, and wider ones cold asphalt mix. Larger repairs are rehabilitation (milling the surface, repairing the base where needed and repaving) or full reconstruction when the water and sewer pipes beneath are badly worn or a major redesign is planned.

No spending, backlog or response time figure was found in the archived sources.

## What could not be found

- **Pavement condition values.** The 2024 arterial, 2022 local and earlier survey files, and the 2020 to 2022 condition map, were refused under robots.txt on the city's portal; schema reads of the same files through the provincial portal's data interface were refused the same way.
- **Pothole request counts.** The 311 files, from 2014 to date, were refused, so requests coded as potholes, and how fast boroughs close them, are unknown; such counts would not measure road condition.
- **Potholes filled by year.** The mechanised filling records for 2016 to 2025 and the corrected summary table (an XLSX) were refused.
- **Spending.** No budget or three-year capital program for road rehabilitation or pothole repair was archived.
- **Audit.** No report of the city's auditor general on road maintenance was archived.
- **Borough repairs.** No figure covers the boroughs' own repair work.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [493c16e](https://github.com/patwater/pothole-portolan-worker/tree/493c16e5a538e8c05a4346ffde4ad37f92d7d66a) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/cities/montreal/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/cities/montreal/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/scripts/extract_montreal.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/scripts/assess_montreal.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_montreal.py` and `python3 -I scripts/assess_montreal.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Demandes de services citoyennes (Requêtes 311). <https://www.donneesquebec.ca/recherche/fr/dataset/vmtl-requete-311>, retrieved 2026-12-13, archived copy [sources/a0ff2c2a11ac7f2bbd1d9baefff3ab6480e3501272e746a0cc7b7e28052cdf94.html](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/sources/a0ff2c2a11ac7f2bbd1d9baefff3ab6480e3501272e746a0cc7b7e28052cdf94.html).
- Requêtes 3-1-1 (2022 à ce jour). <https://donnees.montreal.ca/fr/dataset/requete-311/resource/2cfa0e06-9be4-49a6-b7f1-ee9f2363a872>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Requêtes 3-1-1 (archives 2019 à 2021). <https://donnees.montreal.ca/dataset/requete-311/resource/dbfc05f8-b939-4639-ae52-2e77f738e43f>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Travaux de colmatage mécanisé de nid-de-poule des chaussées. <https://www.donneesquebec.ca/recherche/fr/dataset/vmtl-refection-de-chaussee-par-remplissage-mecanise-de-nid-de-poule>, retrieved 2026-12-13, archived copy [sources/3a2826d3cc766ff0735389d6cf544f32391060f26a0bacda2deadec5b558d881.html](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/sources/3a2826d3cc766ff0735389d6cf544f32391060f26a0bacda2deadec5b558d881.html).
- Tableau récapitulatif de bilan (filling works). <https://www.donneesquebec.ca/recherche/dataset/vmtl-refection-de-chaussee-par-remplissage-mecanise-de-nid-de-poule/resource/160c672d-337f-428e-8eff-e4db7510dda1>, retrieved 2026-12-13, archived copy [sources/e5f1263bd55bc7851bf42a904a7dfeaaef0cf0a50397d5b3e8a20e6c1d8963f6.html](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/sources/e5f1263bd55bc7851bf42a904a7dfeaaef0cf0a50397d5b3e8a20e6c1d8963f6.html).
- Indicateurs de condition des chaussées du réseau routier. <https://www.donneesquebec.ca/recherche/dataset/vmtl-condition-chaussees-reseau-routier>, retrieved 2026-12-13, archived copy [sources/69a268abe41b2b9f1baa725bb6dc34bbde51ccfee8eba222af573a605fabf958.html](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/sources/69a268abe41b2b9f1baa725bb6dc34bbde51ccfee8eba222af573a605fabf958.html).
- Entretenir les chaussées toute l'année. <https://montreal.ca/articles/entretenir-les-chaussees-toute-lannee-20383>, retrieved 2026-12-13, archived copy [sources/5bdca3c104382a6cb241cddbd6c3da17f3430b60c7beab4a95078054858eda16.html](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/sources/5bdca3c104382a6cb241cddbd6c3da17f3430b60c7beab4a95078054858eda16.html).
- Données Québec datastore: 311 requests (2022 to date), field list and row total. <https://www.donneesquebec.ca/recherche/api/3/action/datastore_search?resource_id=2cfa0e06-9be4-49a6-b7f1-ee9f2363a872&limit=0>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Données Québec datastore: 2024 pavement survey, arterial network (RAAV), field list and row total. <https://www.donneesquebec.ca/recherche/api/3/action/datastore_search?resource_id=2aae14e0-62c0-40b3-89f6-d865cda158e2&limit=0>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Données Québec datastore: 2022 pavement survey, local network, field list and row total. <https://www.donneesquebec.ca/recherche/api/3/action/datastore_search?resource_id=832ffd3b-edc9-4354-a43e-4d696de9d3c5&limit=0>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Données Québec datastore: 2020 mechanised pothole filling works, field list and row total. <https://www.donneesquebec.ca/recherche/api/3/action/datastore_search?resource_id=1fd93da8-08bc-4ff3-a233-2917eaeab6c6&limit=0>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
## Version history

Version 1: first draft, queued for review.

[^1]: Montreal says it repairs between 120,000 and 200,000 potholes a year on its arterial network alone, according to the city's road maintenance page (updated February 2023). Source: <https://montreal.ca/articles/entretenir-les-chaussees-toute-lannee-20383>, retrieved 2026-12-13. Archived copy: [sources/5bdca3c104382a6cb241cddbd6c3da17f3430b60c7beab4a95078054858eda16.html](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/sources/5bdca3c104382a6cb241cddbd6c3da17f3430b60c7beab4a95078054858eda16.html). Method: Read from the road maintenance page: 'Chaque année, la Ville répare entre ... et ... nids-de-poule uniquement sur le réseau artériel.' The value is the low end of the stated range. Caveats: A range stated by the city, not a count for any one year, and limited to the arterial network; the boroughs' own repairs on local streets are not included.

[^2]: Montreal's pavement condition dataset lists 6 survey campaigns by multifunction vehicle from 2010 to 2024: two of the complete network, three of the arterial network and one of the local network. Source: <https://www.donneesquebec.ca/recherche/dataset/vmtl-condition-chaussees-reseau-routier>, retrieved 2026-12-13. Archived copy: [sources/69a268abe41b2b9f1baa725bb6dc34bbde51ccfee8eba222af573a605fabf958.html](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/sources/69a268abe41b2b9f1baa725bb6dc34bbde51ccfee8eba222af573a605fabf958.html). Method: Count of the campaigns listed in the description of the 'Indicateurs de condition des chaussées du réseau routier' dataset on Données Québec (2024 arterial, 2022 local, 2020 and 2018 arterial, 2015 and 2010 complete network). Caveats: The page says campaigns are run from time to time ('ponctuellement') and lists those of recent years, so earlier campaigns may exist. It names the index (PCI under ASTM D6433, with IRI as an option) but gives no index values, scale cut-offs or share of the network surveyed.

[^3]: Montreal's 311 dataset description says that from an annual average of one million calls, 750,000 requests of all types are created; the rest are general questions answered on the spot. Source: <https://www.donneesquebec.ca/recherche/fr/dataset/vmtl-requete-311>, retrieved 2026-12-13. Archived copy: [sources/a0ff2c2a11ac7f2bbd1d9baefff3ab6480e3501272e746a0cc7b7e28052cdf94.html](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/sources/a0ff2c2a11ac7f2bbd1d9baefff3ab6480e3501272e746a0cc7b7e28052cdf94.html). Method: Read from the description of the 'Demandes de services citoyennes (Requêtes 311)' dataset on Données Québec: 'Pour une moyenne annuelle d'un million d'appels, 750 000 demandes sont créées.' No year is given for the average. Caveats: Covers every kind of 311 request, not potholes alone, and is given for the phone channel; the years behind the average are not stated. Boroughs record and process requests differently. It counts what residents ask for and does not measure road condition.

[^4]: Montreal's road maintenance page (updated February 2023) says cracks narrower than 1.9 centimetres are sealed with an asphalt and rubber compound, and wider ones with cold asphalt mix. Source: <https://montreal.ca/articles/entretenir-les-chaussees-toute-lannee-20383>, retrieved 2026-12-13. Archived copy: [sources/5bdca3c104382a6cb241cddbd6c3da17f3430b60c7beab4a95078054858eda16.html](https://github.com/patwater/pothole-portolan-worker/blob/493c16e5a538e8c05a4346ffde4ad37f92d7d66a/sources/5bdca3c104382a6cb241cddbd6c3da17f3430b60c7beab4a95078054858eda16.html). Method: Read from the crack sealing paragraph of the road maintenance page: 'Les petites fissures, d'une largeur inférieure à 1,9 centimètre (¾ pouce), sont réparées avec un enduit composé d'asphalte et de caoutchouc et les fissures plus grandes avec un mélange d'asphalte froid.' Caveats: A practice described by the city as preventive maintenance; the page gives no figure for how many kilometres of cracks are sealed each year.

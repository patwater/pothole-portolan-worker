---
slug: buenos-aires
city: Buenos Aires
version: 1
drafted: 2026-12-13
ledger: claims.yaml
---
# Buenos Aires: potholes and pavement condition

## Summary

In the sources fetched, Buenos Aires publishes no measure of the condition of its streets. The one pavement figure found is a count of complaints: the city statistics office reports that residents lodged 12,098 requests about pavement and streets[^1] in its year of study. That count shows how often residents complained and does not measure the streets; the office itself warns that it does not necessarily follow their deterioration. No condition survey, pothole repair figure or road maintenance budget was found.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Residents of Buenos Aires lodge complaints and queries through the city's single citizen service system, by a phone line, the web, a phone app or the offices of the comunas. The city statistics office has published reports built from those records, and the city runs a large open data portal, Buenos Aires Data. The portal's own guide says its API is a CKAN catalog without a datastore, so any complaints dataset there would be read as a file. The city audit office's review of the portal concerns its systems and gives no pavement figures. No pavement management report was found.

## What the pavement survey measures

No pavement condition survey or index for Buenos Aires was found in the sources fetched.

## What residents reported

The statistics office's report on complaints about the public way lists 12,098 requests about pavement and streets[^1], one row of a table of complaints by service. Potholes are not separated from other complaints about pavement and streets, and the office marks the data provisional. The office notes that greater knowledge of and access to the complaint system can raise the count, so a change in it would not indicate whether the streets got better or worse.

## Spending and repair performance

No figure for road maintenance spending, pothole repairs or repair times was found in the sources fetched. The city's pothole works page and its road complaints page could not be fetched.

## What could not be found

- **Condition.** No pavement condition survey or index.
- **A complaints dataset.** The open data portal was not searched for the citizen contacts dataset; a later Discover could look for it. Complaint counts would not measure the streets in any case.
- **Repairs and spending.** No pothole repair count, repair time or road maintenance budget.
- **Recent years.** The only pavement figure found is from the statistics office's report on one year, published in 2017.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [6aacf41](https://github.com/patwater/pothole-portolan-worker/tree/6aacf41f1a7f28a503bb8c00a278934d96ac79b9) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/cities/buenos-aires/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/cities/buenos-aires/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/scripts/extract_buenos_aires.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/scripts/assess_buenos_aires.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_buenos_aires.py` and `python3 -I scripts/assess_buenos_aires.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- BA Data, administración pública group. <https://data.buenosaires.gob.ar/id/group/administracion-publica>, retrieved 2026-12-13, archived copy [sources/61de9fa407ae0fb840b63c0dc7b868dd7e9acf5d9f16698e7303c2773eaf346e.html](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/sources/61de9fa407ae0fb840b63c0dc7b868dd7e9acf5d9f16698e7303c2773eaf346e.html).
- BA Data API usage guide (November 2026). <https://buenosaires.gob.ar/sites/default/files/2026-11/BA_Data_API_Guia_Uso_GCBA_estilo_institucional.pdf>, retrieved 2026-12-13, archived copy [sources/a4515456bc55be8e042a3a012242850b094ee75361e487d6c852f3bd4b686742.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/sources/a4515456bc55be8e042a3a012242850b094ee75361e487d6c852f3bd4b686742.pdf).
- Bacheos en la Ciudad. <https://buenosaires.gob.ar/gcaba_historico/trabajos-en-las-calles-de-la-ciudad/bacheos-en-la-ciudad>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Denuncias viales. <https://buenosaires.gob.ar/denuncias-viales>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Informe de resultados 1178 (2017). <https://www.estadisticaciudad.gob.ar/eyc/wp-content/uploads/2017/08/ir_2017_1178.pdf>, retrieved 2026-12-13, archived copy [sources/8a75579648cae35fce90f1fc341f89a0e33b42a74952d7eaa1aac7cbcc5b56f2.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/sources/8a75579648cae35fce90f1fc341f89a0e33b42a74952d7eaa1aac7cbcc5b56f2.pdf).
- Informe de resultados 520 (2012). <https://estadisticaciudad.gob.ar/eyc/wp-content/uploads/2015/04/ir_2012_520.pdf>, retrieved 2026-12-13, archived copy [sources/4bc738354e94573d4f87184ca61348326382432d3883e20cedeb7a9f2b17bedf.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/sources/4bc738354e94573d4f87184ca61348326382432d3883e20cedeb7a9f2b17bedf.pdf).
- Informe 2161, Buenos Aires Data (October 2022). <https://agcba.gov.ar/docs/inf-20221018_2161---BUENOS-AIRES-DATA..pdf>, retrieved 2026-12-13, archived copy [sources/6ce46352be2ad6c6ec595d2e619df18728978f17fc6d77429951188b8fc42f1e.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/sources/6ce46352be2ad6c6ec595d2e619df18728978f17fc6d77429951188b8fc42f1e.pdf).
- SGCBA Informe 58 (2023). <https://buenosaires.gob.ar/sites/default/files/2024-07/IF-2023-37125176-GCABA-SGCBA%20Informe%20N%C2%B0%2058-SGCBA-23.pdf>, retrieved 2026-12-13, archived copy [sources/15a8f3f4872eb74e1512da45e4b615cf54287b5db31af2e809a4498552162548.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/sources/15a8f3f4872eb74e1512da45e4b615cf54287b5db31af2e809a4498552162548.pdf).
- El centro porteño, el lugar más afectado por los baches (La Nación). <https://lanacion.com.ar/buenos-aires/el-centro-porteno-el-lugar-mas-afectado-por-los-baches-nid1995806>, retrieved 2026-12-13, archived copy [sources/c1e561330715a75aa1170a3fe665346935a6294df3d6541ffab13d62a76cdb6d.html](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/sources/c1e561330715a75aa1170a3fe665346935a6294df3d6541ffab13d62a76cdb6d.html).
- Villa Devoto, el barrio porteño con más reclamos (La Nación). <https://lanacion.com.ar/buenos-aires/villa-devoto-el-barrio-porteno-con-mas-reclamos-nid1733185>, retrieved 2026-12-13, archived copy [sources/08102c0e00ff6e5536debcf1dfc4b01efab8861d5d74a35907b9c3b18483970b.html](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/sources/08102c0e00ff6e5536debcf1dfc4b01efab8861d5d74a35907b9c3b18483970b.html).
## Version history

Version 1: first draft, queued for review.

[^1]: Buenos Aires residents lodged 12,098 requests about pavement and streets (Pavimento/calle) in 2016, according to the city statistics office's report on complaints about the public way. Source: <https://www.estadisticaciudad.gob.ar/eyc/wp-content/uploads/2017/08/ir_2017_1178.pdf>, retrieved 2026-12-13. Archived copy: [sources/8a75579648cae35fce90f1fc341f89a0e33b42a74952d7eaa1aac7cbcc5b56f2.pdf](https://github.com/patwater/pothole-portolan-worker/blob/6aacf41f1a7f28a503bb8c00a278934d96ac79b9/sources/8a75579648cae35fce90f1fc341f89a0e33b42a74952d7eaa1aac7cbcc5b56f2.pdf). Method: Read from Cuadro 1 of the report (complaints about the public way by service, 2016), row 'Pavimento/calle'; its share of the table total was recomputed and matches the stated percentage. Caveats: A count of complaints lodged through the city's single citizen service system, not a measure of the streets; the report itself says changes in the count are not necessarily linked to deterioration. Pavement and street made up 4.5 per cent of 266,156 complaints about the public way that year. Potholes are not separated from other pavement complaints, and the report marks the data provisional.

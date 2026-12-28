---
slug: lima
city: Lima
version: 1
drafted: 2026-12-28
ledger: claims.yaml
---
# Lima: potholes and pavement condition

## Summary

In the sources fetched, no public body publishes a measure of Lima's pavement, a count of residents' pothole reports, or a repair standard. What exists is oversight and press reporting. The national ombudsman has publicly asked the Metropolitan Municipality to repair damaged metropolitan roads in northern Lima, and the state news agency reports a national audit of one 2018 pavement contract, carried out in 14 interventions on metropolitan roads[^1], that found substandard materials and structural failures.

Lima's public record is thin. Three of the ten sources listed could not be retrieved, one archived as a bot-verification page with no content, and the figures that were found are mostly peso amounts that this version holds back.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Responsibility for Lima's streets is split. The Municipalidad Metropolitana de Lima (MML) looks after the metropolitan road network, partly through its company EMAPE, which manages expressways and road works, while the district municipalities look after local streets. No road condition survey, road asset inventory or open dataset of street reports was found for the MML or EMAPE.

The public record comes from three kinds of source. The first is oversight. The Contraloría General de la República audits individual contracts, and the Defensoría del Pueblo, the national ombudsman, inspects and calls for repairs. The second is the press, which reports council decisions and audit findings. The third is a citizen observatory, Lima Cómo Vamos, which surveys residents' satisfaction each year.

## What the pavement survey measures

No engineering survey of Lima's pavement was found, so no condition index, scale, survey year or coverage can be given.

The nearest thing to a condition record is qualitative. In a press note dated April 2025, the Defensoría del Pueblo's office for northern Lima said metropolitan roads in Independencia, San Martín de Porres, Comas, Los Olivos and Carabayllo were in a dangerous state, describing deep holes at major intersections and stretches where the asphalt had gone. It asked the MML not to postpone maintenance and repair works. The note names locations but gives no count or measurement, so it is a record of an inspection visit, not a survey.

## What residents reported

No count of residents' reports about potholes or road damage was found, for the MML, EMAPE or any district municipality.

Lima Cómo Vamos asks residents of Lima and Callao each year how satisfied they are with the state of their streets and plazas, on a scale of 1 to 5, in a household survey carried out by the polling firm DATUM. Its 2023 and 2024 reports were fetched. The answers record how residents feel, which is neither a count of reports nor a measure of the pavement, and this ledger has no category for perception surveys yet, so their figures are not given here.

## Spending and repair performance

The state news agency Andina reports a Contraloría compliance audit of a pavement service that EMAPE contracted for metropolitan roads in 2018. The service was carried out in 14 interventions on metropolitan roads[^1] on metropolitan roads in several districts. According to Andina, the audit found that the work had been signed off although the contractor had not carried out the required quality tests and had used materials outside the specification, and that interventions in La Molina and Santa Anita showed structural failures such as fatigue cracking and rutting. The audit was sent to the municipality for legal and disciplinary action. This is a count of the works in one contract, from a news report of the audit, not a measure of EMAPE's whole programme.

The weekly Caretas reports that the Metropolitan Council approved in 2026 a transfer to EMAPE for maintenance of the Panamericana Norte, the Panamericana Sur and the Ramiro Prialé expressway, after the former toll-road concessionaire withdrew. The mayor is quoted saying the money comes from that concessionaire's performance bond rather than the ordinary municipal budget. Andina and Caretas give the company's name differently, which may reflect a change of name.

No repair target, measured repair time or backlog figure was found.

## What could not be found

- **Spending figures.** The audited contract's amount, the loss the audit found and the 2026 transfer are given in Peruvian soles. They are recorded in the working notes but held back from this version, because the ledger's unit check does not yet accept soles. No MML or EMAPE budget line for road maintenance was archived.
- **Budget and plan documents.** The Congress budget committee's summary for Lima Metropolitana, a Congress oversight session on the MML's bond issue, and the metropolitan urban development plan (PLANMET) all returned "not found" when fetched.
- **A spending analysis.** The Mesa de Concertación's analysis of public spending in Lima Metropolitana from 2020 to 2023 archived as a bot-verification page with no content.
- **The audit report itself.** Only Andina's account of the Contraloría audit was archived, not the report.
- **A condition survey.** No pavement condition index, roughness survey or road inventory for the metropolitan network was found.
- **Residents' reports.** No count of pothole or road damage reports was found. Such a count would not measure the roads in any case.
- **Perception figures.** The Lima Cómo Vamos satisfaction shares were found but not recorded, for want of a ledger category for perception.
- **Repair performance.** No repair standard, response time or backlog was found.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [f375728](https://github.com/patwater/pothole-portolan-worker/tree/f375728aaca8549c23ee71c7a54e2866f7efb6ab) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/cities/lima/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/cities/lima/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/scripts/extract_lima.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/scripts/assess_lima.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_lima.py` and `python3 -I scripts/assess_lima.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Defensoría del Pueblo press note 086-2025 on metropolitan roads in Lima Norte. <https://www.defensoria.gob.pe/wp-content/uploads/2025/04/NP-086-2025.pdf>, retrieved 2026-12-28, archived copy [sources/60c23f0c1fd47ff0f16a18849f4cd13f6cf0df702e899b96df7096ad84e69159.pdf](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/sources/60c23f0c1fd47ff0f16a18849f4cd13f6cf0df702e899b96df7096ad84e69159.pdf).
- Congress oversight committee session on the Metropolitan Municipality's bond issue, May 2024. <https://www.congreso.gob.pe/Docs/comisiones2023/Fiscalizacion/files/se020bonosmml.06.05.2024.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Congress budget committee summary for Lima Metropolitana. <https://www.congreso.gob.pe/Docs/comisiones2024/Presupuesto/files/pagina_web/regiones/lima_metropolitana/lima_metropolitana_-_16.01.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Public spending in Lima Metropolitana 2020 to 2023. <https://intranet.mesadeconcertacion.org.pe/storage/documentos/2025-01-17/doc-gasto-publico-2020-2023-mclcp-lm-vf2024.pdf>, retrieved 2026-12-28, archived copy [sources/0c88a0e92991e895a74f6a568fda26cc1ac9ac07600f2179625f4c1c7936dec6.html](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/sources/0c88a0e92991e895a74f6a568fda26cc1ac9ac07600f2179625f4c1c7936dec6.html).
- Lima Cómo Vamos 2024 survey. <https://www.limacomovamos.org/wp-content/uploads/2025/01/EncuestaLCV2024.pdf>, retrieved 2026-12-28, archived copy [sources/d9c7f377f80eec1e67505c37828727e290abfb9cfd227da298619ba7c04d2957.pdf](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/sources/d9c7f377f80eec1e67505c37828727e290abfb9cfd227da298619ba7c04d2957.pdf).
- Lima Cómo Vamos 2023 survey. <https://www.limacomovamos.org/wp-content/uploads/2024/01/EncuestaLCV2023.pdf>, retrieved 2026-12-28, archived copy [sources/793e4e4905fb1ab5238bb548c5bb4445b5426a466da9daa39c6eef432e1c3137.pdf](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/sources/793e4e4905fb1ab5238bb548c5bb4445b5426a466da9daa39c6eef432e1c3137.pdf).
- Metropolitan Urban Development Plan for Lima (PLANMET), as filed with Congress. <https://www.congreso.gob.pe/Docs/comisiones2022/Descentralizacion/files/planmet_1910-comprimido.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Contraloría finds loss of more than S/ 1.5 million in works contracted by EMAPE. <https://andina.pe/agencia/noticia-detectan-perjuicio-mas-s-15-mllns-obras-contratadas-emape-774035.aspx>, retrieved 2026-12-28, archived copy [sources/6a19413eac2380e9ef8436bfb329df9397c4bc6bbd25e5c0dc7fdcb17c6f55e6.html](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/sources/6a19413eac2380e9ef8436bfb329df9397c4bc6bbd25e5c0dc7fdcb17c6f55e6.html).
- Lima transfers S/ 134 million to EMAPE for road maintenance. <https://caretas.pe/?p=791116>, retrieved 2026-12-28, archived copy [sources/561415436f50ae2b61ef8ba7f22e47f3025983ee914091910d410a12a5498f92.html](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/sources/561415436f50ae2b61ef8ba7f22e47f3025983ee914091910d410a12a5498f92.html).
- Streets in Lima and Callao have had no maintenance for years. <https://www.expreso.com.pe/actualidad/pistas-y-veredas-en-lima-y-callao-no-reciben-mantenimiento-desde-hace-anos-ademas-de-estar-abandonadas-ocasionan-accidentes-y-deterioro-de-vehiculos-mtc-noticia/1229238/>, retrieved 2026-12-28, archived copy [sources/5b69e4f747a30fbad704ec149795d019612a7116b5ac79494f840fb8680a3a26.html](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/sources/5b69e4f747a30fbad704ec149795d019612a7116b5ac79494f840fb8680a3a26.html).
## Version history

Version 1: first draft, queued for review.

[^1]: A 2018 pavement service contracted by EMAPE for metropolitan roads in Lima was carried out in 14 interventions, according to the state news agency's report of a Contraloría compliance audit covering 2018. Source: <https://andina.pe/agencia/noticia-detectan-perjuicio-mas-s-15-mllns-obras-contratadas-emape-774035.aspx>, retrieved 2026-12-28. Archived copy: [sources/6a19413eac2380e9ef8436bfb329df9397c4bc6bbd25e5c0dc7fdcb17c6f55e6.html](https://github.com/patwater/pothole-portolan-worker/blob/f375728aaca8549c23ee71c7a54e2866f7efb6ab/sources/6a19413eac2380e9ef8436bfb329df9397c4bc6bbd25e5c0dc7fdcb17c6f55e6.html). Method: Read from the Andina report: 'se efectuó en ... intervenciones que comprenden vías metropolitanas'. The report names the audit as Informe de Auditoría de Cumplimiento N° 044-2019-2-0434-AC. Caveats: Reported by a news outlet, not read from the audit report or council record itself. One contract of one year, not EMAPE's whole programme. The audit found that the contractor skipped quality tests and used materials outside the specification, and that interventions in two districts showed structural failures.

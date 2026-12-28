---
slug: oslo
city: Oslo
version: 1
drafted: 2026-12-28
ledger: claims.yaml
---
# Oslo: potholes and pavement condition

## Summary

Little about Oslo's potholes could be read from the sources fetched. The city's road agency says holes in the asphalt are patched continuously, when conditions allow (the stated practice for patching holes in the asphalt)[^1], and a municipal audit records that road operation and maintenance is tendered in 4 contract areas[^2]. No pavement condition measure, no count of residents' reports, no repair target or measured repair time and no count of repairs was found.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Oslo's municipal roads are run by Bymiljøetaten, the city's agency for urban environment, which tenders their day-to-day operation and maintenance to contractors and follows up the deliveries. Residents report holes in the road through a form the agency links from its resurfacing page and its road works pages. Kommunerevisjonen, the municipal audit office, has reviewed winter operation of the road network, the coordination of excavation in streets and access for people with disabilities, but in the sources fetched its findings appear only as summaries in words on each report's landing page. Statistics Norway publishes standardised transport accounts for every municipality through KOSTRA, but the page fetched gives national averages, not Oslo's own figures, and says KOSTRA transport does not cover Oslo's districts.

The sources most likely to hold numbers were not available: the benchmarking pages of the ten largest municipalities and the national road administration's estimates of the county road maintenance backlog, which matter because Oslo is both a municipality and a county, were refused to the bot by the sites' robots rules. The agency's annual report and the full audit reports sit behind links that were not fetched.

## What the pavement survey measures

No pavement condition survey of Oslo's streets was found in the sources fetched, so nothing can be said here about the state of the pavement.

## What residents reported

No count of residents' reports of holes in the road was found. The agency's form for reporting holes exists, but no statistics on its use were fetched. Any count that does appear later would measure how much residents report, which depends on how readily people use the form, how much they trust it and who lives where. It would not measure the state of the streets.

## Spending and repair performance

| Measure | Figure |
|---|---|
| Stated practice for patching holes in the asphalt | continuously, when conditions allow (the stated practice for patching holes in the asphalt)[^1] |
| Contract areas for road operation and maintenance, stated in 2019 | 4 contract areas[^2] |

The patching practice is a statement on the agency's page, not a target in days, and no measured repair time was found. The same page says many actors resurface municipal roads, including after excavation, and that the tram operator resurfaces tram tracks. The 2019 audit landing page also gives the agency's budget for winter operation, ploughing and gritting, for two years; those figures are in kroner and are held until the dossier's checks accept amounts in that currency.

## What could not be found

- **Pavement condition.** No condition survey of Oslo's streets was among the sources fetched.
- **Maintenance backlog.** The national road administration's county road backlog estimate and the counties' own submissions were refused by the site's robots rules.
- **Benchmarking figures.** The benchmarking pages for the ten largest municipalities were refused by the site's robots rules, and the Statistics Norway page gives no Oslo figures.
- **Residents' reports.** No count of reports of holes was found.
- **Repair times and repair counts.** No target in days, no measured repair time and no count of holes patched or area resurfaced was found.
- **Spending.** The only spending figure found, the winter operation budget, is in kroner and is held for now. No road maintenance or resurfacing budget was among the sources fetched.
- **Full reports.** The agency's annual report and the audit office's full reports are linked from pages that were fetched but were not themselves fetched.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [6a182e4](https://github.com/patwater/pothole-portolan-worker/tree/6a182e4f417e6732bf1edfbf5c1c732cf0b06572) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/cities/oslo/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/cities/oslo/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/scripts/extract_oslo.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/scripts/assess_oslo.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_oslo.py` and `python3 -I scripts/assess_oslo.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Rapport 10/2019 Vinterdrift av veinettet. <https://www.oslo.kommune.no/politikk/budsjett-regnskap-og-rapportering/rapporter-fra-kommunerevisjonen/rapport-10-2019-vinterdrift-av-veinettet/>, retrieved 2026-12-28, archived copy [sources/92904f542a9577397e64066a1ef27a3aff6d25cd87cfdb07f5037062b9449537.html](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/sources/92904f542a9577397e64066a1ef27a3aff6d25cd87cfdb07f5037062b9449537.html).
- Rapport 4/2020 Saksbehandling og koordinering av gravearbeider. <https://www.oslo.kommune.no/politikk/budsjett-regnskap-og-rapportering/rapporter-fra-kommunerevisjonen/rapport-4-2020-saksbehandling-og-koordinering-av-gravearbeider/>, retrieved 2026-12-28, archived copy [sources/4a5a8acec4b6c6a4977f31b806ec05f3529bf435773a0569d6341b4a7ffe2710.html](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/sources/4a5a8acec4b6c6a4977f31b806ec05f3529bf435773a0569d6341b4a7ffe2710.html).
- Rapport 8/2026 Oppfølging etter rapport 15/2023, Fremkommelighet for personer med funksjonsnedsettelser. <https://www.oslo.kommune.no/politikk/budsjett-regnskap-og-rapportering/rapporter-fra-kommunerevisjonen/rapport-8-2026-oppfolging-etter-rapport-15-2023-fremkommelighet-for-personer-med-funksjonsnedsettelser/>, retrieved 2026-12-28, archived copy [sources/edde73761699dbe82487c29241cfbcdeed5a3981edbc52609efaf578a9c717b5.html](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/sources/edde73761699dbe82487c29241cfbcdeed5a3981edbc52609efaf578a9c717b5.html).
- Planlagt asfaltering. <https://www.oslo.kommune.no/gate-transport-og-parkering/veiarbeid-og-vedlikehold/asfaltering/>, retrieved 2026-12-28, archived copy [sources/2095754ef2d50149b325d36eed738b20b3fe6aec62326deff44de03d51cca51a.html](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/sources/2095754ef2d50149b325d36eed738b20b3fe6aec62326deff44de03d51cca51a.html).
- Veiarbeid og vedlikehold. <https://www.oslo.kommune.no/gate-transport-og-parkering/veiarbeid-og-vedlikehold/>, retrieved 2026-12-28, archived copy [sources/06474d79fb8084356ca5b4a4189eff8b8932f7cde5fd825e6d71451d0af1bb8d.html](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/sources/06474d79fb8084356ca5b4a4189eff8b8932f7cde5fd825e6d71451d0af1bb8d.html).
- Budsjettforslag 2026 og økonomiplan 2026–2029. <https://www.oslo.kommune.no/politikk/budsjett-regnskap-og-rapportering/budsjett-2026/budsjettforslag-2026-og-okonomiplan-2026-2029/>, retrieved 2026-12-28, archived copy [sources/b6486b08d35e95f2c3ae0f62b2236248155987ad9047cf46848dae109aaee438.html](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/sources/b6486b08d35e95f2c3ae0f62b2236248155987ad9047cf46848dae109aaee438.html).
- Årsberetninger og årsrapporter. <https://www.oslo.kommune.no/politikk/budsjett-regnskap-og-rapportering/rapportering/>, retrieved 2026-12-28, archived copy [sources/52c73452433eaca3c0e1fa8d9c160e8861fbaf640def88b07df6d6ec3b697a3f.html](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/sources/52c73452433eaca3c0e1fa8d9c160e8861fbaf640def88b07df6d6ec3b697a3f.html).
- ASSS 2023: Oslo, samferdsel (nøkkeltall og tjenesteprofil). <https://www.ks.no/asss-hjem/arlige-publiseringer/asss-23/artikler/nokkeltall-og-tjenesteprofil/oslo/oslo-samferdsel/>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- ASSS 2024 samlet: Samferdsel. <https://www.ks.no/asss-hjem/arlige-publiseringer/asss-24/artikler/tabeller-og-figurer/asss-samlet/asss-samlet-samferdsel/>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Samferdsel i kommunene (KOSTRA). <https://www.ssb.no/transport-og-reiseliv/statistikker/samf_kostra>, retrieved 2026-12-28, archived copy [sources/ef62cd9c23a5c77563dc3db1b6ceae60985c64c99b7205066a6e6a802a0b6cf0.html](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/sources/ef62cd9c23a5c77563dc3db1b6ceae60985c64c99b7205066a6e6a802a0b6cf0.html).
- NTP 2025–2036, vedlegg 7: Etterslep fylkesvei. <https://www.vegvesen.no/globalassets/fag/fokusomrader/nasjonal-transportplan-ntp/2025-2036/vedlegg-7-etterslep-fv.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
- Fylkeskommunenes innspill om vedlikeholdsetterslep på fylkesvei. <https://www.vegvesen.no/globalassets/fag/fokusomrader/nasjonal-transportplan-ntp/2025-2036/fylkeskommunenes-innspill-om-vedlikeholdsetterslep-pa-fylkesvei.pdf>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
## Version history

Version 1: first draft, queued for review.

[^1]: Oslo's Bymiljøetaten says holes in the asphalt are patched continuously, when conditions allow, on its planned resurfacing page, which links a form for reporting holes that need patching. Source: <https://www.oslo.kommune.no/gate-transport-og-parkering/veiarbeid-og-vedlikehold/asfaltering/>, retrieved 2026-12-28. Archived copy: [sources/2095754ef2d50149b325d36eed738b20b3fe6aec62326deff44de03d51cca51a.html](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/sources/2095754ef2d50149b325d36eed738b20b3fe6aec62326deff44de03d51cca51a.html). Method: Read from the section 'Hva gjør vi med hull i asfalten?' of the page ('Hull i asfaltdekket lappes fortløpende hvis forholdene gjør det mulig'). Caveats: A stated practice, not a target in days and not a measured repair time. The page also notes that many actors resurface municipal roads, including after excavation, and that Sporveien is responsible for tram tracks.

[^2]: Operation and maintenance of Oslo's municipal road network is tendered in 4 contract areas (west, north/east, south/east and the centre), with Bymiljøetaten responsible for following up the contractors, according to the landing page of Kommunerevisjonen's report 10/2019, Vinterdrift av veinettet. Source: <https://www.oslo.kommune.no/politikk/budsjett-regnskap-og-rapportering/rapporter-fra-kommunerevisjonen/rapport-10-2019-vinterdrift-av-veinettet/>, retrieved 2026-12-28. Archived copy: [sources/92904f542a9577397e64066a1ef27a3aff6d25cd87cfdb07f5037062b9449537.html](https://github.com/patwater/pothole-portolan-worker/blob/6a182e4f417e6732bf1edfbf5c1c732cf0b06572/sources/92904f542a9577397e64066a1ef27a3aff6d25cd87cfdb07f5037062b9449537.html). Method: Read from the background section of the audit's landing page; the four areas it names were counted against the number written in words. Caveats: Stated in a 2019 audit; the contracts may have changed since. Covers the municipal road network, not state roads in Oslo.

---
slug: copenhagen
city: Copenhagen
version: 1
drafted: 2026-12-25
ledger: claims.yaml
---
# Copenhagen: potholes and pavement condition

## Summary

Copenhagen inspects its roads and repairs potholes as part of routine upkeep, and residents report holes through the city's Giv et praj app, but the sources archived for this first version publish no pavement condition figure, no count of reports and no repair time. What they do carry comes from two council documents: how the app handles a report, including how far back its public map reaches (14 days of reports shown on the app's public map[^1]), and two figures on road works permits from a council paper of December 2025, which also says plainly that the city's roads are generally worn.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. The sources are in Danish; methods are given in English. What the sources do not say is listed near the end.

## Data regime

Copenhagen's road regime, as far as the archived sources show it, is described in council papers rather than published as data. The Climate, Environment and Technical Administration is responsible for public roads. Its December 2025 paper for the council's Climate, Environment and Technical Committee says the administration must keep public roads in the state that the kind and volume of traffic require, and that it therefore carries out main inspections and routine inspections of road condition and repairs defects such as potholes and worn asphalt. The most worn stretches are renewed as one-for-one renewal projects that bring the carriageway, pavement, cycle track and gullies up to current standards, with money set aside in the annual budget and projects approved by the committee each year. Pothole repair is paid for from the service budget. The paper names no condition index and gives no survey results.

Residents report holes, loose paving stones, broken signs and blocked gullies through Giv et praj, an app and web form that asks for a location, a category and a photo. The city's report-a-fault page sends non-urgent road and pavement faults there and urgent hazards to the police. The archived sources do not say whether the city publishes the reports as open data.

## What the pavement survey measures

No measured condition figure was archived for Copenhagen. The December 2025 council paper says in words that the city's roads are generally worn and that repairs and renewal are often needed, but it gives no index, scale, survey year or coverage. A national motoring organisation's article of June 2025, archived as a lead, says the last national analysis of municipal road condition in Denmark dates from 2017; it gives no figure for Copenhagen.

## What residents reported

No count of Giv et praj reports was archived. The administration's answer of February 2024 to a council member's questions explains what happens to a report: it is routed automatically to the relevant staff by category and location, it stays on the app's public map while it is accepted or untreated, and it leaves the map when it is closed or rejected, for example because it concerns a private road. Users can also see each other's recent reports; the answer puts the map's window at 14 days of reports shown on the app's public map[^1]. That is a display setting, not a repair time. The same answer explains that one stretch the council member raised could not be repaired because the land is private and not laid out as road. Any count of reports would show how much residents report, which depends on app use, trust and who lives where, and would not measure the roads.

## Spending and repair performance

No figure for road maintenance spending, pothole repairs or repair times was archived. The one numbered side of the road area in the sources is road works. The December 2025 council paper says the administration handles and supervises just over 30,000 permits for digging and use of road area[^2], a count that covers digging as well as containers, scaffolding and advertising on scaffolding, with no period stated. The city itself was the builder on just under 12 percent of dig permits issued[^3] in the twelve months before the paper; the rest come from utilities, private owners and contractors, whose works the administration coordinates and can fine for delays on the busiest roads. These are counts of administrative work and do not measure the pavement.

A TV2 Kosmopol report of January 2024, archived as a lead, said the city was struggling to patch holes after a frost because asphalt plants serving the capital had closed and the material had to be fetched from further away.

## What could not be found

- **A condition index.** No pavement condition index, survey or share of the network by condition was found for Copenhagen. The council paper describes inspections in words only.
- **Residents' reports.** No count of Giv et praj reports by category or year was archived, and the sources do not say whether the city publishes them. Such a count would not measure the roads.
- **Repair times.** No pothole repair target or measured repair time was found.
- **Spending.** No krone figure for road renewal or pothole repair was archived. Krone spending would in any case be held back from this version until the project's checks accept currencies other than the dollar.
- **An earlier answer on hole repair.** The administration's June 2018 answer on repairing holes and road renewal returned a not-found error when fetched.
- **National figures.** The motoring organisation's article reports national estimates of the municipal road backlog; they are not Copenhagen's and are not used here.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [95661df](https://github.com/patwater/pothole-portolan-worker/tree/95661dfb06e13adaf8686e0fc1b4443ae5e03522) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/cities/copenhagen/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/cities/copenhagen/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/scripts/extract_copenhagen.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/scripts/assess_copenhagen.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_copenhagen.py` and `python3 -I scripts/assess_copenhagen.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Giv et praj. <https://www.kk.dk/givetpraj>, retrieved 2026-12-24, archived copy [sources/5572bc35d6512e09ce1f65c390a4aa0b3d28c5e5e17d5788982f5a87d54bf53d.html](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/sources/5572bc35d6512e09ce1f65c390a4aa0b3d28c5e5e17d5788982f5a87d54bf53d.html).
- Meld fejl på vej og fortov (report a fault on road or pavement). <https://www.kk.dk/borger/parkering-trafik-og-veje/meld-fejl-paa-vej-og-fortov>, retrieved 2026-12-24, archived copy [sources/81adda8de1225022df0a5263b16ed3425cc6ed539a25e48eefce2c88dc498d7e.html](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/sources/81adda8de1225022df0a5263b16ed3425cc6ed539a25e48eefce2c88dc498d7e.html).
- Answer to a council member on holes in roads and the Giv et Praj app (February 2024). <https://www.kk.dk/sites/default/files/2024-02/09.02.24%20-%20svar%20til%20Niels%20E.%20Bjerrum%20%28A%29%20om%20huller%20i%20vej%20og%20app-en%20Giv%20et%20Praj.pdf>, retrieved 2026-12-24, archived copy [sources/6aa199369ad6fce103c9ddc12cebdc9e017668ab48d2e749264f8a5fa1f1ebd9.pdf](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/sources/6aa199369ad6fce103c9ddc12cebdc9e017668ab48d2e749264f8a5fa1f1ebd9.pdf).
- Answer to a council member on repairing holes (June 2018). <https://www.kk.dk/sites/default/files/2021-09/27.%20juni%202018%20-%20svar%20til%20Finn%20Rudaizky%20%28O%29%20om%20udbedring%20af%20huller%20-%20Genopretning.pdf>, not retrieved (attempted 2026-12-24); see the section on what could not be found.
- Genopretning, byvedligehold og tilsyn på vejområdet (December 2025). <https://borgerrep.kk.dk/sites/default/files/2025-12/7.%20Genopretning%2C%20byvedligehold%20og%20tilsyn%20p%C3%A5%20vejomr%C3%A5det.pdf>, retrieved 2026-12-24, archived copy [sources/75866dae1e64ba118467260bad41a43208c0c45072be8aff76664031124bda78.pdf](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/sources/75866dae1e64ba118467260bad41a43208c0c45072be8aff76664031124bda78.pdf).
- Lack of asphalt: the municipality has trouble patching holes. <https://www.tv2kosmopol.dk/koebenhavn/mangel-paa-asfalt-koebenhavns-kommune-har-problemer-med-at-lappe-vejhuller>, retrieved 2026-12-24, archived copy [sources/55d526591f3cd7e45b52fc26246b02b66cdc9a069dedab31a053b4d3b7530305.html](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/sources/55d526591f3cd7e45b52fc26246b02b66cdc9a069dedab31a053b4d3b7530305.html).
- Neglected municipal roads with holes (June 2025). <https://fdm.dk/nyheder/bilist/2025-06-forsoemte-kommuneveje-med-huller-op-mod-10-mia-kr>, retrieved 2026-12-24, archived copy [sources/7abad06ffeaa37d8b10771232469848830360aa98532c27d0df3c08e00c82874.html](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/sources/7abad06ffeaa37d8b10771232469848830360aa98532c27d0df3c08e00c82874.html).
## Version history

Version 1: first draft, queued for review.

[^1]: Copenhagen's Giv et praj app shows other users' reports on its map for the last 14 days, according to the city administration's answer of February 2024. Source: <https://www.kk.dk/sites/default/files/2024-02/09.02.24%20-%20svar%20til%20Niels%20E.%20Bjerrum%20%28A%29%20om%20huller%20i%20vej%20og%20app-en%20Giv%20et%20Praj.pdf>, retrieved 2026-12-24. Archived copy: [sources/6aa199369ad6fce103c9ddc12cebdc9e017668ab48d2e749264f8a5fa1f1ebd9.pdf](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/sources/6aa199369ad6fce103c9ddc12cebdc9e017668ab48d2e749264f8a5fa1f1ebd9.pdf). Method: Read from the answer to question 1b in the Technical and Environmental Administration's answer of 9 February 2024 to a council member's questions on holes in the road and the Giv et praj app; the council member's question gives the same number of days. Caveats: A display setting of the app, not a repair time or a target. The answer says a report also leaves the map when it is closed or rejected, for example because it concerns a private road, and stays while it is accepted or untreated.

[^2]: Copenhagen's administration handles and supervises just over 30,000 permits for digging in roads and for temporary use of road area, according to a council paper of December 2025. Source: <https://borgerrep.kk.dk/sites/default/files/2025-12/7.%20Genopretning%2C%20byvedligehold%20og%20tilsyn%20p%C3%A5%20vejomr%C3%A5det.pdf>, retrieved 2026-12-24. Archived copy: [sources/75866dae1e64ba118467260bad41a43208c0c45072be8aff76664031124bda78.pdf](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/sources/75866dae1e64ba118467260bad41a43208c0c45072be8aff76664031124bda78.pdf). Method: Read from the council paper Vejområdet on road renewal, upkeep and inspection from the Climate, Environment and Technical Administration (9 December 2025), which says the number of permits is just over this figure. Caveats: The paper does not say over what period the permits are counted, and the count includes permits for containers, scaffolding and advertising on scaffolding as well as digging. A count of administrative work, not of potholes or of the pavement.

[^3]: The City of Copenhagen was itself the builder on just under 12 percent of the dig permits issued in the twelve months before December 2025. Source: <https://borgerrep.kk.dk/sites/default/files/2025-12/7.%20Genopretning%2C%20byvedligehold%20og%20tilsyn%20p%C3%A5%20vejomr%C3%A5det.pdf>, retrieved 2026-12-24. Archived copy: [sources/75866dae1e64ba118467260bad41a43208c0c45072be8aff76664031124bda78.pdf](https://github.com/patwater/pothole-portolan-worker/blob/95661dfb06e13adaf8686e0fc1b4443ae5e03522/sources/75866dae1e64ba118467260bad41a43208c0c45072be8aff76664031124bda78.pdf). Method: Read from the council paper Vejområdet on road renewal, upkeep and inspection from the Climate, Environment and Technical Administration (9 December 2025). Caveats: Most road digging is done by others, such as utilities and private developers, whose works the administration coordinates. A share of permits, not a measure of the pavement.

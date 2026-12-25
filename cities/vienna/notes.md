# Vienna: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Vienna is one of them.

## Data regime (appears to be)

An Austrian open data regime. Vienna appears to publish many city datasets on its open government portal and to run Sag's Wien, a citizen reporting app; it may also report street maintenance through its roads department. Sources will be in German. If that holds, Vienna tests a city with strong open data but possibly little published pavement data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Sag's Wien reports with a road category, if published | `reported_demand` |
| Condition | Any road condition survey | `measured_condition` |
| Repair output | Street works counts | `program_output` |
| Spending | Road maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Currency.** Euro spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Are Sag's Wien reports published as open data?
2. Does the roads department publish a condition survey?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

7 sources listed, found by web search only; no page was opened. Vienna has a reporting app (Sag's Wien) and a roads department that publishes a performance report. No published condition index or open report dataset turned up in this search.

## Extract result (2026-12-25)

Fifteen claims written by `scripts/extract_vienna.py`, all provisional until Assess; three euro amounts were built and held by the currency check (proposal 2026-12-13-001). Austrian number format ('.' groups thousands) is read with `num_es`.

- **Roads department performance report, 2025.** Network size (6,950 streets, about 2,800 km, motorways excluded), 726 street works sites run and 8,872 utility excavations coordinated. Held: about 134 million euros provided for new construction and redesign, about 62 million euros spent on local repair work (the 18.3 million euros of work for third parties is not written).
- **Street upkeep page (updated October 2026).** 13 repair crews at 7 depots.
- **Pothole leaflet (2021).** The department's monthly pothole statistics for January to March and November to December, 2017 to 2021, written as season totals: four January to March totals (2017, 2018, 2019, 2021) and four November to December totals (2017 to 2020). The March 2020 cell reads ".426" in the archive, a digit lost, so that season is not written; November and December 2021 are blank. The goal to close potholes provisionally within 24 hours, cross-checked against the 2013 ORF story. Ten crews in the pothole season. Held: about 20 million euros a year for all street repair work.
- **ORF Wien, April 2013.** More than 130,000 potholes registered in the winter of 2012-13. Journalism; a lead to the department's own statistics.
- **Kind of the pothole counts.** The leaflet does not say whether its counts are potholes found by inspectors, reported by residents or repaired; it says inspectors are usually the first to find them. They are kept as `program_output`, never as reported demand or condition.

Not written: the Sag's Wien app page and the EU portal's case study give no counts; the June 2025 district inquiry holds only the questions, not the answer; no condition survey or index of any kind is in the archives.

## Leads for version 2

Not added to sources.yaml in this run, so that the draft can go ahead; each needs Discover to confirm an address.

1. The written answer (Anfragebeantwortung) to the June 2025 district 15 inquiry on Sag's Wien reports, which may give counts by category and an average handling time.
2. The case study PDF attached to the data.europa.eu Sag's Wien page (austria_-_sags_wien.pdf), which may say whether report data are published.
3. A later edition of the pothole leaflet or a city statement with pothole counts after 2021, and the full monthly series.
4. Any road condition survey the roads department keeps for municipal streets; none is mentioned in the archived pages.
5. Reports of the city's audit office (Stadtrechnungshof Wien) on street maintenance, and the "Finanzierung von Straßenbauvorhaben" page linked from the street upkeep page.

## Assess result (2026-12-25)

`scripts/assess_vienna.py` re-derived all 15 claims by a second path: the roads department's pages through html.parser line by line, the leaflet as `pdftotext -raw` lines, where each month of the pothole statistics is one line of five cells that the script splits and sums itself with its own parser for the Austrian thousands separator. Six claims are supported (network length, street works, excavations, the 13 crews, the 24-hour goal, which the 2013 ORF story repeats, and the ten pothole-season crews). Nine stay provisional: the eight pothole season totals, because the leaflet does not say what is counted, and the 2013 winter figure, because it is journalism.

## Draft result (2026-12-25)

`dossier.md` v1 written from all 15 claims, every number as a claim marker. While drafting, two units were cut back to plain nouns (hours; excavations) because the renderer prints the unit after the value; Extract and Assess were re-run and give the same values and confidences. The dossier says plainly that no condition survey and no count of resident reports were found, keeps the department's pothole tallies under repair performance with their meaning left open, and lists the held euro amounts. Manual review note: the archived district inquiry PDF carries a councillor's name and party contact details on a public council document; nothing from it is quoted.

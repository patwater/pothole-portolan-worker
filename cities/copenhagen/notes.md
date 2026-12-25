# Copenhagen: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Copenhagen is one of them.

## Data regime (appears to be)

A Danish open data regime. Copenhagen appears to publish datasets on its open data portal and to take street reports through a city reporting service; Danish municipalities may rate road condition with a national method. Sources will be in Danish. If that holds, Copenhagen tests a cycling city where bike lanes are part of the pavement question.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Street reports, if published | `reported_demand` |
| Condition | Road condition under a national rating method | `measured_condition` |
| Spending | Road maintenance in the city budget | `spending` |
| Policy | Maintenance standards for roads and cycle tracks | `policy` |

## Things to watch for in later behaviors

- **Cycle tracks.** Record whether a figure covers roads, cycle tracks or both.
- **Currency.** Krone spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Are street reports published as open data?
2. Which rating method does the city use for road condition?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

7 sources listed, found by web search only; no page was opened. Copenhagen runs a reporting app (Giv et praj) and answers council questions on potholes in public papers, with a 2025 council paper on road renewal. No open report dataset or named condition index turned up in this search.

## Extract result (2026-12-25)

3 claims. Script: `scripts/extract_copenhagen.py`. The archives are in Danish and carry few numbers.

- **Reporting app.** The administration's answer of 9 February 2024 to a council member explains that a Giv et praj report is routed automatically to staff by category and location, and that the app's public map shows reports from the last 14 days (`policy`); a report leaves the map when it is closed or rejected, for example on a private road.
- **Road works permits.** The council paper of 9 December 2025 on the road area gives the number of permits for digging and temporary use of road area, and the city's own share of the dig permits issued in the last twelve months (`program_output`). It also says, in words, that Copenhagen's roads are generally worn, that the administration carries out main and routine inspections of road condition and repairs defects such as potholes, that the most worn stretches are renewed as one-for-one renewal projects with funds set in the annual budget, and that pothole repair is funded from the service budget.

Not written: no condition index, survey, report count, repair time, target or krone figure for roads was found. The TV2 Kosmopol article (29 January 2024) on an asphalt shortage after plant closures and the FDM article (June 2025) on the national municipal road backlog are journalism and leads only; the FDM figures are for all Danish municipalities. The 2018 answer on hole repair returned HTTP 404.

## Leads for version 2

- The FDM article says the last national survey of municipal road condition was a 2017 analysis by Samkom, a partnership of the Danish Road Directorate and the municipalities, following one from 2015, built on condition data the municipalities collect themselves. Copenhagen's own figures in that analysis, or the city's road condition register, would be the condition source.
- The council's published list of members' questions to the Technical and Environmental Administration, which the 2024 answer names, may hold other answers on potholes, with counts or repair times.
- The city budget's road renewal allocation (genopretning), once krone units are accepted under proposal 2026-12-13-001.
- Giv et praj report counts by category, if the city or the app's supplier publishes them.

## Assess result (2026-12-25)

Script: `scripts/assess_copenhagen.py`. All 3 claims re-derive from `pdftotext -raw` text. The map window matches both the answer and the council member's question. 2 supported; the permit count stays provisional because the paper gives no period and counts several kinds of permit together.

## Draft result (2026-12-25)

`dossier.md` written from 3 claims (2 supported, 1 provisional). Most of the dossier is prose from the council paper and the 2024 answer; it says plainly that no condition index, report count, repair time or spending figure was archived, and that the journalism sources are leads only.

# Hamburg: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Hamburg is one of them.

## Data regime (appears to be)

A German city-state regime. Hamburg is both a city and a Land, so its road condition reporting may sit in the Senate's answers to parliamentary questions (Drucksachen of the Bürgerschaft) and in the state audit office's (Rechnungshof) annual reports rather than in a municipal pavement report. The city appears to run a state road agency for main roads, district offices for local streets, a reporting app for damage, and an open data portal under a transparency law. Sources will be in German. If that holds, Hamburg tests a regime where parliamentary questions and a state audit body, not an open 311 feed, carry the numbers.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Road condition grades from a periodic survey (German practice often uses a 1 to 5 grade scale) | `measured_condition` |
| Backlog | Maintenance backlog stated by the Senate or the audit office | `backlog` |
| Spending | Road maintenance in the double budget | `spending` |
| Demand | Damage reports through a city reporting service, if published | `reported_demand` |
| Repair output | Potholes or square metres repaired, if published | `program_output` |

## Things to watch for in later behaviors

- **Road ownership.** Record whether a figure covers main roads, district roads, or the whole network; responsibilities appear to be split.
- **Grade scale.** German condition grades may run 1 (very good) to 5 (very poor), the reverse of a PCI. Record the scale as stated and never convert.
- **Currency.** Euro spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does Hamburg publish a road condition survey, and on what scale?
2. Has the Rechnungshof reported on road maintenance?
3. Do Bürgerschaft answers give pothole counts or repair figures?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

12 sources listed, found by web search only; no page was opened. By type: 2 audit, 1 budget, 3 agency_page, 1 statistics_body, 5 other (2 LSBG business reports, 3 press). No published road condition survey or Straßenzustandsbericht for Hamburg turned up, unlike Bremen, whose deputation papers on road condition dominated the results. The strongest leads are the road agency's annual business reports (LSBG Geschäftsbericht 2022 and 2023) and the transport authority's budget section with its performance indicators. The state audit office's 2025 report and 2026 press page are listed because they came up for road maintenance, but whether either covers roads is unknown. The KfW municipal panel is national context only. Press items are listed only to point to primary sources.

Notes for Fetch: several PDFs sit on epub.sub.uni-hamburg.de, the state library's deposit server, rather than hamburg.de; its robots policy is unknown. The 2025 audit report URL carries an encoded leading space (%20) in its file name, exactly as the search returned it.

Open questions after this run:
1. Does Hamburg publish condition grades for main roads or district roads at all? Bürgerschaft written questions (Schriftliche Kleine Anfragen) are the likely place, but the search found no specific Drucksache on road condition or potholes; a search of the Parlamentsdatenbank is a lead for version 2.
2. Is Einzelplan 6.2 the BVM section, and does it carry Kennzahlen for road surfaces?
3. Do the district offices (Bezirksämter) report local street maintenance separately?

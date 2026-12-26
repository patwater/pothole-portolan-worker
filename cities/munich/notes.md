# Munich: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Munich (München) is one of them.

## Data regime (appears to be)

A German municipal regime with council papers at its centre. Munich is a city within the Land of Bavaria, not a city-state, so unlike Hamburg its road figures should sit in municipal sources: the city council's information system (Ratsinformationssystem, RIS), where the building department (Baureferat) answers council motions and reports on road maintenance, the municipal budget, and the city's audit office (Revisionsamt). German practice often grades road condition on a 1 to 5 scale from a periodic survey (Zustandserfassung und -bewertung, ZEB). Munich also appears to have an open data portal and an online damage reporting service. Sources will be in German. If that holds, Munich tests a large German city whose numbers come from council papers rather than a parliament, as a contrast with Hamburg.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Road condition grades from a periodic survey, reported to the council | `measured_condition` |
| Backlog | Maintenance backlog (Sanierungsstau) stated by the Baureferat | `backlog` |
| Spending | Road maintenance in the city budget | `spending` |
| Oversight | Revisionsamt reports; Bavarian audit bodies on municipal roads | depends on content |
| Demand | Damage reports through the city's reporting service, if published | `reported_demand` |
| Repair output | Potholes or square metres repaired, if published | `program_output` |

## Things to watch for in later behaviors

- **Road ownership.** Record whether a figure covers municipal roads only; federal and state roads inside the city may sit with other bodies.
- **Grade scale.** German condition grades may run 1 (very good) to 5 (very poor), the reverse of a PCI. Record the scale as stated and never convert.
- **Currency.** Euro spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Report and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Has the Baureferat reported road condition grades to the city council, and for which survey year?
2. Does the city state a maintenance backlog in euros?
3. Has the Revisionsamt or a Bavarian audit body reviewed Munich's road maintenance?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

Ten sources listed, found by web search only; no page was opened. By type: 3 council_document, 3 agency_page, 1 budget, 1 statistics_body, 2 other (an annual report of unconfirmed department, and press). Munich is thin in search: no road condition report, condition grade or backlog figure turned up by name. The city council information system (risi.muenchen.de) and its mirror muenchen-transparent.de dominated every German search, but the search returned no titles for their documents, so the three council documents listed (5157024, 5783698, 5646831) were chosen because they came up for more than one road condition, backlog or pothole search; their subjects are guesses until Fetch archives them. The other leads are a 2025 annual review PDF (probably the Baureferat's), a 2025 annual report whose department is unknown, the 2025 annual accounts report, the damage reporting service page, the audit office's page, the national KfW municipal panel (a survey of what municipalities said, context only), and one Abendzeitung article of unknown date.

Passed over: a budget volume whose URL ended in stray characters from the search index; the city council mirror muenchen-transparent.de copies, in favour of the city's own risi.muenchen.de; a Bavarian Landtag written question of 2013 to 2018 whose subject was not shown; daily Rathaus Umschau press bulletins, which may mention potholes but would each need reading.

Notes for Fetch: two PDFs are on lhm.muenchen.swm.de, a mirror of the city site; its robots policy is unknown. Two stadt.muenchen.de URLs carry jcr%3A as the search returned them.

Open questions: whether the Baureferat has reported a road condition survey to the council at all (a search of the RIS by subject is the lead for version 2); whether the budget's Baureferat section carries road maintenance indicators; whether the Revisionsamt has audited road maintenance.

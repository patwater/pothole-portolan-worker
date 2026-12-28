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

## Extract result (2026-12-28)

19 claims written by `scripts/extract_munich.py`; three euro figures held by extract_common (proposal 2026-12-13-001). What the archives hold:

- **RIS 5157024** is council paper 14-20 / V 09512, the Baureferat's road condition and maintenance funding report to the building committee of 9 October 2018. It is the core source: shares of carriageway area in the very poor band (4.5 to 5.0) and the very good band (1.0 to 1.5) of the 1.0 to 5.0 substance value scale, for side streets (maintenance classes III and IV) and main streets (classes I and II), in the 2005, 2011 and 2016 surveys; the inspection cycle by maintenance class; the main-street share of maintenance funds; and the maintenance budget in euros (held).
- **RIS 5783698** is council paper 14-20 / V 16059 of 3 December 2019 on the local mobility allowance. It gives the 2015 survey of the whole cycle path network (good to very good, satisfactory, sufficient), the kilometres of cycle paths renovated since 2014, and euro figures (held).
- **RIS 5646831** is a 2019 council motion from one party group asking for a repair plan for streets in Feldmoching; it names streets but gives no figures. No claim.
- **Both 2025 annual reviews** (Jahresrückblick, Jahresbericht) are the press office's year in review, in two layouts; neither gives a road maintenance figure.
- **The 2025 annual accounts report** names road maintenance among the Baureferat's tasks but gives no road maintenance line or indicator; its one product indicator for the Baureferat is for road tunnels.
- **The damage reporting page** says reports go by email or telephone and are handled as quickly as possible; written as a policy claim with no number.
- **The audit office page** describes the office; it links no road audit. **The Abendzeitung article** is dated 30 May 2014 and is press; not used. **The KfW municipal panel** is national; not used.

Not found in the archives: any condition survey after 2016 (the 2018 paper promised a new report in five years), any count of residents' damage reports, any measured repair time, any count of potholes repaired.

## Leads for version 2

- The follow-up road condition report promised in the 2018 paper for about 2023, through a subject search of the city council information system.
- The separate 2018 paper 14-20 / V 12839 that asked for the maintenance budget increase, and whether the council adopted it.
- The 2020 cycle path condition survey that the 2019 paper said was being prepared.
- The Baureferat budget volume's road maintenance product and indicators.

## Assess result (2026-12-28)

`scripts/assess_munich.py` re-derived all 19 claims from `pdftotext -raw` lines and the parsed HTML: 14 supported, 5 provisional, none speculative. Kept provisional: the main-street share of maintenance funds ('knapp', no years named), the three 2015 cycle path shares (classes named but not defined; two are approximate) and the kilometres of cycle paths renovated (rounded, dated both from 2014 and from 2015).

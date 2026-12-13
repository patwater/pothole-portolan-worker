# Berlin: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Berlin is one of them.

## Data regime (appears to be)

A two-tier German regime. Main roads appear to sit with the state-level transport administration and other roads with the twelve districts, a systematic condition survey may be done under German methods, and the state audit court may have reported a road maintenance backlog. Sources will be in German. If that holds, Berlin tests a two-tier city-state and German condition methods.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A systematic condition survey and rating of the main road network | `measured_condition` |
| Backlog | A road maintenance backlog estimate, possibly from the state audit court | `backlog` |
| Spending | State and district road maintenance budgets | `spending` |
| Demand | Reports through the city's online complaint channel | `reported_demand` |
| Audit | State audit court reports on road maintenance | depends on content |

## Things to watch for in later behaviors

- **Two tiers.** Never add state and district figures unless a source does.
- **Language and currency.** Record the German term behind each figure; euros.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Who surveys road condition in Berlin, with what method and when?
2. What backlog has the state audit court reported?
3. Does any complaint channel publish counts?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eleven sources listed, found by web search only; no page was opened. Berlin's record runs through parliamentary questions and the audit office, as the scout expected. The Abgeordnetenhaus's written questions from the 19th term (S19-22501, S19-23934, S19-24436, S19-24691, S19-25224, S19-25239, S19-25423, S19-26727) came up for road condition and potholes, and an 18th-term question on road infrastructure maintenance management. The Rechnungshof's 2026 annual report and its 2026 press release lead the audit strand, and the Senate's 2020 release on surveying the main road network points to the condition survey. Friedrichshain-Kreuzberg's road supervision page shows how a district handles repairs.

Open after this run: what the main road network survey found and when; which written questions give pothole or repair counts by district; whether the Rechnungshof report covers road maintenance.

## Extract result (2026-12-13)

Ten claims, all provisional (scripts/extract_berlin.py). Berlin keeps no pothole statistics: most district road offices told the Abgeordnetenhaus they record potholes on paper or not at all, so there is no reported-demand figure to give.

- **Condition (Rechnungshof 2026, chapter 7).** The state's 2020-2025 measurement survey rated the main road network (StEP I to III, about 1,200 of the roughly 5,400 km in Berlin's care) on the ZEB scale of 1 to 5. 55 per cent of homogeneous sections were at 3.5 or worse, 27 per cent at the 4.5 action threshold, and 37 per cent of the 20 m survey sections at 3.5 or worse. The chart's two worst bands sum to the shares the text states, which extract checks. A per-district chart (Ansicht 45) shows Marzahn-Hellersdorf, Lichtenberg and Pankow worst; not written as claims because the chart labels are only readable from layout and the audit warns that districts with thin layer data look better than they are.
- **The management system (policy).** About 73.5 per cent of the network (the side roads other than Lichtenberg's) had no condition rating in December 2025; layer data cover 58 per cent of public roads; seven of twelve district offices do not consult the system's condition values.
- **Inspection rule.** Main roads walked twice a month, side roads once every two months (AV Straßenüberwachung, quoted by Pankow in S19-25239).
- **Repair counts (S19-22501).** Three districts' 2024 counts under the cost accounting product 78783 (Mängelbeseitigung): Mitte about 48,900 small defects, Steglitz-Zehlendorf 40,765, Charlottenburg-Wilmersdorf 72,592. These count every defect in the street space, not potholes alone, and are not comparable between districts.
- **Held.** The audit court's estimate that Berlin under-invested EUR 233 million in road maintenance 2020-2025 (press release), the 2026 budget figures in S19-25423 and the district sums in S19-22501 are in euros, which the currency check does not accept yet (proposal 2026-12-13-001).
- **No claim.** S19-24436 (one street in Treptow-Köpenick), S19-24691 (special-use fees), S19-26727 (lists of main-road sections at the worst grade and the 2025-2029 renewal plan; the StEP I travel-time figures are not pavement), the 2018 answer on the system's procurement, and the Friedrichshain-Kreuzberg page (no figures; it lists 2024 projects and says potholes are reported by email or the Ordnungsamt app).

## Assess result (2026-12-13)

Each figure re-derived by a second path (scripts/assess_berlin.py): the `pdftotext -raw` text for the audit and the parliamentary answers, and, for the condition charts, the `-layout` line of the chart's own page, checked against the shares the audit's text states. Nine claims supported. Mitte's 2024 defect count stays provisional because the district gives a rounded figure.

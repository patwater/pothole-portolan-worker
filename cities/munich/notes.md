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

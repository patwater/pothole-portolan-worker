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

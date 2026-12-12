# Mexico City: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Mexico City is one of them.

## Data regime (appears to be)

A campaign-driven regime. The city government appears to run a large pothole programme with its own branding and counts of potholes filled, with citizen reports through a city service channel that may be published on the city's open data portal. Sources will be in Spanish. If that holds, Mexico City tests a regime where the main public number is a political campaign's output count.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Repair output | Counts of potholes filled under a city pothole programme | `program_output` |
| Demand | Citizen requests through the city's service channel, possibly on the open data portal | `reported_demand` |
| Condition | Any survey of the primary road network by the works secretariat | `measured_condition` |
| Spending | Budget for road maintenance by the works secretariat and the boroughs (alcaldías) | `spending` |
| Audit | Reports by the city's audit body on road works | depends on content |

## Things to watch for in later behaviors

- **Campaign counts.** A count announced by a campaign is a program_output claim with its definition recorded; never treat it as a measure of condition or demand.
- **Language and currency.** Record the Spanish term behind each figure; Mexican pesos, with no conversion unless a rate is cited.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Who runs the pothole programme, and how does it define a pothole filled?
2. Is there an open dataset of citizen requests with a pothole category?
3. Does any body survey road condition across the city?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

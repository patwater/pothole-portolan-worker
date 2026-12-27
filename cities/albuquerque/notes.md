# Albuquerque: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for more cities; Albuquerque is one of a batch of US cities with different state settings.

## Data regime (appears to be)

A sparse to mixed regime. Albuquerque appears to run a 311 Citizen Contact Center and to publish some 311 data on its open data site, and the Department of Municipal Development appears to manage street maintenance and a pavement management programme. Street work appears to be funded through general obligation bonds approved by voters every two years and through a transportation infrastructure tax, so bond programme documents may carry resurfacing lines. The Office of the City Auditor or the Office of Inspector General may have reviewed street maintenance. If that holds, Albuquerque tests a dry-climate city in a smaller state where funding documents may be the strongest strand.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Condition | A pavement condition index from a pavement management system | `measured_condition` |
| Output | Potholes filled and lane miles treated | `program_output` |
| Spending | Street rehabilitation in bond and capital programmes | `spending` |
| Oversight | City auditor reports | `policy`, `response_time` |

## Things to watch for in later behaviors

- **Bond cycles.** General obligation bond programmes run on two-year cycles; record the cycle each figure belongs to and whether it is planned or spent.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the Department of Municipal Development publish a network condition figure, and from which survey year?
2. Does the city publish 311 pothole requests, and do they carry close dates?
3. Has the City Auditor reviewed street maintenance?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

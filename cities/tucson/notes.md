# Tucson: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Tucson is one of them.

## Data regime (appears to be)

A voter-funded programme regime. Tucson appears to have run street repair on a dedicated sales tax approved by voters (Proposition 101 in 2017, and a renewal under Proposition 411 in 2022), with programme reporting through the Department of Transportation and Mobility, a pavement condition rating from a pavement management system, and a 311-style service request line (Tucson 311 / SeeClickFix-type app) for potholes. If that holds, Tucson tests a desert, heat-driven pavement regime where condition is reported mainly as part of a voter-approved programme's accountability, rather than through an open 311 dataset.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition rating or index from the city's pavement management system | `measured_condition` |
| Programme | Miles repaired or resurfaced under the voter-approved street sales tax | `program_output` |
| Spending | Sales tax revenue and street repair spending by year | `spending` |
| Oversight | A citizen oversight committee or city auditor reports on the programme | depends on content |
| Demand | Pothole service requests through Tucson 311 | `reported_demand` |

## Things to watch for in later behaviors

- **Programme versus network.** Miles treated under a ballot programme are `program_output`, not a measure of the whole network's condition.
- **Fiscal year.** Arizona cities use a July to June fiscal year; keep each source's year as it states it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the city publish a network condition index, and on what scale?
2. Is there a programme report or oversight committee report with miles and dollars by year?
3. Does Tucson publish 311 pothole requests on an open data portal, and in what form?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

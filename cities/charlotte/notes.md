# Charlotte, North Carolina: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Charlotte is one of them.

## Data regime (appears to be)

A published-rating and open-portal regime. The Charlotte Department of Transportation (CDOT) appears to survey city-maintained streets and report a pavement condition rating, with a stated goal for the share of streets in good condition and a resurfacing cycle tied to the budget. The city's open data portal may publish 311 service requests, and the budget book may carry street resurfacing performance measures. In North Carolina the state maintains many roads inside the city, so the city network is only part of the street system. If that holds, Charlotte tests a fast-growing Sun Belt city with a split city and state road network and a rating rather than a PCI.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition rating and a share in good condition | `measured_condition` |
| Policy | A condition goal and a resurfacing cycle | `policy` |
| Spending | Street resurfacing in the budget | `spending` |
| Output | Lane miles resurfaced, potholes repaired | `program_output` |
| Demand | 311 pothole requests | `reported_demand` |
| Response | A repair time target for potholes | `response_time` |

## Things to watch for in later behaviors

- **Which network.** City-maintained streets and state-maintained roads inside the city are separate; record which network every figure covers.
- **Index.** A pavement condition rating is not assumed to be a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** 311 tables can hold addresses and free text. Rule 7 applies: aggregates only, and no feature layer or row download is listed.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Which year's survey does the current rating come from, and what share of the network was rated?
2. Does the city state a pothole repair time and report results against it?
3. Is there a state or city audit of street maintenance?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

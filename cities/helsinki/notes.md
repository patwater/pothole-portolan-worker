# Helsinki: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Helsinki is one of them.

## Data regime (appears to be)

A Nordic open data regime. Helsinki appears to publish citizen feedback through an Open311 interface, with a street maintenance category, and street maintenance contracts and budgets, possibly with a road condition survey. Sources may be in Finnish, Swedish or English. If that holds, Helsinki tests a city that appears to run a true Open311 endpoint.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Feedback through the city's Open311 endpoint, street maintenance category | `reported_demand` |
| Repair performance | Response times in the Open311 records, if present | `response_time` |
| Condition | Any street condition survey | `measured_condition` |
| Spending | Street maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Open311.** Use the documented API with honest identification and within its limits.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the Open311 endpoint expose a pothole or street damage service code?
2. Do records carry status changes with dates?
3. Is there a street condition survey?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Nine sources listed, found by web search only; no page was opened. Helsinki runs an Open311 feedback API, documented in a 2025 description and on its developer site, so demand can be read as aggregates by service code. Condition has a rare open dataset: pavement condition measurements of the main street network, with a WFS API. Repair has the city's asphalting news, and the feedback statistics page and maintenance satisfaction surveys are context, not condition.

Open after this run: which Open311 service codes cover potholes; the measurement method, scale and year in the pavement dataset; whether it covers only main streets; the subject of the 2022 city publication.

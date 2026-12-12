# Kansas City: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Kansas City is one of them.

## Data regime (appears to be)

A performance-data regime. The city appears to publish 311 call centre service requests with days to close on its open data portal, a citizen satisfaction survey that asks about street condition, and a pavement condition index in its street resurfacing plans. If that holds, Kansas City tests a city that may publish resident satisfaction with streets beside request and condition data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type and days to close | `reported_demand` |
| Repair performance | Days to close pothole requests | `response_time` |
| Perception | A resident survey on satisfaction with street maintenance | depends on content |
| Condition | A pavement condition index in resurfacing plans | `measured_condition` |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Perception is not condition.** A satisfaction score measures opinion, not the road, and is never a condition claim.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the 311 data carry a pothole type and close dates?
2. Which survey asks about streets, and how?
3. Is the PCI published with a scale and year?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Nine sources listed, found by web search only; no page was opened. Kansas City's 311 data has been studied (an ICMA data report, a 2022 chart of pothole complaints resolved) and the city runs a street preservation program, but the open data portal itself did not turn up by search in this run. City pages on reporting a pothole, 311 and Public Works are listed, with two city documents whose subjects are unconfirmed. Local reporting on how the city decides which potholes to patch first is a policy lead.

Open after this run: the address of the city's 311 dataset; whether the street preservation program publishes a condition index; the subjects of city documents 649 and 3876.

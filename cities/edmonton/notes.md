# Edmonton: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Edmonton is one of them.

## Data regime (appears to be)

A dashboard and open data regime. Edmonton appears to publish 311 service requests on its open data portal, potholes repaired per year (often a headline figure in a freeze-thaw city), and a pavement quality or condition index in its road asset reporting, with City Auditor reports. If that holds, Edmonton tests a freeze-thaw city whose repair counts may swing with the winter.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Repair output | Potholes repaired per year | `program_output` |
| Condition | A pavement condition index in road asset reporting | `measured_condition` |
| Audit | City Auditor reports on road maintenance | depends on content |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Seasonality.** Repair counts may follow the freeze-thaw season; keep periods exact.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the open data give a pothole request type with dates?
2. How does Edmonton count potholes repaired?
3. What index does it use?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eight sources listed, found by web search only; no page was opened. Edmonton publishes 311 open data and its public 311 site lists over 600,000 requests, so demand is well covered. Repair has city pages on roadway repair types and pothole damage claims, a city story on a new pothole tool, and press reports of more than 30,000 potholes filled in a year, which point to a city figure to find. No condition index or pavement audit turned up.

Open after this run: whether the open data portal has a pothole repair or condition dataset; the year behind the 30,000 figure and its city source; whether 311 records carry close dates.

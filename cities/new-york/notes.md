# New York City: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; New York City is one of them.

## Data regime (appears to be)

A performance-management regime layered over very large open data. The city appears to publish 311 requests with a pothole complaint type, the Department of Transportation's own pothole repair work, a street pavement rating of lane-miles in good, fair and poor condition, and the Mayor's Management Report, which may give potholes repaired and days to close each year. If that holds, New York City tests how an official performance report sits beside the raw data it summarises.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A Department of Transportation street pavement rating, possibly reported as the share of lane-miles rated good | `measured_condition` |
| Demand | 311 service requests with a pothole complaint type on the city's open data portal | `reported_demand` |
| Repair performance | Potholes repaired and average days to close, possibly in the Mayor's Management Report | program_output or response_time |
| Spending and output | Lane-miles resurfaced and the street maintenance budget | spending or program_output |
| Audit | City Comptroller audits of street resurfacing or pothole repair | depends on content |

## Things to watch for in later behaviors

- **Fiscal year.** The city's fiscal year appears to run July to June. Keep periods as each source states them.
- **Report versus data.** Where the Mayor's Management Report and the open data disagree, record both with their methods; never pick one silently.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. What is the pavement rating's name, scale, method and survey cycle?
2. Which 311 complaint types count as potholes, and since when?
3. Does the Mayor's Management Report define potholes repaired and days to close?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Twelve sources listed, found by web search only; no page was opened. Condition has a strong lead in the Street Pavement Rating dataset and the Mayor's Management Report DOT chapters, which appear to report the share of streets rated good and pothole repair times across several years. Repair has the closed pothole work orders dataset and its metadata; demand has the 311 dataset from 2010 on, record-level and to be fetched as aggregates only. Oversight is unusually rich: three Comptroller audits on pothole repair, repair tracking and the MMR's own indicators. The mayor's September 2026 release on the 200,000th pothole is a program_output claim at most.

Open after this run: which street ratings method the MMR uses and its survey cycle; whether the work orders dataset carries both report and repair dates; the dates of the three Comptroller audits.

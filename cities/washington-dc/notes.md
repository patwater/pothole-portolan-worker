# Washington, DC: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Washington, DC is one of them.

## Data regime (appears to be)

A district open data regime. The District appears to publish 311 city service requests with a pothole type and a service-level target, and the District Department of Transportation appears to publish a pavement condition index by street segment. If that holds, Washington, DC tests a regime with a stated repair service level against which close times can be checked.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | DC 311 requests with a pothole type | `reported_demand` |
| Repair performance | Share of pothole requests closed within the service-level agreement | `response_time` |
| Condition | Pavement condition index by segment from DDOT | `measured_condition` |
| Spending and audit | Paving budgets and Office of the DC Auditor or Inspector General reports | spending or depends on content |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. What is the pothole service-level target and how is it measured?
2. What is DDOT's index, scale and survey year?
3. Has any auditor reviewed paving or pothole repair?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eight sources listed, found by web search only; no page was opened. Both strands have yearly open datasets. Demand has the 311 City Service Requests datasets published by year, 2025 and 2026 found here. Condition has DDOT's Pavement Condition Index datasets, including a 2022 edition and a feature service, plus a pavement map service. A PCI 2019 dataset came up in the same search and needs its publisher confirmed. DDOT's request repairs page sets out the pothole standard.

Open after this run: the PCI scale, survey year and network share in each edition; whether the 2019 dataset is DDOT's; whether 311 pothole requests carry resolution dates.

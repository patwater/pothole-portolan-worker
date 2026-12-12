# Singapore: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Singapore is one of them.

## Data regime (appears to be)

A centralised city-state regime. One national land transport agency appears to maintain all public roads, residents report faults through a municipal feedback app, and the government's open data portal and the agency's annual reports may say little about condition, which would make what is not published the main finding. If that holds, Singapore tests a single centralised authority that may publish little.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Any condition measure in the transport agency's reports | `measured_condition` |
| Demand | Feedback cases through the municipal app, possibly summarised by a municipal office | `reported_demand` |
| Repair performance | Repair time standards and results | response_time or program_output |
| Spending | Road maintenance spending in government budget documents | `spending` |
| Audit | Auditor-General observations on road maintenance | depends on content |

## Things to watch for in later behaviors

- **Absence is a finding.** If condition data is not published, the dossier says so plainly.
- **Currency.** Singapore dollars; the financial year runs April to March.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the transport agency publish any road condition measure?
2. Does any body publish counts of road defect feedback?
3. Do budget or audit documents give road maintenance spending?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Twelve sources listed, found by web search only; no page was opened. Singapore's record is ministerial answers and national statistics, as the scout expected. The Ministry of Transport's written and oral replies to parliamentary questions cover pothole prevalence, inspection frequency, weather-induced problems, long-term solutions, and resurfacing quality and coordination; they may carry pothole counts and inspection standards. The Land Transport Authority's road length statistics and the data.gov.sg dataset of road length maintained give the network denominator, and the LTA reports page and its 2023/24 sustainability report may give maintenance outputs. A 2021 report of a record 2,570 potholes in January is journalism and a lead only.

Open after this run: whether LTA publishes a condition index; the dates of the parliamentary replies and whether their counts are detected potholes or complaints; whether OneService request data is published.

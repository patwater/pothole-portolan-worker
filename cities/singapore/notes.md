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

## Extract result (2026-12-13)

Six claims, all provisional, from two ministerial replies (`scripts/extract_singapore.py`). The 1 February 2021 oral reply gives the inspection intervals, the 2,570 potholes identified in January 2021, the practice of trying to repair within 24 hours and the share repaired by month end. The 4 February 2025 written reply gives the 2024 split between inspections and public feedback and the fall of almost 70 per cent in potholes detected a year from 2021 to 2024. The 2018 written reply is checked for the same intervals and repair practice but yields no separate claim.

Not written: the network denominator (the LTA table stops at 2014 at 3,496 km; the 2021 reply says more than 9,000 lane-km, kept in a caveat), the "nearly 100 potholes in the first 12 days of 2025" (it is in the member's question, not the reply), and the sustainability report's AI inspection figures (productivity and detection accuracy, not potholes). The pothole counts are detections, not a condition index and not residents' requests; no condition index is published and no OneService request data was found.

## Assess result (2026-12-13)

All six claims re-derived from the HTML text read by a second parser (`scripts/assess_singapore.py`). Four are supported. Two stay provisional because the ministry rounds them: the share repaired by 31 January 2021 ("about") and the fall in potholes detected from 2021 to 2024 ("almost", with no yearly totals published). The 2024 detection split was checked to sum to 100.

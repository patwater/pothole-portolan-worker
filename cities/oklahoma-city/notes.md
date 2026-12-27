# Oklahoma City, Oklahoma: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for more cities; Oklahoma City is one of them.

## Data regime (appears to be)

A bond-funded regime with a large, sprawling network. Oklahoma City appears to cover a very large land area with a long street network, much of it rural or semi-rural, and to fund resurfacing and street rebuilding mainly through voter-approved general obligation bonds and a temporary sales tax programme (Better Streets, Safer City), alongside the Public Works Department's street maintenance budget. The city's Action Center appears to take pothole reports by phone, web and app, and the city may publish pothole counts or response targets in its budget book or performance (Leading for Results) reports. A pavement condition rating may appear in bond or capital improvement plan documents. If that holds, Oklahoma City tests a low-density city where street money comes in large voter-approved packages rather than steady annual lines.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Action Center pothole requests | `reported_demand` |
| Output | Potholes repaired, lane miles resurfaced | `program_output` |
| Spending | Street lines in bond and sales tax programmes and the budget | `spending` |
| Condition | A pavement rating in capital or bond documents | `measured_condition` |
| Performance | Pothole response targets in budget or performance reports | `response_time`, `policy` |

## Things to watch for in later behaviors

- **Bond money is not annual spending.** A bond or sales tax programme covers several years; record the programme period and do not divide it into annual figures unless the source does.
- **Network size.** Figures may cover lane miles, centreline miles or only paved city-maintained streets; record which.
- **Outputs are not condition.** Potholes filled and miles resurfaced are `program_output`.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request datasets can hold addresses and free text. Rule 7 applies: aggregates only, and no feature layer or row download of requests may be listed.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Does the city publish a pavement condition figure, and on which scale?
2. Do the budget book or performance reports give a pothole repair target and result?
3. Has the City Auditor or the state reviewed street maintenance or the bond programme?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-27)

12 sources listed, found by web search only; no page was opened. Condition: the Public Works "Roads in OKC" page, which ranked first for pavement condition index searches, and an untitled okc.gov published document (id 37845, late 2023 by its version stamp) that ranked first for condition and resurfacing searches; its subject is unconfirmed. Output and response: the Streets, Traffic and Drainage Maintenance division page and a National Pothole Day news release. Spending: the fiscal 2024 adopted budget book, the five year forecast for fiscal 2027 to 2031, the council's fiscal 2026 budget release, and the Better Streets, Safer City annual report for 2019 and bond page for streets. Oversight: the City Auditor's fiscal 2025 annual report (coverage of streets unconfirmed). Secondhand: the Harvard Government Performance Lab's resurfacing case study and a FOX25 report on the lowest-rated streets by index.

Thin spots. Most okc.gov search results were untitled showpublisheddocument links, so many city PDFs could not be identified from the search page and only one was listed; a later Discover could identify them by title. Some results point to okc.prod.govaccess.org, which looks like a staging mirror of okc.gov; none was listed. No published pavement management report with a network index turned up by title, and no state audit of the city's streets turned up. No pothole request dataset or dashboard was found; none was searched for as rows (rule 7).

Open after this run: what index and scale the city uses and the survey year; whether the budget book's Public Works pages carry a pothole repair target and result; what document 37845 is.

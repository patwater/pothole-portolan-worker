# Manchester: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, statistics series and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Manchester is one of them. Scope: the network for which Manchester City Council is the highway authority, not Greater Manchester as a whole. Transport for Greater Manchester (TfGM) and the Greater Manchester Combined Authority hold some roles and some funding across ten councils; their figures count here only where they give Manchester City Council's own network.

## Data regime (appears to be)

An English national statistics and capital programme regime. Manchester City Council appears to be the local highway authority, reporting road condition to the Department for Transport's road condition statistics (shares of principal and non-principal classified roads where maintenance should be considered, from machine surveys), with a multi-year highways investment programme approved in council executive papers, delegated decisions on planned maintenance, and, since the Department for Transport's funding conditions, a local highways maintenance transparency report. Pothole reports go through the council's online form. If that holds, Manchester tests an English metropolitan council whose condition figures are national and comparable, and whose programme figures sit in committee papers.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | DfT road condition indicators for Manchester by road class | `measured_condition` |
| Transparency | A local highways maintenance transparency report required by DfT funding | `measured_condition`, `spending`, `program_output` |
| Programme | The highways investment programme, planned maintenance and resurfacing schemes in executive and delegated papers | `spending`, `program_output` |
| Oversight | Scrutiny committee reports on highways; national audit or industry surveys | depends on content |
| Demand | Pothole reports to the council and FixMyStreet | `reported_demand` |
| Output | Potholes repaired and repair times in council performance reports | `program_output`, `response_time` |

## Things to watch for in later behaviors

- **City council, not the conurbation.** Keep Manchester City Council's network apart from Greater Manchester totals; never add or substitute TfGM or GMCA figures.
- **Condition indicators are not PCI.** The national indicators are shares of road length in a band, by road class, from machine surveys with their own methods; unclassified roads may use a different survey. Record indicator, class, year and method; do not convert.
- **Industry surveys are surveys.** The annual ALARM survey reports what authorities said, not a measurement; label it plainly if used.
- **Financial year.** April to March; keep the year as stated.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank Manchester against another council.
- **Record-level data.** FixMyStreet and council systems publish individual reports with locations and free text. Rule 7 applies: aggregates only.
- **Currency.** Pounds sterling; no conversion without a cited rate.
- **Identifiers.** Any table or dataset id in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does Manchester publish a local highways maintenance transparency report, and which year?
2. What did the highways investment programme commit and deliver, by year?
3. Is there a scrutiny report with pothole repair times against a target?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

Twelve sources listed, found by web search only; no page was opened. Manchester's council papers are well indexed on democracy.manchester.gov.uk. The strongest leads are the annual highways reports to scrutiny: Highways Condition of the City 2022/23 and Highways State of the City 2021/22, with an addendum. Also the signed 2025/26 planned maintenance delegated decision, the highways asset management policy and strategy, a reactive maintenance programme paper (date unconfirmed), a 2017 internal audit follow-up to the Audit Committee, a customer report annex that may be a satisfaction survey, three council pages (road maintenance summary, planned maintenance, reporting a dangerous defect) and the Department for Transport's road condition data tables landing page. Spaces in the democracy site's URLs were written as %20, the same address as the search result.

Open questions: whether a 2023/24 or 2024/25 Highways Condition of the City report exists (none came up); whether the council has published a local highways maintenance transparency report (neighbouring Trafford and Cheshire West have; Manchester's did not surface by that name); what the customer report annex is. Older scrutiny papers from 2016 to 2018 were found and passed over for now. A Local Government Ombudsman decision on a Manchester highway repair came up and was not listed (it concerns an individual complaint).

## Extract result (2026-12-28)

No claims written; the city goes back to discovered. Eleven of the twelve sources could not be fetched: the council's site (democracy.manchester.gov.uk and manchester.gov.uk) refused the robots.txt request with HTTP 403 for every committee paper and council page. The one archived source, DfT's road condition data tables page, is only a list of links to spreadsheets and gives no Manchester figure, so the archives yield no usable claim. Four DfT tables by local authority, linked from that archived page, were added as listed: RDC0120 (red share of classified roads), RDC0122 (red, amber and green shares of classified roads), RDC0130 (red share of unclassified roads) and RDC0321 (lengths treated). London's extract read the same family of ODS tables with the standard library, and that reader can be reused. The fetch workflow should take them on its next run.

## Leads for version 2

- The council's highways condition reports to scrutiny, its transparency report and its planned maintenance decisions, from a fetcher the council's sites allow.
- DfT's 2026 release on road conditions in England, for England-wide context (Leeds archived it).

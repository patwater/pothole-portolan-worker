# Columbus, Ohio: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Columbus is one of them.

## Data regime (appears to be)

A 311 and press-release regime with possible portal data. The Department of Public Service appears to run a pothole hotline through the 311 Customer Service Center and to announce potholes filled and lane miles resurfaced each season. An open data portal may carry 311 requests or resurfacing segments. A pavement condition rating may exist inside a resurfacing or capital improvement programme, and Ohio's Auditor of State runs performance audits of local governments. If that holds, Columbus tests a large Midwestern freeze-thaw city whose figures come mostly from programme outputs and budgets rather than a published condition report.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Output | Potholes filled, lane miles resurfaced | `program_output` |
| Spending | Resurfacing lines in the capital improvement budget | `spending` |
| Demand | 311 pothole requests | `reported_demand` |
| Condition | A pavement condition rating, if published | `measured_condition` |
| Oversight | City Auditor or state performance audits | `policy`, `response_time` |

## Things to watch for in later behaviors

- **Outputs are not condition.** Potholes filled and miles resurfaced are `program_output`; they say what crews did, not how good the roads are.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** 311 tables can hold addresses and free text. Rule 7 applies: aggregates only, and an ArcGIS feature layer of requests must not be listed.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Does the city publish any pavement condition figure, and from which survey?
2. Is there a repair target for pothole requests, and any reported result against it?
3. Does any audit cover street maintenance?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

11 sources listed, found by web search only; no page was opened. City pages: street selection for resurfacing, the resurfacing programme, report-a-pothole and the department FAQ. Budget: the 2025-2030 Capital Improvements Program, the 2025 capital budget and the FY2026 proposed operating budget. An old city news release on a pothole push. Press as leads: Axios on a 2023 high-tech street survey and on 2024 pothole counts, and WOSU on 87,000 potholes fixed in 2014.

Thin spots. No published pavement condition report or index turned up; the 2023 survey that Axios describes is the main lead. No audit of street maintenance by the City Auditor or the Auditor of State turned up; the state's performance audits found were of ODOT and other cities. A 311 service request map service exists on the city's ArcGIS server, but it serves individual requests as map features and was not listed (rule 7); no aggregate or dashboard view turned up. Several city addresses are on the old site (Templates/Detail.aspx, /publicservice/) and may redirect or be gone. Axios may refuse bots.

Open after this run: what the 2023 survey measured and whether the city published its result; whether the operating budget's Public Service section reports pothole or resurfacing measures; whether any repair target for potholes is stated.

## Extract result (2026-12-28)

Six claims. Script: `scripts/extract_columbus.py`.

- **Repair speed.** The report-a-pothole page says that on average over 90 percent of reported potholes are filled within three days, with no period or data behind it. Potholes reach crews both through 311 requests and through the department's own street maintenance investigators.
- **Resurfacing capital.** The 2025 Capital Improvement Budget (dated July 28, 2025) Resurfacing Projects category total, checked against its six project totals; it includes carryover. The FY2026 proposed operating budget's capital section gives the recurring resurfacing project an estimated 2026 cost.
- **Street maintenance division.** The FY2026 proposed operating budget gives the Infrastructure Management division (pothole repair, snow and ice, sweeping) in the street construction, maintenance and repair fund: 2024 actual and 2026 proposed, the latter checked against the division's expense breakdown. Not a pothole budget.
- **2014 repairs.** A WOSU report of April 2014 relays the city's count of potholes fixed since January 1, cross-checked against the two period counts it gives.

Not written:

- **No condition index.** None of the archives gives a pavement condition rating for Columbus streets. The page on how streets are picked for resurfacing returned 404, and both Axios reports (the 2023 street survey and the 2024 pothole counts) refused the fetch with 403.
- **Lane miles.** The city's pages disagree: 5,678 lane miles on the resurfacing page, over 6,000 on the report-a-pothole page, about 6,000 on the FAQ, and 5,709 in the operating budget's city profile. The 2014 WOSU report gives 6,387. No claim is written; the dossier mentions the disagreement without a figure.
- **Operating budget performance measures.** The Public Service performance measures cover refuse, recycling, inspections and bridges, not potholes or resurfacing.
- **The 2025-2030 CIP** repeats the resurfacing line already taken from the 2025 capital budget and the 2026 proposed budget.
- **No 311 counts.** No aggregate of 311 pothole requests was among the sources.

## Leads for version 2

- The city's own report or presentation on the 2023 citywide street survey that Axios described, which may give an index, scale and share surveyed.
- An official copy of the street selection page (now on the new city site) for the rating used to rank streets.
- An aggregate count of 311 pothole requests, if the city publishes one as a dashboard rather than as point features.
- The adopted 2026 operating budget, to replace the proposed figures.

## Assess result (2026-12-28)

Script: `scripts/assess_columbus.py`. All six claims re-derived by a second path: the resurfacing capital category from its funding-source lines rather than its project totals, the Infrastructure Management figures from the all-funds summary table rather than the department's table, the 2014 count from the headline. Two supported (2024 actual Infrastructure Management spending, 2025 resurfacing capital budget). Four provisional: the fill rate (undated self-description with no data), the two 2026 figures (proposed budget) and the 2014 press figure.

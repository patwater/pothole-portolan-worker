# Indianapolis, Indiana: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Indianapolis is one of them.

## Data regime (appears to be)

A consolidated city-county regime with a capital plan and a request tracker. Indianapolis and Marion County appear to share one government (Unigov), with the Department of Public Works maintaining streets across most of the county. The Mayor's Action Center appears to take pothole requests by phone and through an app, and a public request tracker or dashboard may report counts and closure times. DPW appears to publish a multi-year capital or infrastructure plan with resurfacing lines, and may rate pavement condition with a pavement management system that feeds the state's asset management reporting. Indiana requires local road agencies to file asset management plans to receive state Community Crossings matching grants, which may give a condition figure on a state scale. If that holds, Indianapolis tests a freeze-thaw consolidated government whose condition figure may come from a state grant requirement rather than a stand-alone city report.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Mayor's Action Center pothole requests | `reported_demand` |
| Output | Potholes filled, lane miles resurfaced | `program_output` |
| Spending | Resurfacing lines in the DPW capital plan and budget | `spending` |
| Condition | A pavement rating from DPW or an Indiana asset management plan | `measured_condition` |
| Oversight | City-County Council or state audit reports on streets | `policy`, `response_time` |

## Things to watch for in later behaviors

- **City or county.** Figures may cover Marion County, the consolidated city, or DPW-maintained lane miles only; the excluded towns and state routes differ. Record the network each figure covers.
- **Index.** Indiana local agencies may rate roads on a PASER scale of 1 to 10, not a 0 to 100 PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert between scales.
- **Outputs are not condition.** Potholes filled and miles resurfaced are `program_output`.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request trackers can hold addresses and free text. Rule 7 applies: aggregates only, and no feature layer or row download of requests may be listed.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Does DPW publish a pavement condition figure, and on which scale?
2. Does the Mayor's Action Center publish pothole counts or closure times in aggregate?
3. Is there an audit or council report on street maintenance or pothole response?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

11 sources listed, found by web search only; no page was opened. Condition: the Indianapolis MPO's October 2021 Central Indiana local road conditions presentation, which has a DPW section, and the MPO roadway page. State context: Purdue LTAP's Indiana Local Road and Bridge Report of August 2024 and INDOT's Community Crossings grant page. Funding: an IU Public Policy Institute transportation funding report (subject unconfirmed). Press as leads: IBJ on the reported $1 billion annual funding gap, WTHR on road condition and budget, Axios on pothole counts (2025) and patching (2026), WRTV on 157,000 potholes filled, and Mirror Indy on DPW's road budget.

Thin spots. No indy.gov page came up in any search, including site-restricted ones: not the DPW pothole page, the capital plan, the budget book or a performance report. indy.gov may be poorly indexed or may block crawlers; Fetch may meet the same. No audit of street maintenance by the city's Office of Audit and Performance or the State Board of Accounts turned up. The city's Pothole Viewer is an ArcGIS map service of individual Mayor's Action Center requests (gisportal.indy.gov, PotholeViewer/MACRequestsCombined); it serves requests as map features and was not listed (rule 7); no aggregate view turned up. Axios and IBJ may refuse bots or sit behind a paywall. Most of the list is press, so official figures depend on the MPO deck and the Purdue report.

Open after this run: what index and scale the DPW section of the MPO deck uses (PASER is the guess); whether a current DPW capital plan or budget book with resurfacing lines is published as a PDF; whether the city states a pothole repair target.

## Extract result (2026-12-28)

Ten claims, all from press. Script: `scripts/extract_indianapolis.py`.

- **No city publication was archived.** The MPO's 2021 local road conditions deck with the DPW section was refused (robots.txt 403), INDOT's Community Crossings page returned 404, and the WTHR and both Axios reports were unavailable. No indy.gov page was ever listed.
- **HNTB report via the IBJ.** The Indianapolis Business Journal article (dated March 15, 2022 in the page's structured data; the visible dates on the page belong to sidebar items) reports a Department of Public Works report by HNTB: average PCI of 59 for thoroughfares and 51 for residential roads, goals of 65 and 63, a yearly pavement need (checked against the article's itemised list), an annual transportation funding gap that is mostly sidewalks, and $179 million in capital transportation spending in 2021 from the DPW capital plan. Mirror Indy (September 2025) calls the HNTB work a 2019 study; the IBJ article's date and its references to 2021 spending and 2022 base funding point to 2022. The dossier follows the IBJ and notes the discrepancy.
- **WRTV, April 2025.** The department's spokesperson: about 157,000 potholes filled by mid-April 2025, and about 8,200 more pothole reports than at the same point in 2024. The report also says about 11,000 reports had been closed, but it is not clear of what total, so no claim is written for it.
- **Mirror Indy, September 2025.** The department's 2026 budget as proposed, and the additional state road funding available if matched.

Not written: Purdue LTAP's Indiana Local Road and Bridge Report (August 2024) rates local roads statewide with PASER from the pavement asset management plans that agencies file, but pools Marion County with all cities and towns, so it gives no Indianapolis figure. The IU Public Policy Institute report (January 2025) is about rural roads and excludes Marion County. The MPO roadway page links reports without figures and warns that their data can be two years old.

## Leads for version 2

- The HNTB transportation infrastructure report itself (DPW, 2022), for the PCI method, survey year and share surveyed.
- The MPO's local road conditions deck with its DPW section, if robots.txt allows a later fetch, and Indianapolis's own pavement asset management plan as filed with Purdue LTAP.
- An aggregate count of Mayor's Action Center pothole requests, if published as a count rather than as map points.
- The adopted 2026 budget and the DPW capital plan from indy.gov.

## Assess result (2026-12-28)

Script: `scripts/assess_indianapolis.py`. All ten claims re-derived from the parsed pages, the pavement need from the article's itemised list and the pothole count from the WRTV headline. All stay provisional: no city publication was archived. The reported-demand statement was reworded in Extract to say plainly that it counts requests.

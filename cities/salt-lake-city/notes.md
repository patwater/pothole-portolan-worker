# Salt Lake City, Utah: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Salt Lake City is one of them.

## Data regime (appears to be)

A bond and condition-index regime. Salt Lake City appears to rate its streets with a pavement condition index from a pavement management system, and to have funded street reconstruction through a voter-approved streets bond (around 2018) and a local sales tax option, reported through the Engineering Division's capital plans. The Streets Division appears to take pothole reports through the SLC Mobile app or a 311-style line, and the city may publish performance measures in its budget. The state auditor or the city's own internal audit may have reviewed street maintenance. If that holds, Salt Lake City tests a mid-sized western freeze-thaw city whose condition figure is tied to bond reporting.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition index from a pavement management system | `measured_condition` |
| Spending | Streets bond and sales tax reconstruction spending, street maintenance budget | `spending` |
| Output | Lane miles reconstructed or treated, potholes filled | `program_output` |
| Backlog | Deferred maintenance or funding need | `backlog` |
| Demand | Pothole reports through the city's app or call line | `reported_demand` |

## Things to watch for in later behaviors

- **Bond reporting.** Bond figures cover several years; keep the period and what each figure includes.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **City or region.** Salt Lake County and UDOT maintain some roads in the city; record the network each figure covers.
- **Outputs are not condition.** Lane miles and potholes filled are `program_output`.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request datasets can hold addresses and free text. Rule 7 applies: aggregates only, and no feature layer or row download of requests may be listed.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Which index does the city publish, on which scale, and from which survey year?
2. What did the streets bond deliver against what it promised?
3. Is there a pothole repair target, and any reported result?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

12 sources listed, found by web search only; no page was opened. Condition is the strongest strand: the 2017 Salt Lake City Pavement Condition Report, the council office's item on the survey results, and three editions of the Engineering Division's six-year plan executive summary (May 2019, 2020, 2022), which may give a condition trend and the funding gap. Bond and output: the city's December 2025 announcement on the streets bond close-out and the April 2023 Pothole Palooza announcement. Budget: the FY2026 Capital Improvement Program book and the council staff overview of the FY2026 budget. Policy: the Streets Division road maintenance page. Press: KUTV and the Deseret News on spring pothole blitzes.

Thin spots. The latest condition survey found is 2017; whether a newer survey exists, or the six-year plans carry newer index values, is open. No audit of city street maintenance turned up: the audits found were Salt Lake County's (county class B roads, 2013) and the Utah Legislative Auditor General's on UDOT, neither about city streets. No 311 or app request aggregate turned up, and none was listed. Several city documents sit on slcdocs.com rather than slc.gov; both look official. The KUTV headline figure needs checking against the city's own number.

Open after this run: whether a survey newer than 2017 has been published; the index name and scale the city uses; what the 2018 streets bond promised against what the close-out reports.

## Extract result (2026-12-28)

15 claims. Script: `scripts/extract_salt_lake_city.py`. Five sources were fetched and all five are real documents. Seven slc.gov sources were refused with HTTP 403 at fetch (the council's survey item, the three six-year plans, the bond close-out announcement, the road maintenance page and the 2023 Palooza announcement), so the newer condition trend, the bond's results and any published repair standard could not be read.

- **Condition, 2017.** The 2017 Pavement Condition Report (by Data Transfer Solutions for the city) gives the OCI from an automated survey in June and July 2017 covering nearly all centerline miles (the coverage share is cross-checked against the miles). Claims: the segment average; asphalt and concrete averages, which average to the budgeting figure in section 7.2; the arterial and collector figure; the share rated Poor or worse (the seven bands sum to 100); and the pothole share of asphalt distress. The report's two network figures (a segment average and a budgeting average of the two surface types) differ, and both are explained in the claims.
- **Need.** The modelled budget for the report's five-year scenario to raise the index, summed from its table.
- **Spending.** The FY2026 Mayor-recommended street reconstruction and overlay programmes (the reconstruction total equals the sum of its funding sources in the Capital Improvement Program book; the overlay amount matches), an added pothole allocation from one-time revenue, and the size of the Streets Reconstruction Bond.
- **Outputs and policy (press).** The 2024 Palooza week's count and repairs in 2024 (Deseret News, April 2025); a 48 to 72 hour repair goal quoted by the Public Services director; a KUTV figure of over 63,000 potholes in five days in April 2023, which is far above the 2024 week's count and is kept with that caveat.

No count of resident pothole reports was found.

### Leads for version 2

Not added to sources.yaml in this run.

- The seven sources refused with HTTP 403 should be retried; the six-year plans may give a condition trend after 2017.
- The Funding our Future site, named in the council staff overview, for the streets bond's results.
- The city's pothole tracking website, mentioned by the Deseret News, for counts of reports (which would stay reported demand).

## Assess result (2026-12-28)

Script: `scripts/assess_salt_lake_city.py`. All 15 claims re-derived from raw PDF lines or parsed HTML, repeating the internal checks (bands sum to 100, coverage against miles, surface averages against the budgeting figure, the scenario's five rows, the reconstruction total against the CIP funding sources). 9 supported: the 2017 OCI figures and Poor-or-worse share, and the FY2026 budget figures. 6 provisional: the pothole share of asphalt distress (base not stated), the modelled scenario budget, and the four press figures. None speculative.

Appendix A of the 2017 report lists every surveyed segment by street and address range; it was not used, and no segment-level figure appears in the claims or the dossier.

## Draft result (2026-12-28)

`dossier.md` written from all 15 claims (9 supported, 6 provisional). The 2017 OCI figures carry the report's own explanation of its two network averages. Press figures are labelled as such, and the unreconciled 2023 count is said plainly. Gaps listed: a survey newer than 2017, report counts, a published repair standard and achieved times, the bond's results, an audit, and total pothole spending.

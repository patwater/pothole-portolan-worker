# Portland, Oregon: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Portland is one of them.

## Data regime (appears to be)

A published-survey and audit regime. The Portland Bureau of Transportation (PBOT) appears to report pavement condition in a recurring asset status and condition report, with a deferred maintenance backlog, and the elected City Auditor appears to have audited street maintenance. Pothole reports appear to go through a city reporting app and the 311 service rather than a published request table. A local gas tax programme for street repair may report paving and pothole outputs. If that holds, Portland tests a city whose condition figures come from an asset report rather than a dedicated pavement report, and whose demand strand may be thin.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Pavement condition in an asset status and condition report | `measured_condition` |
| Backlog | Deferred pavement maintenance and the funding gap | `backlog` |
| Oversight | City Auditor reports on street maintenance | `policy`, `program_output` |
| Spending | Street maintenance and a local gas tax programme | `spending` |
| Output | Potholes filled, lane miles paved | `program_output` |
| Demand | Pothole reports through an app or 311 | `reported_demand` |

## Things to watch for in later behaviors

- **Index.** PBOT may report condition as shares of the network in good, fair and poor bands rather than as a 0 to 100 index. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Asset report vs pavement report.** An all-assets report may restate pavement figures from a separate pavement management system; prefer the most direct source and note any difference.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and work order datasets can hold addresses and free text. Rule 7 applies: aggregates only.
- **Identifiers.** Any page or report name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does PBOT publish a dedicated pavement condition figure, and in which year was it surveyed?
2. Has the City Auditor published a street maintenance audit with response or paving figures?
3. Is there any published count of pothole reports or repairs, or a repair target?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

12 sources listed, found by web search only; no page was opened. Condition and backlog: the 2021 Citywide Asset Management Report, the 2018 Citywide Assets Report (an earlier edition for the trend), a citywide pavement map and PBOT's asset management page. Oversight: the City Auditor's 2013 transportation funding audit (a PDF) and two audit news releases, on Fixing Our Streets (2019) and on asset management (2025). Outputs and spending: the Fixing Our Streets 2025 annual report (a revised draft), the FY 2024-25 road maintenance summary and a 2024 pothole campaign news item. Policy: the report-a-pothole page. Statewide: ODOT's 2025 infrastructure condition report.

No 311 or pothole request dataset turned up, so the demand strand is likely empty for version 1. Many search results were documents on efiles.portlandoregon.gov with no title in the result; none was listed because their subject could not be confirmed. The two audit entries are news pages; the full reports may be linked from them and would be listed in a later run.

Open after this run: whether the 2021 asset report gives a numeric index or condition bands, and on what survey; whether a newer asset status and condition report exists; whether PBOT states a pothole repair target.

## Extract result (2026-12-28)

24 claims. Script: `scripts/extract_portland.py`. Every source but the report-a-pothole page was opened; all archives are real documents, none a block page.

- **Condition, 2024.** The citywide pavement map ("Pavement Condition, 2024", updated February 2025) gives an average PCI for busy streets, local streets and the city. The lane-mile weighted average of the two classes rounds to the citywide figure. The map gives the 0 to 100 scale and the Poor and Very Poor bands, but no survey method or share surveyed.
- **Condition, other years.** The bureau's March 2024 news release gives the PCI in 2008, when tracking began, and a network figure one point off the map's. The 2018 Citywide Assets Report gives a share of improved pavement in poor or very poor condition. ODOT's 2025 report lists Portland's own federal-aid road miles by good, fair and poor, unverified by ODOT.
- **Need and backlog.** Pavement unmet need by street class as of June 30, 2021 (busy plus local equals the paving total in the text); the 2025 Fixing Our Streets report's annual need to reach a state of good repair; the 2018 repair, rehabilitation and replacement gap for all transportation assets.
- **Spending.** Paving maintenance funding 2008 to 2024 and the unit cost of a pothole (news release); the annual pavement allocation (a range) and the Fixing Our Streets pothole budget and spending to the end of 2025; first-cycle pavement repair (2021 report); the 2013 audit's cut in contract paving.
- **Outputs and demand.** Potholes filled in the March 2024 campaign and in the winter before it; lane-miles paved with the fund in 2025 (district figures sum to the total); early fund outputs from the 2018 report. One count of pothole reports in two weeks of 2024, after a public appeal, kept as reported demand.
- **Policy.** A 30-day goal from report to repair, stated in the news release.

Not written: the asset management page (a document list and asset quantities); the 2019 audit release (8 of 59 projects done before 2019, kept for prose); the 2025 audit release (citywide, not pavement, funding gaps); the FY 2024-25 road maintenance page (a list of street segments, not aggregated); the report-a-pothole page (says repair times vary, states no target).

The Fixing Our Streets 2025 report is marked "Revised Draft - September 8, 2026"; its claims carry that caveat.

### Leads for version 2

Not added to sources.yaml in this run, so the draft can go ahead.

- The asset management page links the 2025-26, 2024 and 2023 Citywide Assets Reports, the 2022 maturity and funding assessment, the Asset Status and Condition Report FY19/20, and four district pavement maps. The newer asset reports would give a recent condition distribution and unmet need.
- The bureau's pothole map and PDX Reporter, linked from the news release, may give counts of reports; any such count stays reported demand.
- The full 2019 and 2025 audit reports, linked from the news pages.

## Assess result (2026-12-28)

Script: `scripts/assess_portland.py`. All 24 claims re-derived by a second reading (raw PDF lines, parsed HTML), with internal cross-checks where a source allows: the map's citywide PCI against the lane-mile weighted average of its two classes, the 2021 unmet need against its ten-year annualised column, the 2018 repair gap against the appendix total, the 2025 lane miles against the district columns, and ODOT's row against its total. 12 supported, 12 provisional: everything from the Fixing Our Streets report marked as a draft, ODOT's unverified city-submitted miles, the 2008 and March 2024 PCI from a news release, the 2018 poor share (no survey date or basis), the undated two-week report count, and two rounded prose figures. None speculative.

## Draft result (2026-12-28)

`dossier.md` written from all 24 claims (12 supported, 12 provisional). The bureau's index, the ODOT bands and the 2018 share are kept apart and not converted. The one report count sits alone under residents' reports with its disclaimer. Gaps listed: survey method and coverage, a recent condition distribution, report counts over time, achieved repair times, yearly potholes filled, audited pavement spending, and the full audit reports.

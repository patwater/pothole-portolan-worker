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

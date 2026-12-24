# Cincinnati: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Cincinnati is one of them.

## Data regime (appears to be)

A US performance-dashboard regime. Cincinnati appears to publish 311 requests, pothole service requests among them, on its open data portal, alongside performance dashboards and a pavement condition index from its transportation department. If that holds, Cincinnati tests a city that turns its own request data into published targets.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 pothole service requests | `reported_demand` |
| Repair performance | Time to fill a pothole, possibly against a target | `response_time` |
| Condition | A pavement condition index for city streets | `measured_condition` |
| Spending | Street rehabilitation in the capital budget | `spending` |

## Things to watch for in later behaviors

- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is there a pothole response target, and is performance against it published?
2. What index and scale does the city use for pavement condition?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

9 sources listed, found by web search only; no page was opened. Cincinnati publishes a consultant's 2025 pavement condition survey and a PCI search, has an internal audit of pothole repair operations from 2023, and runs CincyInsights dashboards on top of its open data. The search did not return the 311 dataset's own address on the city portal. Open after this run: that dataset and its pothole code; the PCI's scale and share of network surveyed.

## Extract result (2026-12-24)

66 claims written, all provisional, by `scripts/extract_cincinnati.py`.

- **2025 pavement evaluation report** (Roadway Asset Services, dated March 2026; data collected August 10 to September 18, 2025). Network average PCI 61 (ASTM D6433-11, 0 to 100), the share of rated centerline miles in each of the seven bands, the backlog share (PCI below 40, about 21.6 percent), 984.43 of 1,012.07 centerline miles rated (97.27 percent, the share surveyed), the share of asphalt segments with low and moderate potholes in the distress inventory, and three budget-model figures: the fix-all need, the steady-state budget of about 21 million dollars a year, and the 20.35 million dollar annual budget the scenarios used. Internal tensions recorded as caveats: the scenarios start from a PCI of 60.3, not 61; the backlog sentence cuts at 40 and names a Serious band the band table does not have.
- **Street Rehabilitation Program page.** 2,935 lane miles managed, an approximate 25 million dollar annual program, the stated 50 to 100 lane miles a year, an undated overall PCI of 67, and the cost-of-street-rehab table for FY2018 to FY2025 (capital budgets, the Capital Acceleration Plan through FY2021, rehab and preventive cost per lane mile, lane miles rehabilitated and given preventive maintenance). FY2024 and FY2025 are estimates; the page's notes also say FY2025 data is not yet available.
- **311 pothole page.** Crews respond within two weeks, often within a few days.
- **February 2023 release.** 643 pothole requests received (excluding duplicates), 691 closed and 2,039 potholes repaired, January 1 to February 9, 2023.
- **Internal Audit, July 2023.** All 16 sampled repair logs incomplete; crews of two to four may get up to 30 requests a day. The audit's main findings (no SOP, paper process, no systematic street inspection, the only metric "a reasonable amount of time") are qualitative and go in prose.
- **Not used for figures:** the WCPO story (February 2024; journalism, a lead to a DOTE report to council giving a PCI of 70) and the December 2016 CincyInsights launch release (no figure).

**Sources wished for:** the CincyInsights pothole dashboard or its open data dataset (yearly pothole request counts and days to close, aggregated); the DOTE report to council that WCPO cites; the city's approved capital budget for street rehabilitation; the 311 condition-rating page (HTTP 404 at fetch).

## Assess result (2026-12-24)

`scripts/assess_cincinnati.py` re-derived all 66 claims by a second path (the report's `pdftotext -raw` lines, the city pages through html.parser, the rehab table read cell by cell after each row label): 45 supported, 21 kept provisional, none speculative. The band table's miles sum to the rated total of 984.43, and the network PCI (61) and backlog share (21.6 percent) are each stated twice in the report and agree. Kept provisional: the network PCI (the scenarios start from 60.3 and the city page says 67), the backlog share (its cut at 40 does not match the band table), the undated page PCI, the three budget-model figures, the approximate 25 million dollar program and the stated 50 to 100 lane miles, every FY2024 and FY2025 table figure (estimates), the six-week 2023 counts, and the two audit figures. Before this run the stated-range statement was amended to name its year.

## Draft result (2026-12-24)

`dossier.md` written from all 66 claims (45 supported, 21 provisional). The condition section reports the 2025 survey (PCI 61, band table, backlog, coverage, the late-summer pothole distress shares) and treats the street rehab page's undated PCI of 67 as the city's statement, not set against the survey. Reported demand is the six-week 2023 count only, with the standard disclaimer. Spending and repair performance carries the 311 response window, the 2023 audit, the rehab program's FY2018 to FY2025 table and the consultant's budget-model figures. What could not be found: yearly request counts and close times (CincyInsights dashboard and dataset not archived), performance against any repair target, the basis of the page's PCI, earlier surveys, actual spending, and the 404 condition-rating page.

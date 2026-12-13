# Seattle: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, apps and levies are leads for Discover to confirm, not facts.

The supervisor added Seattle to the queue on 2026-12-12.

## Data regime (appears to be)

**A US city regime shaped by levy accountability.** Seattle's streets appear to be run by one department, the Seattle Department of Transportation (SDOT), which is likely to survey pavement condition and report a condition index. Residents appear to report potholes through a citywide service request app whose requests may be published on the city's open data portal. Much of the paving money appears to come from voter-approved transportation levies, which carry their own oversight committee and progress reports counting lane-miles paved and similar output. That last strand is what should set Seattle apart from San Francisco and Chicago: a reporting stream built to show voters what a levy delivered.

| Strand | What appears to exist | Kind when extracted | Lead (unverified) |
|--------|-----------------------|---------------------|-------------------|
| Condition | An SDOT pavement condition survey and index for arterial streets, possibly also for non-arterial streets, perhaps published as a dataset or in an asset management report | `measured_condition` | Not found yet. Index name, scale, survey year, share surveyed and method must be recorded |
| Demand | Pothole requests through the city's service request app and phone line, possibly published as a customer service request dataset on the open data portal | `reported_demand` | Not found yet. Whether a pothole category exists and since when is unknown |
| Repair performance | Potholes filled and response times, possibly on an SDOT performance page or dashboard | `program_output` or `response_time` | Not found yet |
| Spending and output | Levy progress reports and the oversight committee's papers, giving paving budgets and lane-miles paved by year; the city budget for street maintenance | `spending` (money) or `program_output` (lane-miles, never money) | Not found yet |
| Audit and oversight | Reports by the City Auditor or the levy oversight committee on paving or street maintenance | Depends on the content | Not found yet |
| Asset management | An SDOT status and condition report on its assets, including pavement, with a maintenance backlog estimate | `measured_condition` or `backlog` | Not found yet |

## Things to watch for in later behaviors

- **Which levy.** If more than one levy has funded paving, keep their periods, budgets and targets apart, and do not add figures across them unless a source does.
- **Arterial and non-arterial.** Condition and paving figures may cover arterials only. Record the street class for every figure.
- **Lane-miles are output.** Lane-miles paved or potholes filled are `program_output`, never `spending` and never a measure of condition.
- **Index.** Do not assume the index is a standard PCI. Record its name, scale and method as given, and do not convert without a cited crosswalk.
- **Demand is not condition.** Service request counts stay `reported_demand`, never sit beside a condition figure as a measure of the road, and never rank Seattle against other cities.
- **Record-level requests.** The request dataset, if it exists, holds addresses and free text. Rule 7 applies: aggregates only.
- **Fiscal periods.** The city budget may be biennial. Keep the period as each source states it.

## Open questions for Discover and Fetch

1. Does SDOT publish a pavement condition index, as a dataset or in a report, and for which street classes and years?
2. Is there an open dataset of service requests with a pothole category, and what date range does it cover?
3. Does SDOT publish pothole repair counts or response times?
4. What did the levy progress reports say about paving targets and lane-miles delivered, and who oversees them?
5. Has the City Auditor reported on pavement or street maintenance?
6. Is there an asset management report with a paving backlog estimate?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eighteen sources listed, found by web search only; no page was opened. Condition has a strong lead in an SDOT pavement types and condition document and the 2020 asset status and condition report (with a 2015 edition for comparison), plus the asset management page that may link a newer one; the street network dataset may also carry a condition field. Demand and repair have three open data leads: the customer service request dataset, an SDOT Pothole Status dataset, and the ArcGIS service behind it, all record-level and to be fetched as aggregates only. The levy strand is as rich as the scout expected: the current levy's 2025 annual report, its oversight committee's January 2026 materials and an April 2026 SDOT post, plus the earlier Levy to Move Seattle page and its Q3 2024 report. Oversight has one unconfirmed auditor report on SDOT and the auditor's report index.

Open after this run: the condition index's name, scale and street classes; whether the Pothole Status dataset records completion dates; and whether any audit covers pavement.

## Extract result (2026-12-13)

Thirty claims written by `scripts/extract_seattle.py`, all provisional until Assess. Every value is read from anchor text in an archived copy, with cross-checks where the source allows: the fact sheet's monthly pothole fills sum to its yearly totals, the 2020 report's condition shares sum to 100, and its text repeats the 2018 arterial PCI given in its table.

- **Condition.** The 2020 Status and Condition Report gives an area-weighted arterial PCI series for 2003, 2005, 2007, 2010, 2013 and 2018, the 2018 shares by rating for arterial and non-arterial pavement, and the major maintenance and reconstruction need from the labels of Figure 8.5. The older pavement types and condition page gives the principal arterial PCI for 2007 and 2010, the 2010 arterial Poor-or-below share, the 2010 deferred backlog and the 2012 non-arterial paving rate. The principal arterial figures cover a subset of arterials, so they do not belong in the all-arterial series.
- **Repair performance and output.** The pothole fact sheet gives fills for 2016 and 2017 and the three-business-day goal, which the potholes page repeats. The 2025 levy annual report gives potholes filled, the 72-hour share and target, spot paving lane-miles, and 2025 spending for the two paving programs.
- **A conflict to keep open.** The levy annual report gives 17,276 potholes filled in 2025, while the Levy Oversight Committee's January 2026 materials give 4,127 through Q3 2025. Neither source explains the gap. Both are claims, each with a caveat naming the other.
- **Demand.** The only figure is the fact sheet's undated "more than 5,000" requests a year. The three open-data listings are catalog pages with no counts.

Not used, with reasons: the 2015 status and condition report (the 2020 edition carries the same series and a later year); the Q3 2024 Levy to Move Seattle report and the April 2026 blog post (their figures repeat or are smaller pieces of figures in the annual report); the asset management, maintenance and paving pages, and the auditor index (no figures about pavement).

Leads for a later version: grouped counts by year from the Customer Service Requests dataset (pothole request type, `https://cos-data.seattle.gov/d/5ngg-rpne`) and from the Pothole Status dataset, and the Pavement Condition field of the Seattle Streets dataset, each as an aggregate query added with `scripts/add_query_source.py`. The ArcGIS service refused robots.txt, so these need the Socrata endpoint on data.seattle.gov.

## Assess result (2026-12-13)

`scripts/assess_seattle.py` re-derived all 30 claims by a second path: PDFs read with `pdftotext -raw` line by line, HTML through html.parser, and sums and shares recomputed from their parts. Twenty-two claims are supported. Eight stay provisional because the sources leave their meaning open: the non-arterial shares (two survey dates given), the two Figure 8.5 need figures (chart labels with no dollar year beside them), the undated "more than 5,000 requests a year", both 2025 pothole-fill counts (the 17,276 against 4,127 conflict), the "over 90%" 72-hour share (a lower bound with no counting method), and the 233 lane-miles repaved under the 2015 levy (scope not stated).

The first pass failed two claims, and both were fixed at the source rather than waved through. The repair-goal statement wrote "three" while the value is 3, so the statement now gives the numeral. The 233 lane-miles sit in their own bold element on the 2015 levy page, so html.parser hands the number over as a separate text part, and the derivation now reads across the joined text.

## Draft result (2026-12-13)

`dossier.md` v1 written from the 30 claims, with every number as a claim marker. While drafting, the claim units were cut back to plain nouns (potholes, lane-miles, percent, PCI points), because the renderer prints the unit after the value and qualifiers such as "(goal)" read badly in a sentence; the qualifiers already sit in each claim's statement and caveats. Extract and Assess were re-run after that change and give the same values and confidences. Two source disagreements are stated in the text rather than resolved: the 2025 pothole-fill counts, and the year of the Bridging the Gap levy (2007 on the older pavement page, 2006 on the 2015 levy page).

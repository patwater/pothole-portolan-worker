# San Diego: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; San Diego is one of them.

## Data regime (appears to be)

A US open data regime. San Diego appears to publish an Overall Condition Index for its streets from a citywide assessment, and its Get It Done app's requests, pothole repairs among them, as open data on the city portal. If that holds, San Diego tests a city with its own named condition index beside an app-based request feed.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A street Overall Condition Index from a citywide assessment | `measured_condition` |
| Demand | Get It Done requests with a pothole type | `reported_demand` |
| Repair performance | Close dates in the request data, potholes repaired counts | `response_time` |
| Spending | Street repair in the city budget | `spending` |

## Things to watch for in later behaviors

- **Fiscal year.** San Diego's fiscal year runs July to June; keep each source's fiscal year as it states it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is the condition index published as a network figure, by segment, or both, and in which survey year?
2. Does the Get It Done dataset code potholes separately and carry close dates?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

8 sources listed, found by web search only; no page was opened. San Diego has the fullest regime yet: a pavement management plan with yearly updates, a named condition index published segment by segment, a pothole request dataset from Get It Done with documentation, and audits by both the City Auditor and the Independent Budget Analyst. Open after this run: the index's scale and survey year, and whether the request data carries reliable close dates.

## Extract result (2026-12-24)

Sixty-three claims written, all provisional, by `scripts/extract_san_diego.py`. Every archive must name San Diego or the script stops.

- **Pavement Management Plan (January 2024).** The 2023 assessment: area-weighted network PCI 63 (ASTM D6433, ARAN with 3D laser crack scanning, February to August 2023, every street the Transportation Department manages, unpaved unimproved streets excluded; the share surveyed is not given as a number, so it is recorded as not stated). Nearly 34 percent of the network at PCI 54 or lower; PCI by street class (Table 2-1); the Council District range (57 in CD 2 to 69 in CD 5); the converted 2011 (54) and 2016 (71) scores, from OCI surveys that covered over 97 percent of the network; 6,613 lane miles; FY2024 allocations.
- **FY2026 update (April 2026).** FY2025 lane miles (381 maintenance plus 162 rehabilitation, 543 total; 24 by in-house crews), in-house and contractor cost per lane mile, the FY2026 goal (225 + 115 + 30 = 370), FY2026 funding (36 + 47 = 83 million dollars), the PCI goals (65 now, 70 originally), funding as a share of need, the ten-year scenarios (known funding, need and gap to hold 65 or reach 70; gaps written as `backlog`), the equity goal and selection share, the pothole notes (responds to all Get It Done pothole reports; about 14 percent of October 2025 repairs found proactively; about 29 percent of July to September 2025 completions in communities with equity needs), the four-year assessment cycle and the unimproved streets goal. The update's projected PCI values (65 at end of FY2025, 63 at end of FY2026, 52 by FY2036) are model output and were not written as condition.
- **IBA 25-16.** The seven PCI bands at the 2023 assessment (they sum to 100) and the PCI of streets in communities with equity needs (63). Its projected end-of-FY2025 row and district projections are model estimates and were not used.
- **Audit OCA-24-07.** Deferred maintenance backlog over 1.2 billion dollars, 38 miles of unimproved streets and 24 of alleys, 79 percent of allocated funds spent over six years, 71 percent or less of mileage goals in each of five years, the 500,000 dollar assessment request. Not written: the department's pre-survey estimate of PCI 50, which is an estimate, not a measurement (said in prose only).
- **Re-review OCA-24-11.** Over 28,600 Get It Done pothole requests in FY2023 (`reported_demand`), 30,000 to 40,000 potholes filled a year as reported by the department, the 3.95 million dollar pothole budget, about 2 million dollars of pothole and road-defect liability payouts since 2018, the crew goal of 10 requests per workday, and all nine patch trucks available on only 40 of 200 workdays. No average repair time is given; the department's KPI (working days to repair a reported pothole) is named but its value is not.
- **Get It Done tips page.** More than 3 million reports of all types since 2016.
- **Dataset pages** (pavement condition assessments, pothole repair requests): no aggregate figure; the CSV files were not archived. The pothole dataset page shows a sample record with a street address and free text; nothing from it was extracted.

**Sources wished for:** the 2023 pavement condition assessment CSV and the pothole repair requests CSV from data.sandiego.gov (to count requests by year and median days to close, aggregates only); the Transportation Department's KPI for average working days to repair a reported pothole (budget performance measures); the FY2025 Pavement Management Plan update itself.

## Assess result (2026-12-24)

`scripts/assess_san_diego.py` re-derived all 63 claims from the `pdftotext -raw` text (and html.parser for the tips page): 43 supported, 20 kept provisional, none speculative. Cross-checks: the FY2025 lane-mile parts add to the printed total, the FY2026 funding parts add to 83 million dollars, the FY2026 goal parts add to 370, the seven condition bands sum to 100, the network PCI of 63 appears in both the executive summary and section 2.2.1, and the known-funding figure is the same in all three scenario tables. Before this run the Get It Done total's statement was amended to say it counts service requests, which the mechanical check requires of reported demand. Kept provisional: converted 2011 and 2016 scores, approximate, lower-bound and ranged figures, the planning scenarios, and the pothole budget whose fiscal year is not stated.

## Draft result (2026-12-24)

`dossier.md` written from all 63 claims. Condition (the 2023 assessment, bands, street classes, districts, the converted 2011 and 2016 scores) sits under the survey heading; Get It Done counts sit under what residents reported, with the disclaimer; pothole operations, paving output, funding, the ten-year scenarios and unimproved streets sit under spending and repair performance. Model projections of PCI are named as projections and not given as figures.

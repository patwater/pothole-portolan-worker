# Sydney: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Sydney is one of them.

## Data regime (appears to be)

An Australian regime. The City of Sydney is a small local government area inside a large metropolis; it appears to publish datasets on its open data hub and to report road condition in asset management plans, as New South Wales councils must. If that holds, Sydney tests a city whose name covers far more than its council's roads.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Road condition in the council's asset management plan | `measured_condition` |
| Backlog | Infrastructure backlog ratio in annual reports | `backlog` |
| Spending | Road renewal spending | `spending` |
| Demand | Customer requests, if published | `reported_demand` |

## Things to watch for in later behaviors

- **Boundary.** The City of Sydney council area is small; never present its figures as the metropolis.
- **Currency.** Australian dollar spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which condition scale does the asset management plan use?
2. Does the council publish the backlog ratio and its method?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

3 sources listed, found by web search only; no page was opened. Sydney reports road condition through New South Wales' standard asset schedules, set out in the council's resourcing strategy. No request dataset turned up in this search.

## Extract result (2026-12-25)

Twenty-two claims written by `scripts/extract_sydney.py`, all provisional until Assess, from the two council attachments setting out the Resourcing Strategy (2024, and the draft 2026). Every figure is the City of Sydney council's, for the roads it manages, never metropolitan Sydney. Amounts are in "million Australian dollars", which the currency check accepts.

- **Condition, IPWEA / IIMM 1 to 5 scale.** From each strategy's asset condition table: road pavements' average condition (2.6 in both) with the latest assessment year (2019 in the 2024 table, 2022 in the 2026 draft) and the share satisfactory (condition 1 to 3; 95 and 91 percent). From the 2024 plan's road section (dated 30 June 2023): overall road surface condition 2.7 and approximately 5 percent in condition 4 or 5. From the 2026 draft: the 2025 condition assessment's 15.1 percent in condition 4 and 0.7 percent in condition 5, with targets of less than 4 percent and 0 percent.
- **Inconsistencies kept open, not resolved.** The 2024 document gives a 2019 latest assessment in one table and a 2022 survey in its road section; the 2026 draft's condition table still says 2022 while its technical levels of service cite a 2025 assessment; and the share in condition 4 or 5 rises from about 5 percent to about 16 percent between the two documents with no explanation. Each is named in the claims' caveats.
- **Defects.** Road defects identified each year, 2017/18 to 2022/23 (916 to 1,399); two endpoints written, the full series in the method. Kept as `program_output`: the plan does not say how defects are identified.
- **Reported demand.** 1,627 road-related customer requests in FY2024 (2026 draft). Kept apart from condition.
- **Spending and backlog.** Road network operating and renewal spend for 2022/23 (2024 plan, in thousands) and streets and structures spend for 2024/25 (2026 draft, in millions); the 2022/23 operating figure matches across the two plans. Sealed road surface course: cost to bring to satisfactory (condition 3 or better) at 30 June 2023 and 2025, and required against actual maintenance. The 2024 table's printed five-year operating average (10,978 thousand) is not the mean of its rows (10,987.4); recorded in the caveat.
- **Network.** 330 km of road surface in both documents.

Not written: the council-wide infrastructure backlog ratio (all asset classes, not roads); the condition distribution charts (bar labels in the extracted text cannot be tied to their grades with certainty); the full condition audit interval of every 4 to 5 years is given in a condition_index method note rather than as a claim. The NSW Office of Local Government source redirected to the office's home page and holds no guidance.

## Leads for version 2

Not added to sources.yaml in this run, so that the draft can go ahead; each needs Discover to confirm an address.

1. The City of Sydney's audited financial statements with Special Schedule 7 (Report on Infrastructure Assets), which the draft plan says its condition figures reflect, for a primary reading of the 2025 shares.
2. The NSW Office of Local Government special schedules guidance at a working address (the listed one redirected), for the definition of the condition grades and of "satisfactory".
3. The class-level streets and structures asset management plan that the draft says holds the detailed road pavement condition definitions and survey method.
4. Any customer request or pothole dataset on the City of Sydney's open data hub, for counts by year.
5. The adopted (not draft) 2026 Resourcing Strategy once council adopts it.

## Assess result (2026-12-25)

`scripts/assess_sydney.py` re-derived all 22 claims by a second path: both strategies as `pdftotext -raw` lines, where the condition tables come out column by column (row labels, then averages, years, next years and shares), the cost tables as one line of four figures under a two-line label, and the levels of service tables cell by cell; thousands were scaled to millions independently, and the 2022/23 operating figure was checked against the draft's. Eight claims are supported, all from the adopted 2024 strategy: the 2019 average condition and satisfactory share, the renewal intervention level, 2022/23 road operating and renewal spend, the 2023 cost to bring sealed road surfaces to satisfactory and the 2022/23 maintenance against required, and the 330 km network. Fourteen stay provisional: all ten from the draft 2026 strategy (a draft), the 2024 road surface condition and its share in condition 4 or 5 (survey year and basis not stated, and two latest assessments given), and the two defect counts (how defects are identified is not stated). The first pass failed five claims on the second reading path itself (a table row matched in the wrong table, a page break inside a table, a spacing difference); each was fixed by locating the right table, not by changing a claim.

## Draft result (2026-12-25)

`dossier.md` v1 written from all 22 claims, every number as a claim marker. The dossier keeps the council area distinct from metropolitan Sydney, sets the adopted 2024 and draft 2026 readings side by side without combining them, names the disagreements over the latest assessment and the jump in roads rated poor or very poor, keeps the single customer request count apart from condition with a disclaimer, and treats the defect counts as defect work rather than condition.

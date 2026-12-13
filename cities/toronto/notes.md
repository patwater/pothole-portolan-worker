# Toronto: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Toronto is one of them.

## Data regime (appears to be)

A Canadian asset-management regime. The city appears to publish 311 service requests as open data, pothole repair counts from Transportation Services, and pavement condition in its asset management plan, possibly as a pavement quality index rather than a PCI, with Auditor General reports on road maintenance. If that holds, Toronto tests a Canadian index and the asset management plans that Ontario requires.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Pavement condition in the city's asset management plan, possibly a pavement quality index | `measured_condition` |
| Demand | 311 Toronto service requests with a pothole type | `reported_demand` |
| Repair performance | Potholes repaired per year, possibly in news releases or a dashboard | `program_output` |
| Spending and backlog | Road rehabilitation budgets and a state-of-good-repair backlog | spending or backlog |
| Audit | Auditor General reports on road repair contracts or maintenance | depends on content |

## Things to watch for in later behaviors

- **Index.** Record the index name exactly; a pavement quality index is not a PCI.
- **Currency.** Canadian dollars; no conversion without a cited rate.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. What index does Toronto use, on what scale, and for which road classes?
2. Does the open 311 data have a pothole type and a date range?
3. How large is the reported state-of-good-repair backlog for roads, and how is it defined?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eleven sources listed, found by web search only; no page was opened. Toronto's sources lean on service standards and asset management rather than a published PCI. Leads are the potholes page, the 311 service standard dashboard, the corporate asset management plan release and the 2025 Transportation Services budget book. The Auditor General has many Transportation Services files, and two auditee index pages list them, but no pavement audit is confirmed; seven background files from 2023 to 2026 are listed so Fetch can read their titles.

Open after this run: whether Toronto publishes a pavement condition index; whether the 311 dashboard gives pothole repair times; which Auditor General files, if any, cover roads.

## Extract result (2026-12-13)

Eighteen claims written, all provisional, by `scripts/extract_toronto.py`.

- **2025 Budget, Transportation Services program summary.** Road condition for 2024 as the share of Major Roads (49 percent) and Local Roads (77 percent) in good or fair condition by the Pavement Quality Index, and the PQI poor thresholds (55 major, 45 local). 2024 is the first year reported this way, and the budget says the converted data will be refined. The pothole service level, potholes made safe within 4 days of an emergency request, as printed: 69 percent in 2022, 16 percent in 2023, a 50 percent projection for 2024, against a 90 percent target. The 2023 figure is far below the years on either side; it is taken as printed and Assess should check the layout. Potholes filled in 2024 (284,738; a footnote says almost 300,000), about 80 km resurfaced or reconstructed, the road rehabilitation backlog at the end of 2024 and projected to 2034, and the ten-year rehabilitation plan. Spending and backlog are in Canadian dollars, which the kind_units check reads as a currency.
- **Not written:** the budget's 2034 condition projections (38 and 50 percent good or fair), because a projection is not a measured condition; the corporate asset management release's citywide figures, which cover all assets, not roads.
- **Potholes page.** The 4-day repair standard. The budget's version is narrower (made safe, emergency requests).
- **Auditor General, utility cut audit (June 25, 2025).** About 35,000 utility cut permits a year. The at-a-glance PDF's figures (12 percent inspected a year, 22 percent of sampled permanent repairs with no inspection work order) are interleaved in two columns and were not extracted.
- **Other audits** (2017 bid rigging, 2023 winter maintenance follow-up, 2026 common themes and annual report) hold no road or pothole figure.

**For a later version:** the 311 service standard page links two 2025 dashboards that include potholes, `https://www.toronto.ca/wp-content/uploads/2025/10/8fda-311-Service-Standard-Dashboard-2025-Q1-Q2.pdf` and `https://www.toronto.ca/wp-content/uploads/2026/03/962d-CXD-Service-Standard-Dashboard-2025-Q3-Q4.pdf`. They were not listed now, so this version can go forward on the budget's figures; list them at the next Monitor or a second Discover.

## Assess result (2026-12-13)

`scripts/assess_toronto.py` re-derived all 18 claims by a second path (the budget's `pdftotext -raw` lines, the potholes page through html.parser): 12 supported, 6 kept provisional, none speculative. The raw reading prints the pothole service row as one line in column order, `69% 16% 90% 50%`, so the low 2023 figure is what the table says, not a layout slip. Kept provisional: the 2024 projection, the two 2034 backlog projections, potholes filled (the same document also says almost 300,000), the approximate 80 km and the approximate 35,000 permits. Before this run, the extract script was amended so whole-number backlog values are integers, the threshold, page and permit statements name their year, and the service target carries a caveat.

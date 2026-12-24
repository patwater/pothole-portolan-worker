# Nairobi: working notes

Behavior: Scout, 2026-12-13. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

Nairobi is the fifth of the original pilot cities in the agenda, proposed as a sparse-data regime.

## Data regime (appears to be)

A sparse-data regime split between two road authorities. Nairobi City County appears to maintain most local streets, while national bodies (the Kenya Urban Roads Authority for urban trunk roads, under the roads ministry) appear to maintain the major roads, so a pothole on one street and one on the next may belong to different agencies. There appears to be no open service request system that publishes pothole reports as data. What may exist is budget and audit material: the county budget and its implementation reports from the Controller of Budget, the Auditor-General's reports on the county and on the urban roads authority, Kenya Roads Board allocations from the fuel levy, tenders for road maintenance, and the authorities' own annual reports or road condition surveys. If that holds, Nairobi tests how a dossier reads when "not found" is the main finding.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Little or nothing published as data; complaints may appear in news or social media only | `reported_demand` |
| Condition | Possibly a national road condition survey that covers urban roads, as a share in good, fair and poor | `measured_condition` |
| Spending | County roads budget lines; road maintenance levy allocations to the urban roads authority and the county | `spending` |
| Repair output | Kilometres maintained or patched, if annual reports state them | `program_output` |
| Oversight | Auditor-General and Controller of Budget reports | `policy` or caveats |

## Things to watch for in later behaviors

- **Two authorities.** Record which authority each figure covers; a national figure is not a Nairobi figure unless the source breaks it out.
- **Fiscal year.** Kenya's fiscal year runs July to June; keep each source's fiscal year as it states it.
- **Currency.** Spending will be in Kenya shillings; a non-dollar spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Journalism.** Press coverage of potholes is likely to be the most plentiful material; it is a lead only, never a claim.
- **Record-level data.** Rule 7 applies: aggregates only.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the county or the urban roads authority publish any road condition survey for Nairobi?
2. Which county budget line and which levy allocation cover road maintenance in Nairobi?
3. Do the Auditor-General's reports on the county or the urban roads authority say anything about road maintenance or potholes?
4. Is there any public complaints channel whose counts are published?

## Scout result (2026-12-13)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-13)

Nine sources listed, found by web search only; no page was opened. Condition is likeliest in the Kenya Roads Board's Annual Public Roads Programme (FY 2024/25, with the FY 2021/22 summary for a second year) and its Road Sector Investment Programme, though these are national and may not break out Nairobi. Spending and repair output may be in the urban roads authority's FY 2022/23 accounts, the Auditor-General's reports on that authority and on its share of the road maintenance levy, and Nairobi City County's FY 2024/25 itemized budget. Two news stories are leads only. No complaints channel publishing counts turned up, which fits the sparse-data hypothesis.

The two Auditor-General entries are Parliament library item pages; the PDF links sit on those pages and are not listed until a page is fetched and the link read from it. Open after this run: whether any source breaks condition out for Nairobi; which authority each spending figure covers.

## Extract result (2026-12-24)

Two claims written by `scripts/extract_nairobi.py`, both from Nairobi City County's submitted 2024/25 budget estimates (April 2024), the only archived source with figures.

- **Written.** The Mobility and Works vote's share of the county budget as printed in the summary by votes: 11.04 percent of the total and 23.26 percent of the development budget. Kind `policy`: a share of a planned budget, not money spent and not a currency figure. Each share is checked against the shilling figures in the same row and the county total row. The vote covers roads and storm water, electrical, building works, transport and traffic, not road maintenance alone.
- **Held (Kenya shillings, proposal 2026-12-13-001).** The Mobility and Works total for 2024/25; the Roads delivery unit (Sp19.1 road and storm water drainage) total, recurrent plus development; and the Road Maintenance Levy Fund receipt, which matches the "RMF Projects" development line. They are written on the next Extract once the check accepts the currency.
- **No figures.** The two Auditor-General entries are Parliament library item pages; the PDFs behind them (the urban roads authority's Road Maintenance Levy Fund account for the year to June 2023, and its own accounts for the year to June 2024) were not archived. The Standard and Business Daily stories are leads only. The Business Daily story points to the Kenya Roads Board's road condition survey, which is the source to fetch.

**Sources wished for** (not listed now; the goal of this run is a draft from what is archived): the three Kenya Roads Board documents already listed (fetch failed on robots.txt), the two Auditor-General report PDFs linked from the item pages, the urban roads authority's accounts at a working address, the Controller of Budget's county budget implementation review for Nairobi (actual spending on roads), and any county or national road condition survey that breaks out Nairobi. No complaints channel publishing counts has been found.

## Assess result (2026-12-24)

`scripts/assess_nairobi.py` re-derived both claims from the budget's `pdftotext -raw` lines and recomputed each share from the row's shilling figures and the county total row; both agree to two decimals. Both kept provisional: shares of a submitted budget for a vote that covers more than roads.

## Draft result (2026-12-24)

`dossier.md` written around what is missing, citing the two budget-share claims. The Mobility and Works development share is the largest of any vote in the summary table (checked by reading the column). The held shilling figures, the unretrieved Kenya Roads Board and Auditor-General documents, the Kenya Roads Board value-for-money audit named in press coverage, and the missing complaints and repair data are each listed under what could not be found.

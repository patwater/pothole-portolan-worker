# Raleigh, North Carolina: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Raleigh is one of them.

## Data regime (appears to be)

A published-rating and open-portal regime. Raleigh's Transportation Department appears to survey city-maintained streets on a cycle and report a pavement condition rating, with resurfacing funded partly by transportation bonds and the state's Powell Bill street aid. The city's open data portal may publish SeeClickFix or 311 service requests, and the budget book or a performance dashboard may carry street maintenance measures. As in Charlotte, the state (NCDOT) maintains many roads inside the city, so the city network is only part of the street system. If that holds, Raleigh tests a second North Carolina capital-region city beside Charlotte, with bond-funded resurfacing and a split city and state network.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition rating for city streets | `measured_condition` |
| Policy | A condition goal and a resurfacing cycle | `policy` |
| Spending | Street resurfacing in the budget and capital programme, bond funds | `spending` |
| Output | Lane miles resurfaced, potholes repaired | `program_output` |
| Demand | Service requests for potholes | `reported_demand` |
| Response | A repair time target for potholes | `response_time` |

## Things to watch for in later behaviors

- **Which network.** City-maintained streets and state-maintained roads inside the city are separate; record which network every figure covers.
- **Index.** A pavement condition rating is not assumed to be a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Service request tables can hold addresses and free text. Rule 7 applies: aggregates only, and no feature layer or row download is listed.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Which year's survey does the current rating come from, and what share of the network was rated?
2. How much of the resurfacing budget comes from bonds, and does a bond report state miles delivered?
3. Does the city state a pothole repair time and report results against it?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

12 sources listed, found by web search only; no page was opened. City: the annual street resurfacing page, the 2024 resurfacing close-out and 2025 rejuvenation releases, the streets maintenance and repairs page, three budget documents (the FY2027 proposed budget book and budget in brief, the FY2026 manager's message), the 2026 bond referendum page and the internal audit reports list. Research: an NC State presentation on pavement condition mapping with the city. State and comparative: NCDOT's 2025 Powell Bill allocation (city-maintained street miles) and the UNC School of Government benchmarking page on asphalt maintenance and repair.

Thin spots. No city pavement condition report or survey PDF turned up; the rating may live only in the budget book or on the resurfacing page. No adopted FY2026 or FY2027 budget book turned up, only the proposed FY2027 book. A 2022 paving audit appeared on DocumentCloud without a publisher shown; it was not listed because it could not be tied to Raleigh. Service requests appear to go through SeeClickFix, whose pages are individual reports; none were listed (rule 7). The Powell Bill PDF's address had spaces in the search result; they are encoded as %20 with nothing else changed.

Open after this run: the current pavement condition rating, its scale and survey year; whether Raleigh is in the UNC benchmarking project; whether the city states a pothole repair time.

## Extract result (2026-12-28)

2 claims written by `scripts/extract_raleigh.py`. Ten of the twelve sources Discover listed were unavailable on 2026-12-28: every raleighnc.gov page answered HTTP 403 (the resurfacing page and releases, the streets maintenance page, the three budget documents, the bond referendum page and the internal audit list), and the UNC School of Government benchmarking page answered HTTP 404.

- NCDOT's 2025 Powell Bill allocation report: Raleigh's total State Street-Aid allocation for fiscal year 2025/2026 and its certified mileage of locally maintained streets. The population and mileage awards add to the total and the October and January halves equal it. Raleigh is above the 400,000 population threshold for which a 2023 session law sets the amount, and its mileage award does not follow the general per mile rate, which the script checks.
- The NC State smart cities whitepaper is a project proposal on pavement condition mapping with the city. It holds no measurement, target or figure about Raleigh's streets and names a researcher; no claim was written from it.
- No condition rating, request count, repair time, budget line or paving output was archived.

## Leads for version 2

- The city's pages on raleighnc.gov, if the 403 answer turns out to be a bot block that a supervisor can resolve: the annual street resurfacing page (rating method and condition goal), the 2024 resurfacing close-out, the budget books and the internal audit list.
- The UNC School of Government benchmarking report at a current address, since the listed one answered 404.
- The city's open data portal for an aggregate count of pothole service requests, and Powell Bill expenditure reports, which the allocation report says each municipality must file.

## Assess result (2026-12-28)

`scripts/assess_raleigh.py` re-derived both claims from `pdftotext -raw` lines, where Raleigh's row is split over five lines, re-adding the awards and halves. Supported (1): the certified street mileage. Provisional (1): the Powell Bill allocation, which is state aid allocated to the city and usable for more than resurfacing, not the city's own spending.

## Draft result (2026-12-28)

`dossier.md` written from the two claims. It says plainly that no condition rating, request count, repair target or city budget figure was archived, explains the Powell Bill allocation as state aid and the certified mileage as the size of the locally maintained network, and lists every refused source. The two archived PDFs were reviewed by hand for personal data: the allocation report is a public table of municipalities with a state office's public contact address; the whitepaper names its university project lead, which the dossier does not repeat.

# Tucson: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Tucson is one of them.

## Data regime (appears to be)

A voter-funded programme regime. Tucson appears to have run street repair on a dedicated sales tax approved by voters (Proposition 101 in 2017, and a renewal under Proposition 411 in 2022), with programme reporting through the Department of Transportation and Mobility, a pavement condition rating from a pavement management system, and a 311-style service request line (Tucson 311 / SeeClickFix-type app) for potholes. If that holds, Tucson tests a desert, heat-driven pavement regime where condition is reported mainly as part of a voter-approved programme's accountability, rather than through an open 311 dataset.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition rating or index from the city's pavement management system | `measured_condition` |
| Programme | Miles repaired or resurfaced under the voter-approved street sales tax | `program_output` |
| Spending | Sales tax revenue and street repair spending by year | `spending` |
| Oversight | A citizen oversight committee or city auditor reports on the programme | depends on content |
| Demand | Pothole service requests through Tucson 311 | `reported_demand` |

## Things to watch for in later behaviors

- **Programme versus network.** Miles treated under a ballot programme are `program_output`, not a measure of the whole network's condition.
- **Fiscal year.** Arizona cities use a July to June fiscal year; keep each source's year as it states it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the city publish a network condition index, and on what scale?
2. Is there a programme report or oversight committee report with miles and dollars by year?
3. Does Tucson publish 311 pothole requests on an open data portal, and in what form?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

Eleven sources listed, found by web search only; no page was opened. No city pavement condition report turned up as a standalone PDF; condition looks likely to sit inside programme material instead: the 2017 Better Streets presentation, two Bond Oversight Commission reports on the 2012 road bond (2016 and 2018), and two 2024 city presentations hosted by WTS International (State of the Streets and a Proposition 411 update). A board and commission PDF (`assets.tucsonaz.gov/share/bcc/42049.pdf`) came up in several searches but its subject is unconfirmed. The FY 2026 budget book landing page, the Street Maintenance and Report a Concern pages, the University of Arizona MAP Dashboard road conditions indicator (secondhand, major roads) and one KOLD press report round it out. No open 311 dataset was found; reports go through 311 and a reporting app, and no aggregate count surfaced.

Open questions: whether the city publishes a network condition index and on what scale; whether a current Proposition 411 oversight report exists on the city's own site; whether the WTS-hosted slides match a city-hosted copy. The 2022 election pamphlet was found but not listed, since it carries signed arguments from residents. No search result suggested a bot block, but tucson.com (press) was passed over as a likely paywall.

## Extract result (2026-12-28)

17 claims. Script: `scripts/extract_tucson.py`. All eleven archives opened; none is a block page. Two are mostly images: the August 2017 Better Streets presentation and the January 2024 State of the Streets slides carry only a little text, and the commission's 2025 report has its condition snapshots and financial pages as images. No OCR was available, so nothing is read from the images.

- **Condition.** The department's April 2024 Proposition 411 update says a share of neighborhood streets is very poor, with Overall Condition Index scores in a stated band. The index is defined (zero for failed pavement to a hundred for excellent, from a visual survey) in the department's 2017 presentation. No network average, survey year or share surveyed was found. Secondhand: the University of Arizona MAP Dashboard's 2015 roughness shares for principal arterials in the urban area, from federal data.
- **Need.** An estimated need for local streets, given identically in the 2017 presentation and the commission's 2018 report (cross-checked), and a larger estimate for all streets recorded in the 2018 meeting highlights.
- **Spending.** The 2012 road bond (the arterial and residential parts sum to the total; the 2017 presentation gives a different split, noted in the caveat); Proposition 411's projected collections (the two parts sum), annual budgets for neighborhood and collector streets, and taxes collected to March 2024.
- **Outputs.** Lane miles improved by the bond programme by July 2018; Proposition 411 neighborhood projects completed by April 2024, square yards resurfaced in 2023, and lane miles repaved, collector lane miles and the share of residential streets resurfaced from the commission's 2025 report; a press figure for potholes filled per day in March 2024.

Not written: the Street Maintenance and Report a Concern pages (reporting routes, no figures or targets); the budget book landing page (no figures); the 2016 bond commission report (kept for prose). No count of pothole reports was found: the KOLD headline speaks of reports daily but its body gives potholes filled and quotes only "hundreds of requests daily". The 2025 commission report names residents who spoke at meetings; none of that is used.

### Leads for version 2

Not added to sources.yaml in this run.

- The commission's 2025 report lists a June 2025 presentation on Proposition 411 performance, including its impact on pothole claims and paving costs; the presentation itself would carry the figures.
- The Tucson Delivers Better Streets website and its map, linked from the commission's report.
- The FY 2026 budget book's street maintenance and performance pages, behind the landing page.
- A city pavement management report giving a network OCI and the share surveyed, if one exists.

## Assess result (2026-12-28)

Script: `scripts/assess_tucson.py`. All 17 claims re-derived from raw PDF lines or parsed HTML, with cross-checks: the Proposition 411 split against its total, the bond's two parts against its total, the local-streets need against the 2017 presentation, and the commission's status page by pairing values with labels in raw column order. 4 supported (bond-programme lane miles to 2018, and Proposition 411 lane miles repaved and collector lane miles from the commission's report), 13 provisional: everything from slides hosted by WTS International, the MAP Dashboard's restated federal data, the press figure, the two need estimates recorded as remarks, the bond (two sources split it differently) and the resurfaced share (basis not stated). None speculative.

## Draft result (2026-12-28)

`dossier.md` written from all 17 claims (4 supported, 13 provisional). The city's OCI share for neighborhood streets and the dashboard's federal roughness shares are kept apart and not converted. No resident report count exists, and the dossier says so. Gaps listed: a pavement management report, arterial and collector condition on the city's index, report counts, a repair target and times, yearly potholes filled, audited spending, and the image-only pages.

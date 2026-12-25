# Sacramento: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Sacramento is one of them.

## Data regime (appears to be)

A California regime. Sacramento appears to publish 311 requests on its open data portal and to report a pavement condition index from its pavement management system. If that holds, Sacramento tests a state capital city under California's statewide local streets needs assessment.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Condition | A pavement condition index | `measured_condition` |
| Backlog | Deferred maintenance | `backlog` |
| Spending | Street maintenance spending | `spending` |

## Things to watch for in later behaviors

- **Statewide assessment.** A statewide report may restate city figures; prefer the city's own source and note any difference.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which survey year does the index come from?
2. Do the 311 records carry close dates?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

7 sources listed, found by web search only; no page was opened. Sacramento publishes a pavement condition report every two years or so, with a 2025 edition, and 311 incident maps. The 311 table's address is the open question.

## Extract result (2026-12-25)

30 claims. Script: `scripts/extract_sacramento.py`.

- **Condition.** The 2025 and 2022 Pavement Condition Reports give the network PCI (ASTM D6433 distress surveys on a rolling cycle: arterials and collectors every two years, about one-fourth of residential streets each year), PCI by functional class, the share of the network in Poor or Very Poor condition, and, in 2025, the district range and the PCI inside and outside disadvantaged areas. The 2022 report restates the 2020 report's network PCI, kept as a secondhand claim. The 2025 report says no inspection was done in 2023 and that year's figure was projected.
- **Backlog and need.** Unfunded backlog in both reports, cross-checked against the stated two-year growth and, for 2022, against the eight district backlogs on the maps. Ten-year scenario needs and current funding, each checked against its parts. The projected 2034 backlog under current funding is kept as a backlog projection; the projected 2034 PCI is left out because it is a model output, not a survey.
- **Program output.** Average potholes filled a year as stated in each report, lane miles treated (2008 to 2010 average, average since 2011, 2022 to 2024 total) and the spring 2026 pothole blitz from the city's news site, whose district totals add to the citywide figure.
- **Policy.** The PCI goal that defines a state of good repair, and the share of transportation funds committed to ADA compliance.

Not written: no count of pothole requests and no repair time was found in the archives. The street maintenance, 311 and incident map pages carry no pothole figures. The listed address of the 2020 report returned the Maintenance Services page, not the report. The 2025 district maps print their summary boxes in overlapping text layers that do not extract cleanly, so district figures come from the report's text only.

## Leads for version 2

- The 311 incident map page says the current 311 incident dataset, from April 15, 2020 onward, is on the city's open data portal; an aggregate count of pothole requests by year, with close dates if published, would give reported demand and response times.
- The 2020 Pavement Condition Report PDF itself, at its current address on the city's site.
- The Sacramento Transportation Authority's 2023 Regional Pavement Analysis, cited by the 2025 report, and the California Statewide Local Streets and Roads Needs Assessment, which the report uses for comparisons.

## Assess result (2026-12-25)

Script: `scripts/assess_sacramento.py`. All 30 claims re-derive from `pdftotext -raw` lines and the parsed news page, by a second statement wherever the report has one (scenario headings, conclusions, the 2025 report's look back at 2022, the complement of the better-condition share, the sum of district blitz totals). 23 supported, 7 provisional: the 2020 PCI (secondhand), the projected 2034 backlog (a projection), the two rounded pothole-filling averages and the lane mile average since 2011 (no years given), and the district high and low (stated once; the map boxes do not extract cleanly). Units and periods checked: PCI on the stated 0 to 100 scale, money in USD millions or billions, needs and funding per year over 2025 to 2034.

## Draft result (2026-12-25)

`dossier.md` written from 30 claims (23 supported, 7 provisional). The projected 2034 index is left out as a model output. The dossier says plainly that no 311 pothole count and no repair target or time were archived.

# Charlotte, North Carolina: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Charlotte is one of them.

## Data regime (appears to be)

A published-rating and open-portal regime. The Charlotte Department of Transportation (CDOT) appears to survey city-maintained streets and report a pavement condition rating, with a stated goal for the share of streets in good condition and a resurfacing cycle tied to the budget. The city's open data portal may publish 311 service requests, and the budget book may carry street resurfacing performance measures. In North Carolina the state maintains many roads inside the city, so the city network is only part of the street system. If that holds, Charlotte tests a fast-growing Sun Belt city with a split city and state road network and a rating rather than a PCI.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition rating and a share in good condition | `measured_condition` |
| Policy | A condition goal and a resurfacing cycle | `policy` |
| Spending | Street resurfacing in the budget | `spending` |
| Output | Lane miles resurfaced, potholes repaired | `program_output` |
| Demand | 311 pothole requests | `reported_demand` |
| Response | A repair time target for potholes | `response_time` |

## Things to watch for in later behaviors

- **Which network.** City-maintained streets and state-maintained roads inside the city are separate; record which network every figure covers.
- **Index.** A pavement condition rating is not assumed to be a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** 311 tables can hold addresses and free text. Rule 7 applies: aggregates only, and no feature layer or row download is listed.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Which year's survey does the current rating come from, and what share of the network was rated?
2. Does the city state a pothole repair time and report results against it?
3. Is there a state or city audit of street maintenance?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

11 sources listed, found by web search only; no page was opened. City: CDOT's street and sidewalk maintenance page, the current streets resurfacing list (street segments, not residents), the FY2024 adopted budget book, the FY2027 adopted budget release, the mobility investment blueprint and Internal Audit's 2023-2024 plan status. History: two CDOT Strategic Operating Plans (2008-09 and 2013), held by UNC Charlotte's local documents library, which likely carry the condition rating goal and repair targets. State: NCDOT's 2025 Powell Bill allocation (city-maintained street miles) and NCDOT's pothole page for state roads in the city. Press as a lead: a syndicated report on a $31 million resurfacing contract.

Thin spots. The city's 311 requests are on its open data portal only as an ArcGIS map service of individual requests (ServiceRequests311); it was not listed (rule 7), and no aggregate view or dashboard turned up. No current budget book PDF (FY2026 or FY2027) turned up; the FY2024 book is the newest found. No audit report on street maintenance turned up. The Powell Bill PDF's address had spaces in the search result; they are encoded as %20 with nothing else changed. Yahoo may refuse bots.

Open after this run: the current pavement condition rating, its scale and survey year; whether the rating covers only city-maintained streets; whether CDOT states a pothole repair time today, as the older operating plans may.

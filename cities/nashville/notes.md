# Nashville: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Nashville is one of them.

## Data regime (appears to be)

A US open data regime. Nashville appears to publish hubNashville 311 requests on its open data portal and to report paving and pavement condition through Metro Public Works or Metro Transportation. If that holds, Nashville tests a consolidated city and county government.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | hubNashville requests with a pothole type | `reported_demand` |
| Repair performance | Close dates in the request data | `response_time` |
| Condition | Any pavement condition index | `measured_condition` |
| Spending | Paving in the capital budget | `spending` |

## Things to watch for in later behaviors

- **Consolidated government.** Record whether a figure covers the whole county or only the urban services district.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does hubNashville data code potholes separately?
2. Does Metro publish a pavement condition index?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

7 sources listed, found by web search only; no page was opened. Nashville has a 311 system (hubNashville) with a performance data site and a paving program. The request table's address and a condition index are the open questions.

## Extract result (2026-12-25)

Eleven claims. Script: `scripts/extract_nashville.py`. Metro Nashville is a consolidated city and county government; the Metro figures cover Davidson County's Metro roads, and none of the sources splits out the urban services district.

- **Network and survey (road paving page, last updated June 23, 2026).** NDOT maintains a stated number of centerline miles; its pavement management system generates an Overall Condition Index (OCI) for every road section from roughness, rutting and cracking collected on all Metro streets; one-half of the network is re-evaluated each year; a milled street should not stay milled for more than a stated number of days in most cases. All policy claims. No OCI value, scale, distribution or survey year is on the page.
- **hubNashville requests.** The Mayor's Office release of October 4, 2024 gives pothole requests over the first seven years and all requests since 2017; the Department of Emergency Communications release of October 3, 2025 gives a later all-request total, checked to sit between the earlier total and 2 million.
- **Repair work (NDOT release of March 5, 2025).** Potholes repaired since January 1, 2025; the number of repair crews (checked against the four crews NewsChannel 5 says the capital spending plan funds); and two statements by the mayor, a usual 48-hour fill and more than a stated number filled in 2024. The NewsChannel 5 report of August 19, 2024 gives potholes filled through mid-August 2024, checked to be below the 2024 total, and repeats the 48-hour statement.

Not written:

- **NashView page.** A map viewer built on hubNashville and the open data portal; no figures.
- **WPLN, January 14, 2019.** All-request volume (about 7,000 a month) and pothole reports described only as "almost as many" as traffic light reports, with no number.
- **Release figures off topic.** Requests resolved on the first call, other request types, contact center staffing.

## Leads for version 2

These are not listed sources; a later Discover run should list them so Fetch can try them.

- NDOT's Long Range Paving Plan (the road paving page links it and points to its Chapter 3 for data collection), which may publish OCI results: scale, average, distribution and survey years.
- The hubNashville request data on Metro's open data portal, for yearly pothole request counts and close dates. Grouped counts only, never rows.
- The Mayor's Office of Performance Management dashboards named on the release page (hubNashville average days to close, total open requests), which may give measured close times.
- Metro's capital spending plan, for the paving and pothole repair budget.

## Assess result (2026-12-25)

Script: `scripts/assess_nashville.py`. Each figure was re-read from the page parsed by the HTML parser, as the word next to a fixed neighbour on its own line, rather than by Extract's sentence patterns. Eight claims are supported: the centerline miles, the one-half re-evaluated each year, the milling expectation, the seven-year pothole request count, both all-request totals, the crews and the potholes repaired from January to March 2025. Three stay provisional: the usual 48-hour fill and the more than 40,000 filled in 2024 are the mayor's words quoted in a release, with no dataset behind them, and the January to mid-August 2024 count is a news report of the mayor's figure. The first run of the script read the wrong "than" and "filled" on two long lines; the derivations were narrowed to the right sentence before the run that set confidence.

## Draft result (2026-12-25)

`dossier.md` written from all eleven claims (eight supported, three provisional). The OCI is described from the road paving page with no value, request totals sit under "What residents reported" with the disclaimer that they do not measure the roads, and crew counts, the mayor's fill time and the milling expectation are in one table under spending and repair performance. The road paving page calls its plan both a Long Range Paving Plan and a Long Range Strategic Plan; the dossier names both.

# Salt Lake City, Utah: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Salt Lake City is one of them.

## Data regime (appears to be)

A bond and condition-index regime. Salt Lake City appears to rate its streets with a pavement condition index from a pavement management system, and to have funded street reconstruction through a voter-approved streets bond (around 2018) and a local sales tax option, reported through the Engineering Division's capital plans. The Streets Division appears to take pothole reports through the SLC Mobile app or a 311-style line, and the city may publish performance measures in its budget. The state auditor or the city's own internal audit may have reviewed street maintenance. If that holds, Salt Lake City tests a mid-sized western freeze-thaw city whose condition figure is tied to bond reporting.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition index from a pavement management system | `measured_condition` |
| Spending | Streets bond and sales tax reconstruction spending, street maintenance budget | `spending` |
| Output | Lane miles reconstructed or treated, potholes filled | `program_output` |
| Backlog | Deferred maintenance or funding need | `backlog` |
| Demand | Pothole reports through the city's app or call line | `reported_demand` |

## Things to watch for in later behaviors

- **Bond reporting.** Bond figures cover several years; keep the period and what each figure includes.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **City or region.** Salt Lake County and UDOT maintain some roads in the city; record the network each figure covers.
- **Outputs are not condition.** Lane miles and potholes filled are `program_output`.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request datasets can hold addresses and free text. Rule 7 applies: aggregates only, and no feature layer or row download of requests may be listed.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Which index does the city publish, on which scale, and from which survey year?
2. What did the streets bond deliver against what it promised?
3. Is there a pothole repair target, and any reported result?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

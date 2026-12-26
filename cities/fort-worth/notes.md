# Fort Worth, Texas: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Fort Worth is one of them.

## Data regime (appears to be)

An audit and bond-programme regime. Fort Worth's Transportation and Public Works department appears to run a pavement management programme that rates streets on a condition scale and sets a target share of streets in good condition, funded through voter-approved bond programmes and a street maintenance budget. The city's Department of Internal Audit appears to have audited street maintenance and repairs. Pothole requests appear to go through MyFW, the city's 311-style app, and a city open data portal may carry service requests. If that holds, Fort Worth tests a fast-growing Sun Belt city with little freeze-thaw, whose road figures come from an internal audit, bond documents and a condition target rather than a stand-alone condition report.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition rating and a target share in good condition | `measured_condition`, `policy` |
| Oversight | Internal audit of street maintenance and repairs | `policy`, `response_time` |
| Spending | Street maintenance budget and bond programme street lines | `spending` |
| Output | Lane miles treated, potholes repaired | `program_output` |
| Demand | MyFW or 311 pothole requests | `reported_demand` |

## Things to watch for in later behaviors

- **Bond versus operating money.** Bond programme totals cover several years and many project types; record the period and what each figure includes, and do not add bond and operating figures together unless the source does.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Audit date.** An audit describes the programme as it was when audited; keep its period.
- **Outputs are not condition.** Lane miles and potholes repaired are `program_output`.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request datasets can hold addresses and free text. Rule 7 applies: aggregates only, and no feature layer or row download of requests may be listed.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. What condition index does the city use, on which scale, and from which survey year?
2. What did the internal audit find on street maintenance, and is there a follow-up?
3. Is there a pothole repair target, and any reported result against it?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

# Columbus, Ohio: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Columbus is one of them.

## Data regime (appears to be)

A 311 and press-release regime with possible portal data. The Department of Public Service appears to run a pothole hotline through the 311 Customer Service Center and to announce potholes filled and lane miles resurfaced each season. An open data portal may carry 311 requests or resurfacing segments. A pavement condition rating may exist inside a resurfacing or capital improvement programme, and Ohio's Auditor of State runs performance audits of local governments. If that holds, Columbus tests a large Midwestern freeze-thaw city whose figures come mostly from programme outputs and budgets rather than a published condition report.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Output | Potholes filled, lane miles resurfaced | `program_output` |
| Spending | Resurfacing lines in the capital improvement budget | `spending` |
| Demand | 311 pothole requests | `reported_demand` |
| Condition | A pavement condition rating, if published | `measured_condition` |
| Oversight | City Auditor or state performance audits | `policy`, `response_time` |

## Things to watch for in later behaviors

- **Outputs are not condition.** Potholes filled and miles resurfaced are `program_output`; they say what crews did, not how good the roads are.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** 311 tables can hold addresses and free text. Rule 7 applies: aggregates only, and an ArcGIS feature layer of requests must not be listed.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Does the city publish any pavement condition figure, and from which survey?
2. Is there a repair target for pothole requests, and any reported result against it?
3. Does any audit cover street maintenance?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

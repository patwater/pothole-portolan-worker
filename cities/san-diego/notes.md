# San Diego: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; San Diego is one of them.

## Data regime (appears to be)

A US open data regime. San Diego appears to publish an Overall Condition Index for its streets from a citywide assessment, and its Get It Done app's requests, pothole repairs among them, as open data on the city portal. If that holds, San Diego tests a city with its own named condition index beside an app-based request feed.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A street Overall Condition Index from a citywide assessment | `measured_condition` |
| Demand | Get It Done requests with a pothole type | `reported_demand` |
| Repair performance | Close dates in the request data, potholes repaired counts | `response_time` |
| Spending | Street repair in the city budget | `spending` |

## Things to watch for in later behaviors

- **Fiscal year.** San Diego's fiscal year runs July to June; keep each source's fiscal year as it states it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is the condition index published as a network figure, by segment, or both, and in which survey year?
2. Does the Get It Done dataset code potholes separately and carry close dates?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

8 sources listed, found by web search only; no page was opened. San Diego has the fullest regime yet: a pavement management plan with yearly updates, a named condition index published segment by segment, a pothole request dataset from Get It Done with documentation, and audits by both the City Auditor and the Independent Budget Analyst. Open after this run: the index's scale and survey year, and whether the request data carries reliable close dates.

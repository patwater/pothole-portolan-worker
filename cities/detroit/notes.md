# Detroit: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Detroit is one of them.

## Data regime (appears to be)

A US open data regime. Detroit appears to publish requests from its Improve Detroit app, potholes among them, on its open data portal, and may report pavement condition or road bond work. If that holds, Detroit tests a city where an app's request data and a road funding programme are both public.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Improve Detroit requests with a pothole issue type | `reported_demand` |
| Repair performance | Close dates in the request data | `response_time` |
| Condition | Any pavement rating from asset management reporting | `measured_condition` |
| Spending | Road funding, possibly from the state road fund and bonds | `spending` |

## Things to watch for in later behaviors

- **State ratings.** Michigan agencies may report condition on the PASER scale to the state; record the scale and the network rated.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the Improve Detroit dataset code potholes separately?
2. Is there a PASER or other rating for Detroit's streets?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

5 sources listed, found by web search only; no page was opened. Detroit has a request dataset from its Improve Detroit app on the city's open data portal, a 2025 transportation asset management plan that Michigan requires and that should carry PASER ratings, and a department page on pothole repair and a council budget response. The regional council of governments publishes pavement ratings too. Open after this run: whether the plan breaks condition out for local streets as well as major roads.

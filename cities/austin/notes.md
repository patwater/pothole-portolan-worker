# Austin: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Austin is one of them.

## Data regime (appears to be)

A Socrata-portal regime. The city appears to publish 311 requests, a street segment condition dataset with a pavement condition rating, and a Public Works street preventive maintenance programme with goals for the share of lane miles in good or satisfactory condition. If that holds, Austin tests a city that may publish both segment condition and a network target on the same portal.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Street segment condition ratings, possibly with a network share in good or satisfactory condition | `measured_condition` |
| Demand | Austin 311 requests with a pothole type | `reported_demand` |
| Repair output | Lane miles maintained under the preventive maintenance programme | `program_output` |
| Spending | Mobility bond and street maintenance budgets | `spending` |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Segment data.** Any network figure must say how segments were weighted.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. What is the condition rating's scale and survey year?
2. Does the 311 data carry close dates?
3. How is the network target defined?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Nine sources listed, found by web search only; no page was opened. Condition is unusually well covered in open data: a street segment condition dataset aggregated by the city's strategic measure, the M.E.8 measure of lane miles in fair to excellent condition in two forms, a draft dataset of street conditions by council district, and an ArcGIS layer of street condition scores. Demand has a 311 dataset for Transportation and Public Works. The preventative maintenance page and a council document are policy leads.

Open after this run: the rating scale and survey cycle behind the M.E.8 measure; whether the council district dataset is still a draft; the subject of council document 465119.

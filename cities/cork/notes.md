# Cork, Ireland: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for more cities; Cork is one of them.

## Data regime (appears to be)

A national-grant regime with a shared pavement system. Cork City Council appears to maintain regional and local roads in the city, with national roads under Transport Infrastructure Ireland. Irish local authorities appear to rate regional and local roads in MapRoad, a shared pavement management system, often on the PSCI (Pavement Surface Condition Index) scale of 1 to 10, and to spend Department of Transport regional and local road grants under a yearly roadworks programme that the council adopts. Pothole reports appear to go through the council's customer service line and possibly a national reporting route. Council minutes, the annual roads programme and the National Oversight and Audit Commission's local authority performance indicators may give condition shares and spending. If that holds, Cork tests a city whose condition figure comes from a national system on a 1 to 10 scale and whose money is mainly a central grant, and the city boundary changed in 2019.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Share of regional and local roads by PSCI band | `measured_condition` |
| Spending | Regional and local road grants and the council's roads budget | `spending` |
| Output | Kilometres resurfaced in the roadworks programme | `program_output` |
| Demand | Pothole reports to the council | `reported_demand` |
| Oversight | NOAC performance indicators and reports | `measured_condition`, `policy` |

## Things to watch for in later behaviors

- **Boundary change.** The city boundary was extended into the county in 2019; figures before and after may cover different networks. Record the year and the network.
- **Index.** PSCI is a visual rating on a 1 to 10 scale, not a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **City or county.** Cork County Council is a separate authority; do not take its figures for the city.
- **Grants are not total spending.** Department grants may be only part of road spending; record whose money a figure is.
- **Outputs are not condition.** Kilometres resurfaced are `program_output`.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Rule 7 applies: aggregates only.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Do the NOAC indicators give Cork City's share of roads by PSCI band, and for which years?
2. Does the council publish its annual roads programme with grant amounts?
3. Does the council report pothole counts or a repair target anywhere?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

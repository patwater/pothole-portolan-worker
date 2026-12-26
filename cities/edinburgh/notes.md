# Edinburgh: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, statistics series and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Edinburgh is one of them.

## Data regime (appears to be)

A Scottish national survey and benchmarking regime, as for Glasgow. The City of Edinburgh Council appears to be the roads authority for its local network, with condition measured under the Scottish Road Maintenance Condition Survey (SRMCS) and reported as a Road Condition Index (the share of roads that should be considered for maintenance), published nationally through SCOTS and the Local Government Benchmarking Framework (LGBF). The council's Transport and Environment Committee may receive an annual roads and footways investment programme, a roads asset management report and performance reports with pothole repair figures. Audit Scotland and the Accounts Commission have reported on local road maintenance across councils. If that holds, Edinburgh is a second city under the same national definition as Glasgow, which makes the pair a check on whether council reporting differs within one regime.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Road Condition Index from SRMCS, by road class, through SCOTS and LGBF | `measured_condition` |
| Asset management | A roads asset management plan or annual status report, with backlog figures | `backlog`, `spending` |
| Spending | The roads and footways capital investment programme | `spending` |
| Oversight | Audit Scotland or Accounts Commission reports; council scrutiny papers | depends on content |
| Demand | Pothole reports through the council's form or FixMyStreet | `reported_demand` |
| Output | Potholes repaired and repair times, in committee performance reports | `program_output`, `response_time` |

## Things to watch for in later behaviors

- **The index is not PCI.** The Scottish Road Condition Index is a share of road length in amber and red bands, from machine surveys under a national method. Record the indicator, the road classes, the survey years (SRMCS figures are often two-year rolling) and method as given; do not convert.
- **Financial year.** Scottish councils report April to March; keep the year as stated.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank Edinburgh against another council.
- **Benchmarking is secondhand.** LGBF and SCOTS restate council figures; prefer the council's own report where one exists and note differences.
- **Record-level data.** FixMyStreet and council systems publish individual reports with locations and free text. Rule 7 applies: aggregates only.
- **Currency.** Pounds sterling; no conversion without a cited rate.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does Edinburgh publish its own roads asset management or status report?
2. Which years of the Road Condition Index are published for Edinburgh, and by road class?
3. Do committee performance reports give potholes repaired and repair times against a target?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

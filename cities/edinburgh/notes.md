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

## Discover result (2026-12-26)

12 sources listed, found by web search only; no page was opened. Council: the current Transport Asset Management Plan and the 2018 Road Asset Management Plan, the capital delivery priorities report for 2024-25 and an earlier roads investment report, the council's release on the year-ahead roads programme, the 2026-36 capital strategy, the 2022-23 annual performance report, the council's LGBF environment indicators for 2024-25 and the road problem reporting page. National: Audit Scotland and the Accounts Commission's 2016 follow-up report on maintaining Scotland's roads, its supplement and the 2018 impact report.

Thin spots. The 2025-26 capital delivery priorities report turned up only as a copy on a local news site (nen.press), not on the council's site, and was not listed. Five council committee PDFs had spaces in the search result's address; they are encoded as %20 with nothing else changed. The TAMP's committee date is not in its address. No dashboard of pothole reports turned up; FixMyStreet holds individual reports and none were listed (rule 7). A Scottish Government EIR release on potholes reported and repair times turned up but appears to cover trunk roads, not the council network, and was not listed.

Open after this run: which SRMCS years and road classes the TAMP and LGBF figures cover; whether the council reports pothole repair times against its own targets after 2022-23; a council-by-council table in the Audit Scotland supplement.

## Extract result (2026-12-28)

Nine claims written by scripts/extract_edinburgh.py, all provisional, and three spending claims in pounds (the 2025-26 roads capital budget and its carriageway and footway share, and the 2026-36 capital strategy's roads and transport line) extracted and held by extract_common until the kind_units check accepts sterling. Five council committee PDFs (the TAMP, the 2018 RAMP, two capital delivery priorities reports and the 2022-23 annual performance report) could not be fetched; the council's democracy site returned HTTP 403 for robots.txt. The LGBF environment bulletin for 2024-25 was fetched, but its road condition figures are charts with no extractable numbers; its text says only that condition declined for A, B and C roads and improved for unclassified roads, with no figure. The April 2025 news release likewise says the council's Road Condition Indicator improved in 2024-25 without a figure. The 2016 Audit Scotland report gives the national survey's design and Scotland-wide shares, not Edinburgh's; its chart of councils could not be read. The 2016 supplement holds no figures, and the 2018 impact report notes only that the council had not considered the 2016 report at committee.

## Leads for version 2

- The Transport Asset Management Plan and the 2025-26 capital delivery priorities report on democracy.edinburgh.gov.uk, from a fetcher the site allows; likely the council's own Road Condition Indicator by class.
- The Improvement Service's LGBF data for Edinburgh in a machine-readable form (the bulletin's charts carry no numbers).
- The council's annual performance report for a later year, for potholes repaired against the category timescales.
- The Scottish Transport Statistics chapter 4 reference tables, which give the Road Condition Indicator by council.

## Assess result (2026-12-28)

scripts/assess_edinburgh.py re-derived all nine claims by a second path. The council's stated inspection timescale and its Category 1 and Category 2 repair timescales are supported; the other six stay provisional (an "up to" timescale, a release that does not define its period, and Scotland-wide figures from 2016).

## Draft result (2026-12-28)

dossier.md written from the nine claims. It says plainly that Edinburgh's own Road Condition Indicator, pothole report counts, measured repair times, backlog and the sterling spending figures are missing.

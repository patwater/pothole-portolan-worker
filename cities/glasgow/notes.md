# Glasgow: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, statistics series and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Glasgow is one of them.

## Data regime (appears to be)

A Scottish national survey and benchmarking regime. Glasgow City Council appears to be the roads authority for its local network, with condition measured under the Scottish Road Maintenance Condition Survey (SRMCS) and reported as a Road Condition Index (the share of roads that should be considered for maintenance), published nationally through the Society of Chief Officers of Transportation in Scotland (SCOTS) and the Local Government Benchmarking Framework (LGBF) of the Improvement Service. The council may also publish a Roads Asset Management Plan or annual status report, carry a multi-year roads investment programme in its budget, and take pothole reports through its own online form or MyGlasgow app. Audit Scotland and the Accounts Commission have reported on local road maintenance across Scottish councils. If that holds, Glasgow tests a city whose condition figure is defined nationally and published for every council on the same basis.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Road Condition Index from SRMCS, by road class, through SCOTS and LGBF | `measured_condition` |
| Asset management | A Roads Asset Management Plan or annual status and options report, with backlog and steady state figures | `backlog`, `spending` |
| Spending | Roads investment in the council budget and capital programme | `spending` |
| Oversight | Audit Scotland or Accounts Commission reports on Scottish road maintenance; council scrutiny papers | depends on content |
| Demand | Pothole reports through the council's form, app or FixMyStreet | `reported_demand` |
| Output | Potholes repaired and repair times, in council performance reports | `program_output`, `response_time` |

## Things to watch for in later behaviors

- **The index is not PCI.** The Scottish Road Condition Index is a share of road length in amber and red bands, from machine surveys under a national method. Record the indicator, the road classes, the survey years (SRMCS figures are often two-year rolling) and method as given; do not convert.
- **Financial year.** Scottish councils report April to March; keep the year as stated.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank Glasgow against another council.
- **Benchmarking is secondhand.** LGBF and SCOTS restate council figures; prefer the council's own report where one exists and note differences.
- **Record-level data.** FixMyStreet and council systems publish individual reports with locations and free text. Rule 7 applies: aggregates only.
- **Currency.** Pounds sterling; no conversion without a cited rate.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does Glasgow publish its own roads asset management or status report?
2. Which years of the Road Condition Index are published for Glasgow, and by road class?
3. Do council performance reports give potholes repaired and repair times against a target?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

Twelve sources listed, found by web search only; no page was opened. Four council pages (roads maintenance, road fault reporting, a news release on first time permanent repairs, and an infrastructure page), the council's Local Government Benchmarking Framework page, Transport Scotland's 2023 statistics chapter on the road network, a 2026 Transport Scotland environmental information release on deteriorating road conditions (scope unconfirmed, may be trunk roads only), two Audit Scotland and Accounts Commission national audits of road maintenance (2011 and 2016), and three STV News reports with figures on a funding shortfall, pothole complaints and a 119m investment programme.

Open questions: no Glasgow Roads Asset Management Plan or annual status and options report turned up, though neighbouring councils (Argyll and Bute, East Lothian) publish theirs, and the STV shortfall story suggests one exists; Glasgow's committee papers did not appear in search results, so the council's own report is the main gap. Whether the LGBF page holds Glasgow's road condition figures or only links to the Improvement Service. FixMyStreet report pages came up and were not listed (record level). inkl.com reposts of Glasgow Times stories were passed over as secondhand.

## Extract result (2026-12-28)

Eleven claims written by scripts/extract_glasgow.py, all provisional; four spending claims in pounds (the 2023 carriageway and road infrastructure investment, the 2023-24 carriageway maintenance budget and the 2026 three-year programme) were extracted and held by extract_common until the kind_units check accepts sterling. None of the five council pages could be fetched (robots.txt returned HTTP 403), so the council's own roads condition report, its benchmarking page and its repair policy pages are missing. Most figures come from three STV News reports, which quote the council's November 2023 road infrastructure condition report, freedom of information counts of pothole reports, and the council's February 2026 investment announcement; they stay provisional as secondhand. Transport Scotland's 2023 statistics chapter gives the Road Condition Indicator for all of Scotland's local authority roads, not for Glasgow; its council tables are in a spreadsheet that was not archived. The Transport Scotland EIR release covers only trunk roads in the city centre (the M8 between junctions 10 and 23), and its Annex A with the pothole figures was not archived. The 2011 audit names Glasgow only for a winter maintenance overspend in percent; the 2016 audit and supplement give no Glasgow figure.

## Leads for version 2

- The council's annual road infrastructure condition report (status and options report) of November 2023 and later years, quoted by STV; likely on the council's committee papers site.
- The Scottish Transport Statistics chapter 4 reference tables (spreadsheet linked from the archived chapter page), which should give Glasgow's Road Condition Indicator by year.
- The Improvement Service's LGBF data for Glasgow (share of roads that should be considered for maintenance, cost per kilometre), from a host that allows the fetcher.
- Annex A of EIR 202600506797 (trunk road potholes on the M8 in the city centre), a PDF on gov.scot.
- The council's own release of the freedom of information figures on pothole reports.

## Assess result (2026-12-28)

scripts/assess_glasgow.py re-derived all eleven claims by a second reading path (html.parser lines split on fixed words). All stay provisional: nine rest on STV News reports of council documents that were not archived, and the two Road Condition Indicator shares are Scotland-wide, not Glasgow's.

## Draft result (2026-12-28)

dossier.md written from the eleven provisional claims. It says plainly that Glasgow's own Road Condition Indicator, the council's reports, repair times and the sterling spending figures are missing.

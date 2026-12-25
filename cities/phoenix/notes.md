# Phoenix: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Phoenix is one of them.

## Data regime (appears to be)

A US open data regime. Phoenix appears to publish service requests through its open data portal and to report pavement condition and a pavement maintenance programme from its street transportation department. If that holds, Phoenix tests a hot, dry city where heat rather than freeze and thaw drives pavement wear.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition rating for city streets | `measured_condition` |
| Repair output | Miles treated in the pavement maintenance programme | `program_output` |
| Demand | Service requests with a pothole type | `reported_demand` |
| Spending | Pavement maintenance spending | `spending` |

## Things to watch for in later behaviors

- **Climate.** Pothole patterns differ in a hot, dry city; do not compare seasonality with freeze-thaw cities.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the city publish a network condition figure, and on which scale?
2. Are service requests published with a pothole type?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

6 sources listed, found by web search only; no page was opened. Phoenix has a pavement program with an older full condition report, program pages and an audit. No 311 or pothole request dataset turned up in this search.

## Extract result (2026-12-25)

7 claims. Script: `scripts/extract_phoenix.py`. All come from three Street Transportation Department pages archived 2026-12-24 (the pavement maintenance page, where phoenix.gov/pavement now lands, the pavement preservation program page and the accelerated pavement maintenance page), and each figure that appears on more than one page is checked to read the same on each.

- **Network.** More than 4,850 miles of public streets (centreline, not lane miles).
- **Budget.** 70 million dollars a year programmed for street repair and maintenance in fiscal years 2027 through 2031; typically 24 to 27 million dollars a year before the Transportation 2050 sales tax took effect on January 1, 2016; nearly 1 billion dollars of Transportation 2050 funds for arterial and major collector streets over the 35-year tax; and the 200 million dollar accelerated program, borrowed from future Transportation 2050 revenue and delivered in fiscal years 2019 and 2020.
- **Index.** The department ranks streets for overlay by a pavement condition index measured 0 to 100 (worst to excellent), from data collected by its Automated Road Analyzer (ARAN) van. No network average, distribution, survey year or share surveyed is on any page, so there is no `measured_condition` claim.
- **Asphalt life.** The program aims to extend asphalt life to 25 to 30 years, and up to 40.

Not written:

- **Condition figures.** The April 2011 condition report, the 2017 preservation fact sheet and the auditor's street maintenance audit all returned 404 on 2026-12-24.
- **Requests and repair times.** No pothole request count, repair target or measured repair time is in the archives.
- **Work done.** The pages point to an interactive dashboard and story maps for completed and planned projects; neither is archived, so no miles treated are recorded.

## Leads for version 2

These are leads only; none was listed or fetched in this run.

- The preservation page links "Get the Pavement Condition Report" and "Get the Pavement Preservation Fact Sheet"; their current addresses may replace the two that returned 404.
- The pavement maintenance page's interactive dashboard and the accelerated program's work-plan story maps may give miles treated by year.
- The pavement page links an Automated Road Analyzer page, which may give the survey cycle and share of the network surveyed.
- A current address for the City Auditor's street maintenance audit, and the city's service request data for pothole reports.

## Assess result (2026-12-25)

Script: `scripts/assess_phoenix.py`. All 7 claims re-derived through the HTML parser, each from the line that carries it, and each repeated figure read on the page the claim does not cite and checked against the cited page. Five supported: the network size, the FY2027 to FY2031 budget, the accelerated program, the PCI scale and the asphalt life aim. Two provisional: the typical budget before Transportation 2050, a range given with no years or budget documents, and the Transportation 2050 allocation, a rounded "nearly" figure over the life of the tax. None demoted.

## Draft result (2026-12-25)

`dossier.md` written from all 7 claims. It says plainly that Phoenix describes its index (0 to 100, from the ARAN van) but that no network reading, resident report count, repair target or work completed was found, and that the condition report, fact sheet and audit returned 404. Content checks pass. The personal-data warnings are the department's public program phone number and email on the archived pages.

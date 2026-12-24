# Pittsburgh: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Pittsburgh is one of them.

## Data regime (appears to be)

A US regional open data regime. Pittsburgh appears to publish 311 requests, with a potholes type, through the Western Pennsylvania Regional Data Center, and may publish pavement condition or paving schedules from its mobility department. If that holds, Pittsburgh tests a city whose open data is held by a regional data center rather than the city itself.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a potholes type on the regional data center | `reported_demand` |
| Condition | Any pavement condition rating used in paving plans | `measured_condition` |
| Repair output | Paving programme miles or streets | `program_output` |
| Spending | Paving in the capital budget | `spending` |

## Things to watch for in later behaviors

- **Publisher.** Record whether a dataset is published by the city or by the regional data center on its behalf.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which 311 request types cover potholes, and do records carry close dates?
2. Does the city publish a pavement condition index or rating?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

4 sources listed, found by web search only; no page was opened. Pittsburgh's request data sits with the Western Pennsylvania Regional Data Center, found here through the federal catalog. The paving programme and street maintenance pages are the city's own. Press reports say the Controller audited the Department of Mobility and Infrastructure; the audit itself should be on the Controller's list. No condition index turned up. Open after this run: the 311 resource's address on the regional data center and its pothole type; whether paving choices rest on a rating.

## Extract result (2026-12-24)

Three claims written, all provisional and all `policy`, by `scripts/extract_pittsburgh.py`. Pittsburgh's archive holds no measured figure.

- **311 data.** The federal catalog record answered HTTP 404, so no request count, request type or response time is available. The regional data center's own 311 resource was never listed.
- **Paving Program page** (updated 13 April 2026): the yearly paving list uses each street's Overall Condition Index (OCI), three street use categories (Primary, Secondary, Tertiary) and an equity adjustment that raises the OCI score used for streets in higher-need neighborhoods. The page gives no OCI value, scale, threshold or survey year, so no condition claim was written. The 2026 rotation covers all nine Council Districts, from May 4 (District 8) to September 4 (District 9). A five-year paving map (2021 to 2025) is an embedded ArcGIS dashboard with no figures in the archived page.
- **Street Maintenance page**: bureau duties and five DPW division maps; no figures.
- **Controller's performance audit list**: names a 2020 audit of the DPW Snow and Ice Removal and Street Pothole Maintenance Program, a 2022 audit of the Department of Mobility and Infrastructure and a DPW Street Maintenance audit from 2009. None of the PDFs was archived.

**Sources wished for:** the 2020 Controller audit of the street pothole maintenance program and the 2022 DOMI audit (both linked from the Controller's list); the Western Pennsylvania Regional Data Center's 311 dataset (aggregate potholes requests by year); any DOMI pavement condition or OCI report, or the paving map's underlying data (miles paved per year); the capital budget's street resurfacing line.

## Assess result (2026-12-24)

`scripts/assess_pittsburgh.py` re-derived all three claims through html.parser text: 2 supported, 1 kept provisional (the rotation dates, which are planned). The rotation was rebuilt as nine dated rows, one per district, and the window taken as the earliest start and latest end, which matches Extract's first and last rows.

## Draft result (2026-12-24)

`dossier.md` written from all three claims. It says plainly that no condition figure, request count, repair figure, paving output or spending figure was archived, and names the documents that would supply them. Before drafting, the rotation window claim's unit was changed to read "in 2026", and Assess was re-run (same result).

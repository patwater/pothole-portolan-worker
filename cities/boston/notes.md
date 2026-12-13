# Boston: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Boston is one of them.

## Data regime (appears to be)

An open-data-first US regime. The city appears to publish its 311 service requests (including pothole repair requests with open and close dates) on its open data portal, alongside a street pavement condition survey and performance dashboards from the Public Works Department. If that holds, Boston tests a city whose 311 data may carry close dates fine enough to measure repair time directly.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 service requests with a pothole repair type on the open data portal | `reported_demand` |
| Repair performance | Time from request to close for pothole requests, derivable from the same data | `response_time` |
| Condition | A pavement condition survey of city streets, possibly a PCI | `measured_condition` |
| Spending | Street reconstruction and resurfacing budgets in the capital plan | `spending` |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Close codes.** A closed request is not always a repaired pothole; record the close reasons the data uses.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which 311 types count as potholes, and do close dates mean repair?
2. Is there a published PCI, and for which year?
3. Does the capital plan separate resurfacing from reconstruction?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eight sources listed, found by web search only; no page was opened. Open data is the strength. Demand has the 311 service requests dataset on data.boston.gov; condition has a Public Works pavement condition layer on the city's ArcGIS server; repair speed has CityScore, which reports on-time pothole repair, and Boston About Results. The analytics team's automated pothole detection page and the Globe's pothole tracker are leads, and a boston.com piece from December 2 2026 on repeat potholes is journalism to check against the 311 data. No pavement audit turned up.

Open after this run: the survey year, scale and coverage behind the pavement condition layer; whether CityScore publishes its pothole target and history; whether the 311 dataset separates potholes from other street defects.

## Extract result (2026-12-13)

One claim, provisional (`scripts/extract_boston.py`): the CityScore target to repair at least 80 per cent of potholes reported through 311 within one business day. The page states the target but not the share achieved.

The rest of Boston's record is not yet archived in a form that holds numbers. The 311 dataset on data.boston.gov answered 403. The pavement condition layer was archived as its ArcGIS service page, which names the fields (PCI, TodaysPCI, InspYear, Length, PavementAr, Functional) and says the layer supports statistics queries, but holds no values. Three aggregate statistics queries on that confirmed layer are now listed (by inspection year, by PCI value and by functional class); they return grouped sums and means only, with no records or geometry. The stage is back at discovered for Fetch.

Open for the next extract: whether Length is in feet (the layer's spatial reference is Massachusetts State Plane in feet) or miles; what TodaysPCI is (it may be a modelled current value from the inspected PCI); and which survey method lies behind the PCI. Leads not used: the 2023 Mercedes-Benz pilot (findings in words only), the Sidewalk Condition Index average on the streets projects page (sidewalks, not roads), and the boston.com analysis of 251 repeat pothole locations (journalism; it also quotes the department saying more than half of what residents report as potholes are other roadway defects).

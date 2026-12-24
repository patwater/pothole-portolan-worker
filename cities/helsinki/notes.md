# Helsinki: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Helsinki is one of them.

## Data regime (appears to be)

A Nordic open data regime. Helsinki appears to publish citizen feedback through an Open311 interface, with a street maintenance category, and street maintenance contracts and budgets, possibly with a road condition survey. Sources may be in Finnish, Swedish or English. If that holds, Helsinki tests a city that appears to run a true Open311 endpoint.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Feedback through the city's Open311 endpoint, street maintenance category | `reported_demand` |
| Repair performance | Response times in the Open311 records, if present | `response_time` |
| Condition | Any street condition survey | `measured_condition` |
| Spending | Street maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Open311.** Use the documented API with honest identification and within its limits.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the Open311 endpoint expose a pothole or street damage service code?
2. Do records carry status changes with dates?
3. Is there a street condition survey?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Nine sources listed, found by web search only; no page was opened. Helsinki runs an Open311 feedback API, documented in a 2025 description and on its developer site, so demand can be read as aggregates by service code. Condition has a rare open dataset: pavement condition measurements of the main street network, with a WFS API. Repair has the city's asphalting news, and the feedback statistics page and maintenance satisfaction surveys are context, not condition.

Open after this run: which Open311 service codes cover potholes; the measurement method, scale and year in the pavement dataset; whether it covers only main streets; the subject of the 2022 city publication.

## Extract result (2026-12-24)

Twelve claims written, all provisional, by `scripts/extract_helsinki.py`. Only four of the nine sources were archived: the pavement condition dataset, its WFS API, the Open311 dataset page and the maintenance survey dataset are on hri.fi, whose robots.txt answered HTTP 403, and the developer site could not be reached after three tries. So this round has no measured condition figure and no Open311 count.

- **Kaupunkiympäristön aineistoja 2022:5** turned out to be the construction priority order for unbuilt gravel streets (in Finnish). Its summary tables give the count and length of streets not yet built to their approved street plans: 406 streets and 82.7 km in 1995, 262 and 46.7 km in 2007, 212 and 38.9 km in 2021 (excluding Östersundom's 17). Written as `backlog`, not condition. The script checks the table totals against the counts in section 1.2 and against the six district captions in chapter 6. It also gives the 1 to 5 surface condition scale (evenness, firmness, dustiness, after the Finnish Road Administration's 2008 guideline), written as `policy`; the report publishes only each street's combined priority score, so no condition distribution can be read from it. The resident map survey (spring 2022) is opinion, not a measurement, and was not extracted.
- **Held:** the 2021 construction cost estimate (in euros) and the 2 to 3 million euros a year the 2025 goal would have needed. Both are euro spending, which extract_common holds until the currency check accepts euros (proposal 2026-12-13-001).
- **Feedback statistics page** (updated 15 October 2026): about 60,000 feedback items a year on all topics, about 80 percent to the Urban Environment Division, a 2025 average response time of 10.55 days and an aim of five working days. None is about potholes alone; the page names street maintenance among the commonest topics but gives no street count.
- **Asphalting news** (20 April 2026): each resurfacing site is meant to take about two weeks. It says the city commissions street condition surveys every year but gives no result and no count of streets resurfaced.
- **Open311 API description**: documentation only (endpoints, moderated publication, annual key renewal). No figure.

**Sources wished for:** the pavement condition measurements of the main street network (hri.fi dataset 3ef1345d-10b6-4768-98a7-ba55496cdd2c) and its WFS layer; Open311 service listing and request search on palautteet.hel.fi, aggregated by service code; a yearly street maintenance budget or annual report of the Urban Environment Division; the count of streets or kilometres in the 2026 resurfacing programme.

## Assess result (2026-12-24)

`scripts/assess_helsinki.py` re-derived all 12 claims by a second path: 7 supported, 5 kept provisional, none speculative. Each gravel street total was rebuilt by adding the district rows of its table in the `pdftotext -raw` lines, and the 2021 totals also by adding the six district captions of chapter 6; all agree with the printed totals. The feedback page and asphalting news were read through html.parser. Kept provisional: the 1995 count and length (known only through the 2022 report's summary), the approximate feedback volume and Urban Environment share, and the approximate two-week site aim.

## Draft result (2026-12-24)

`dossier.md` written from all 12 claims. It says plainly that no measured condition figure and no pothole report count could be archived, because the open datasets are on hri.fi, and places the unbuilt gravel street inventory under spending and repair performance as a construction backlog, not as condition.

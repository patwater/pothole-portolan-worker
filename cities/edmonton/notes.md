# Edmonton: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Edmonton is one of them.

## Data regime (appears to be)

A dashboard and open data regime. Edmonton appears to publish 311 service requests on its open data portal, potholes repaired per year (often a headline figure in a freeze-thaw city), and a pavement quality or condition index in its road asset reporting, with City Auditor reports. If that holds, Edmonton tests a freeze-thaw city whose repair counts may swing with the winter.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Repair output | Potholes repaired per year | `program_output` |
| Condition | A pavement condition index in road asset reporting | `measured_condition` |
| Audit | City Auditor reports on road maintenance | depends on content |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Seasonality.** Repair counts may follow the freeze-thaw season; keep periods exact.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the open data give a pothole request type with dates?
2. How does Edmonton count potholes repaired?
3. What index does it use?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eight sources listed, found by web search only; no page was opened. Edmonton publishes 311 open data and its public 311 site lists over 600,000 requests, so demand is well covered. Repair has city pages on roadway repair types and pothole damage claims, a city story on a new pothole tool, and press reports of more than 30,000 potholes filled in a year, which point to a city figure to find. No condition index or pavement audit turned up.

Open after this run: whether the open data portal has a pothole repair or condition dataset; the year behind the 30,000 figure and its city source; whether 311 records carry close dates.

## Extract result (2026-12-24)

Twelve claims, all provisional, by `scripts/extract_edmonton.py`. Every page is checked for the City of Edmonton's name first.

- **City story, "New tool in the battle against Edmonton's potholes" (Transforming Edmonton, posted May 21, 2025; the page also shows October 28, 2026, taken as an update).** The 2025 asphalt road maintenance budget (11.7 million Canadian dollars), 537,265 potholes filled in 2024 (quoted from a district inspector), 7,544 pothole reports to 311 in 2024 of which 20 percent were duplicates, 9,772 pothole notifications and 115,869 potholes repaired in 2025 up to May 4, and 12,000 km of paved streets and alleys (policy, as network context). The app ("Repair", launched January 2024) prioritises arterial and collector roads, larger and deeper holes and holes in the wheel path, and predicts new potholes from six years of data; kept as prose. Staff names in the story are not used.
- **Pothole damage claims page.** Over 500,000 potholes filled in 2019 (lower bound); less than 10 percent of 2018 claims valid (upper bound); written notice within 30 days. Provincial highways such as Anthony Henday Drive are the province's.
- **Types of roadway repairs page.** Gravel and oiled roads: 30 to 60 days after a notification to inspect and repair. The page gives no pothole standard for paved streets.
- **311 open data page.** About 900,000 inquiries a year, all types, undated. Datasets cover 2014 to date, with exact locations withheld for privacy.
- **Not used.** The open data portal page (no figures). The two CTV stories are journalism and their archived copies hold only headlines and captions ("more than 30,000 potholes filled so far this year", March 31, 2026; "more than 200% increase in pothole fills", April 15, 2025). The CBC neighbourhood complaints story was not retrieved.

The one spending figure is in Canadian dollars, which the kind_units check accepts, so the currency hold (proposal 2026-12-13-001) did not apply.

Note: the 2024 count of potholes filled (537,265) dwarfs the 7,544 resident reports, which suggests most filling is found by crews and inspectors rather than reported; the dossier should state both and let the difference stand, without reading either as condition.

**Sources wished for:** a pavement condition index for Edmonton's roads (none was found by Discover; the city's Open Performance measures or the asset management plan may hold one); the 311 pothole request type counted by year and its close times from the 311 Requests dataset; the city's pothole repair standard for paved roads; the Open Budget lines for road maintenance and rehabilitation; any City Auditor report on road maintenance.

## Assess result (2026-12-24)

`scripts/assess_edmonton.py` re-derived all twelve claims from html.parser lines: 2 supported (the 20 percent duplicate share, read from the quote that repeats it, and the 30-day notice period), 10 kept provisional for the reasons in the script (years read from the story's posting date, figures quoted from staff, bounds and ranges, undated round figures).

## Draft result (2026-12-24)

`dossier.md` written from all twelve claims. No measured condition section content beyond the network length as context. The gap between 2024 potholes filled and 2024 resident reports is stated as two different counts, with no inference about road condition.

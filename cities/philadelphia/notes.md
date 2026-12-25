# Philadelphia: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Philadelphia is one of them.

## Data regime (appears to be)

An open-data regime with a strong 311 dataset. The city appears to publish 311 service requests with a street defect or pothole type, a Streets Department paving programme with miles paved per year, and City Controller reports on street conditions. If that holds, Philadelphia tests a city where the controller may have audited the paving programme against its own targets.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Philly311 requests with a pothole or street defect type | `reported_demand` |
| Repair output | Miles paved and potholes repaired by the Streets Department | `program_output` |
| Condition | Any pavement condition survey or index for city streets | `measured_condition` |
| Audit | City Controller reports on streets or paving | depends on content |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which 311 types are potholes?
2. Does the Streets Department publish a condition index?
3. What did the Controller find on paving?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Nine sources listed, found by web search only; no page was opened. Demand has the 311 service and information requests dataset on OpenDataPhilly and the city's own 311 visualization. Oversight is the strongest strand: the City Controller published a 2016 pothole response report, a 2019 release, and a paving and potholes data release, and press coverage says the Controller found the Streets Department missed 83 miles of paving. No published condition index turned up; an archived 2008 Streets Department pothole PDF is a historical lead.

Open after this run: whether the Streets Department publishes any condition index; the date and figures in the Controller's paving and potholes data release; whether 311 pothole cases carry a closed date.

## Extract result (2026-12-13)

Nine provisional claims (`scripts/extract_philadelphia.py`). The city's service page states the standard of repairing potholes within three business days. The City Controller's November 2016 review of the Streets Department's records gives, for January 2015 to June 2016, the 21,397 potholes filled, the 77.6 per cent repaired within three days, the 4,798 repaired late and the 52 that took over 100 days; and for fiscal years, potholes filled in FY2014 to FY2016, the 131-mile annual paving goal and the 48 miles paved in FY2016. The response table's four bands were checked to sum to the total.

Not written: the Controller's 2019 data release page is archived but its download link is empty, so its paving and pothole figures are not held (PhillyVoice reports it found an 83-mile paving shortfall; a lead only). The 2008 "Hole Truth" copy is a web-archive frame with no text. The 311 dataset page confirms the Carto SQL API and the table public_cases_fc; three queries on it are now listed (a schema query that returns no rows, counts by year and service name for pothole and street defect names, and median and 90th percentile days to close), all aggregate with groups of ten or more. Column names other than requested_datetime are the Open311 standard ones and are a guess until the schema query confirms them. The stage is back at discovered for Fetch.

**2026-12-24, fetch unblocked.** The schema query `philly311-schema` (SELECT * with no rows) was removed. It returns every column name of the 311 table, including `address`, and the personal-data check fails any archive with such a column, so the Dec 17 Fetch failed and blocked the city (run 50103894897). The two aggregate queries stay listed; they return only year, service name, counts and day figures.

## Extract result (2026-12-25)

32 claims (`scripts/extract_philadelphia.py`), all provisional until Assess. The nine claims from the Controller's 2016 review and the city's service page are unchanged. New from the two 311 aggregate queries archived 2026-12-24: Street Defect requests by calendar year for 2019 to 2025 and for 2026 to the query date, and for 2019 to 2025 the median and 90th percentile calendar days from request to close among closed cases. The only service name the pothole and street defect filter returned is Street Defect, which the Controller's review says covers potholes, cave-ins and ditches. Also new from the review: the 78,032 street defect reports in Cityworks for January 2015 to June 2016, before the Controller narrowed them to pothole repairs. The two queries were cross-checked: closed cases never exceed requests in a year, and the median never exceeds the 90th percentile.

No new sources were listed in this run.

### Leads for version 2

- A 311 query that splits Street Defect cases by status or by closing note, to separate potholes from cave-ins and ditches and to count open cases at retrieval (a backlog).
- The Controller's 2019 paving and potholes data release in full; the archived page's download link is empty. PhillyVoice says it found an 83-mile paving shortfall.
- Any current Streets Department paving plan or condition survey; none was found.

## Assess result (2026-12-25)

Script: `scripts/assess_philadelphia.py`. All 32 claims re-derived by a second path and set supported. The Controller's review was re-read as `pdftotext -raw` lines, where the response table is one band per line and was re-summed; the late count was re-derived as total minus on time. The service page was re-read through html.parser. The two Carto responses were re-read as text by regex rather than by the json module, and closed counts were checked again not to exceed requests. One wording fix in Extract: the statement for the 78,032 street defects in the Controller's data now says they were repair requests, as the review calls them, so the mechanical check that a demand statement counts requests passes. No figure is secondhand: the review is the City Controller's own, and the 311 figures are aggregates of the city's own table.

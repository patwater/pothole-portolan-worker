# New Orleans: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; New Orleans is one of them.

## Data regime (appears to be)

A US open data regime. New Orleans appears to publish 311 calls on its open data portal and to run a large federally funded road repair programme after Hurricane Katrina, reported by the city's infrastructure department. If that holds, New Orleans tests a city where disaster recovery money shapes street repair.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Repair output | Road programme projects completed | `program_output` |
| Spending | Federal recovery and city street spending | `spending` |
| Condition | Any pavement condition survey | `measured_condition` |

## Things to watch for in later behaviors

- **Federal money.** Keep federal and city money apart as the sources state them.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the 311 data code potholes separately?
2. Is there any network pavement condition survey?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

5 sources listed, found by web search only; no page was opened. New Orleans has a long 311 call dataset and an inspector general report on pothole repairs. No pavement condition report turned up in this search.

## Extract result (2026-12-25)

Eight claims (`scripts/extract_new_orleans.py`), all provisional until Assess.

- **Potholes filled.** The Department of Public Works' potholes page lists the potholes its Maintenance Division filled in each year from 2011 to 2016 and a running total of over 360,000 since May 2010. The six yearly figures sum to a little more than the stated total, which is consistent with "over". The page was last updated in October 2026 but gives no year after 2016, and does not say whether the years are calendar or fiscal.
- **Condition, secondhand.** The Inspector General's page for its March 2022 inspection of 311 pothole repairs says a pavement analysis the City published in 2016 showed 65 percent of streets in poor or very poor condition. The analysis itself was not fetched, so the index, its bands and the survey method are unknown.

Not written: the NOLA 311 page and the public infrastructure page are descriptive (311 channels; road projects listed under DPW, FEMA-funded Recovery Roads and Paths to Progress; QualityofLifeStat meetings). The data.gov catalog record names the 311 OPCD calls dataset on data.nola.gov, issued 2021-06-04 and modified 2026-12-23, with no counts. The potholes page says DPW refers potholes caused by utility, cable or water lines to the responsible agency, and that its ability to fill potholes may be limited by the budget.

No new sources were listed in this run.

### Leads for version 2

- The Inspector General's full inspection report and its brief (PDFs linked from the archived page), which may give repair times and how often repairs were verified.
- An aggregate query on the 311 OPCD calls dataset (2jgv-pqrq on data.nola.gov, per the catalog record): pothole requests by year and days to close, groups of ten or more.
- The City's 2016 pavement analysis itself, for the index, scale and method.
- RoadworkNola and the Recovery Roads programme pages, for miles repaired and federal and city spending kept apart.

## Assess result (2026-12-25)

Script: `scripts/assess_new_orleans.py`. Both pages were re-read through html.parser, where each yearly figure is its own line. The six yearly counts of potholes filled re-derive and are supported. The running total since May 2010 re-derives, and the yearly sum is not below it, but it stays provisional: it is stated as "over" and the page does not say when it was counted. The 2016 share of streets in poor or very poor condition re-derives and stays provisional because it is the Inspector General's secondhand account of a city analysis that was not fetched.

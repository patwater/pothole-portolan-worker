# Kansas City: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Kansas City is one of them.

## Data regime (appears to be)

A performance-data regime. The city appears to publish 311 call centre service requests with days to close on its open data portal, a citizen satisfaction survey that asks about street condition, and a pavement condition index in its street resurfacing plans. If that holds, Kansas City tests a city that may publish resident satisfaction with streets beside request and condition data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type and days to close | `reported_demand` |
| Repair performance | Days to close pothole requests | `response_time` |
| Perception | A resident survey on satisfaction with street maintenance | depends on content |
| Condition | A pavement condition index in resurfacing plans | `measured_condition` |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Perception is not condition.** A satisfaction score measures opinion, not the road, and is never a condition claim.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the 311 data carry a pothole type and close dates?
2. Which survey asks about streets, and how?
3. Is the PCI published with a scale and year?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Nine sources listed, found by web search only; no page was opened. Kansas City's 311 data has been studied (an ICMA data report, a 2022 chart of pothole complaints resolved) and the city runs a street preservation program, but the open data portal itself did not turn up by search in this run. City pages on reporting a pothole, 311 and Public Works are listed, with two city documents whose subjects are unconfirmed. Local reporting on how the city decides which potholes to patch first is a policy lead.

Open after this run: the address of the city's 311 dataset; whether the street preservation program publishes a condition index; the subjects of city documents 649 and 3876.

## Extract result (2026-12-13)

No claims. Every city source failed at fetch (kcmo.gov answered 403 under robots.txt), and the three fetched pages give no city figure that can be checked.

- **ICMA 311 data report page.** A landing page with no figures in the archived text.
- **2022 chart of pothole complaints resolved (datawrapper).** The chart's data is loaded from a linked spreadsheet and is not in the archived page. Its source line names Open Data KC's Pothole Tracker 2022 dataset (`frqd-pm5w` on data.kcmo.org).
- **KSHB article on how the city decides where to patch first (2019).** Journalism. It reports a year-to-date count of pothole requests, a winter count of potholes filled and its own reading of two days of cases; these stay leads, as with news reports elsewhere, and are not claims. It links Open Data KC's 2019 Pothole Requests dataset (`suq8-xyy7`).

Listed for the next fetch: a total row count from each of the two Open Data KC datasets, as aggregate queries with no records. The data.kcmo.org host has not been tried, so robots.txt may refuse it as it did kcmo.gov. Column names are unknown, so breakdowns by status and close date wait until a schema can be read without pulling rows. Stage set back to discovered.

## Extract result, second pass (2026-12-24)

One claim, provisional, by `scripts/extract_kansas_city.py`: the Open Data KC Pothole Tracker 2022 dataset (`frqd-pm5w`) held 41,139 rows when the aggregate count query was fetched on 2026-12-21. The archive is a single count with no records. The dataset's name and scope come from the archived 2022 chart, which the script checks still names Kansas City, its 311 center and Open Data KC and still links that dataset. It is reported demand only.

The 2019 Pothole Requests count (`suq8-xyy7`) answered 404 and is unavailable. The KSHB story stays a lead (journalism): it gives a year-to-date count of requests, a December-to-March count of potholes filled, a two-day reading of case closures, and the Public Works spokesperson's account that crews prioritize busy streets and stretches with many holes rather than first come, first filled. None of it is a claim.

Not sent back to discovered; the draft goes forward on what is archived. **Sources wished for:** a schema read of `frqd-pm5w` (column names only) so request counts by status and close date can be grouped; the current Open Data KC 311 dataset for the years since 2022; the Street Preservation Program's condition rating and lane miles, and the report-a-pothole page's repair standard, both on kcmo.gov, which refuses this fetcher under robots.txt; the citizen satisfaction survey's street maintenance results; the city budget's street resurfacing and pothole repair lines.

## Assess result (2026-12-24)

`scripts/assess_kansas_city.py` re-derived the one claim by a second path (a regex over the archived count response, and the chart's text through html.parser): it matches, and stays provisional because the dataset's columns have not been read, so whether every row is one request opened in 2022 is not confirmed.

## Draft result (2026-12-24)

`dossier.md` written from the one provisional claim, under "What residents reported", with a plain account of what is missing on condition, repair performance and spending. The KSHB triage account is mentioned as journalism and a lead, without figures.

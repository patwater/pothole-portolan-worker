# Denver: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Denver is one of them.

## Data regime (appears to be)

An open data and dashboard regime. Denver appears to publish 311 service requests on its open data catalogue, a pavement condition index for city streets, and potholes filled in its transportation department's reporting, with City Auditor reports on street maintenance. If that holds, Denver tests a mid-sized US city with an auditor and open 311 data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Denver 311 requests with a pothole type | `reported_demand` |
| Repair output | Potholes filled per year | `program_output` |
| Condition | A pavement condition index for city streets | `measured_condition` |
| Audit | City Auditor reports on street maintenance | depends on content |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is 311 data published with pothole types and close dates?
2. What index does Denver use?
3. What did the Auditor find on street maintenance?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Seven sources listed, found by web search only; no page was opened. Open data is thinner here than the scouting hoped: no 311 dataset or condition dataset turned up in this run, only the city's data and maps page. The strongest leads are the Auditor's audit of Denver 311 and agency case management and DOTI's resident level of service page, which may give response times. The street maintenance page and an industry summary of Colorado pavement are context.

Open after this run: whether Denver publishes 311 records or a PCI at all; the date and findings of the 311 audit; whether the level of service page reports actual times or only targets.

## Extract result (2026-12-13)

Three claims. Script: `scripts/extract_denver.py`.

- **Pothole service goal.** The Department of Transportation and Infrastructure's resident level of service page sets a goal in business days for pothole requests. The page says the goals come from historical average completion times and are not promises.
- **PCI and paving budget, 2025.** Read from Denver's row of the Colorado Asphalt Pavement Association's 2025 summary of local agency paving programs: paved lane miles, the annual asphalt program and the budget per lane mile (checked by division), and a PCI. This is a trade association's compilation of agency answers, so both claims stay provisional, and the summary says nothing of how or when Denver's index was surveyed.

Not written:

- **The 2025 audit of Denver 311** (auditor's letter dated August 21, 2025) and the auditor's annual report describe routing and oversight of requests across agencies, with no pothole figures. They are cited in the dossier's prose only.
- **Street maintenance and streets pages.** Repair practice in words (hot asphalt in warm weather, cold patch in winter); the sidewalk figures on the streets page are off topic.
- **Request counts.** No 311 pothole count was fetched. Denver publishes service requests in its open data catalog; Discover did not list a dataset endpoint, so this is the next source to find for Monitor.

## Assess result (2026-12-13)

Script: `scripts/assess_denver.py`. The level of service goal is supported, re-read from the parsed table. The PCI and the paving budget were re-read from the summary's raw line for Denver, with the budget checked against lane miles times the per-mile figure, and both stay provisional because the summary is a trade association's compilation rather than a city publication.

# Minneapolis: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Minneapolis is one of them.

## Data regime (appears to be)

A US open data regime. Minneapolis appears to publish 311 service requests on its open data portal and to report a pavement condition index for city streets in public works reporting. If that holds, Minneapolis tests a hard-winter city with both demand and condition published.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Condition | A pavement condition index for city streets | `measured_condition` |
| Repair output | Potholes repaired or streets resurfaced | `program_output` |
| Spending | Street paving in the capital programme | `spending` |

## Things to watch for in later behaviors

- **Season.** Freeze and thaw drive pothole counts; keep each figure's period exact.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which index and scale does the city use?
2. Does the 311 data carry close dates?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

7 sources listed, found by web search only; no page was opened. Minneapolis has a pavement condition survey with its own project page, an open data portal and yearly 311 datasets. Open questions are the survey's index and year, and the current 311 table.

## Extract result (2026-12-25)

One claim. Script: `scripts/extract_minneapolis.py`.

- **Survey cycle.** Public Works' project page says pavement condition data are collected by an automated data collection van, in four phases over four years, one section of the city each year; the resources page calls the sections quadrants. A policy claim about how the survey is organized. The page gives no condition score, no index name or scale, and no start year.

Not written:

- **Potholes page.** Repair practice in words only: cold mix for the worst potholes in winter, hot mix once the asphalt plants open in spring, and prevention by crack sealing, seal coating, overlays and reconstruction. Residents report by phone, email, the 311 app or the city website. No figures.
- **Open data page.** Not retrieved: its robots.txt answered with a redirect.
- **BTAA geoportal record of the 2019 311 dataset.** The archive holds only a browser verification page, so no dataset description or count.
- **Star Tribune articles** on the record pothole year after 2023 and on repair times by area: not retrieved (robots.txt answered HTTP 429).

## Leads for version 2

These are not listed sources; a later Discover run should list them so Fetch can try them.

- The pavement condition data collection quadrants map, a PDF linked from the resources page (dated 7-28-21 in its file name), which may say which quadrant was surveyed in which year.
- The city's open data site, where the open data page redirected, for the 311 service request tables with a pothole type and close dates. A grouped count by year is what is wanted, never rows.
- Any Public Works report that publishes the survey's results: the index name and scale, a citywide average or a distribution by band.
- The city's capital budget for street paving, and any yearly count of potholes patched, which the Star Tribune lead suggests the city keeps.

## Assess result (2026-12-25)

Script: `scripts/assess_minneapolis.py`. The survey cycle claim is supported: re-read from the parsed project page, where the word after "take" and the word before "phases" agree, and the resources page still names the quadrants. It is the only claim, and it describes how the survey is organized, not what it found.

## Draft result (2026-12-25)

`dossier.md` written from the one supported claim. It says plainly that the survey's results, request counts, repair times, patch counts and spending were not archived, and describes the repair practice from the potholes page in words only.

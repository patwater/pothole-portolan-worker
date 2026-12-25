# Houston: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Houston is one of them.

## Data regime (appears to be)

A US open data regime. Houston appears to publish 311 service requests, pothole requests among them, through its open data portal, and its public works department reports pothole repairs and street rehabilitation. If that holds, Houston tests a very large Sun Belt city with no zoning and a drainage-heavy street budget.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Repair performance | Close dates and any published repair promise | `response_time` |
| Repair output | Potholes repaired counts | `program_output` |
| Spending | Street and drainage spending, which may be bundled | `spending` |

## Things to watch for in later behaviors

- **Bundled budgets.** Street and drainage money may share one fund; record what a figure covers as the source states it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the 311 data code potholes separately and carry close dates?
2. Does the city publish any pavement condition index?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

6 sources listed, found by web search only; no page was opened. Houston publishes its 311 requests as public map services rather than a portal table, with a heat map view and a service level directory. No pavement condition report turned up in this search; a condition index and repair budget are the open questions.

## Extract result (2026-12-25)

29 claims. Script: `scripts/extract_houston.py`.

- **Pothole summary, 2015 to 2018.** A three-page summary written by Houston Public Works (its PDF metadata names an HPW author) and released through KTRK-TV in February 2019. For each year it gives potholes reported to 311, reports not fitting the pothole definition, potholes filled from 311 calls, those filled by the next business day, proactive fills, and a total. Each total reproduces as proactive fills plus next-business-day fills. For 2015 to 2017 the not-fitting column plus the filled column equals the reports column; for 2018 they sum to three more than the reports, which the summary does not explain, so the 2018 claims carry a caveat. The total counts only next-business-day 311 fills, not every 311 fill. The definition of a pothole grew from 2.2 by 5.5 feet in 2015 to 5 by 5 feet in 2016, so 2015 is not on the same footing. The summary also gives 16,000 lane miles maintained and a crew capacity of up to 300 potholes a day. It leaves an unfilled placeholder ("X (or X%)") for the share of reports larger than a pothole, and it does not say whether its years are calendar or fiscal years. All of it stays provisional: the copy is the station's, not a city publication.
- **About Houston 311.** Launch in August 2001 and "more than 500,000" service requests a year of all types. The page says each request gets a deadline for resolution but gives none for potholes.

Not written:

- **311 heat maps.** The archived page is an application shell; it says the map is archived and holds no figures.
- **The summary's pictures.** A chart under "BY COMMUNITY" on page 1 and an image on page 3 cannot be read as text.
- **Condition and spending.** No pavement condition index, survey or street budget is in the archives.

## Leads for version 2

These are leads only; none was listed or fetched in this run.

- The 311 page links a "Pothole Tracker", a "311 Public Data Dashboard" and "Service Request Data"; any of these may give current pothole request counts and close times.
- The three map services and the service request directory listed by Discover returned 404 on 2026-12-24; their current addresses need to be found again.
- The summary points to the city's pothole initiative page at houstontx.gov/potholes.
- A pavement condition survey and a street maintenance budget from Houston Public Works or the city budget book.

## Assess result (2026-12-25)

Script: `scripts/assess_houston.py`. All 29 claims re-derived from a second reading: the summary as `pdftotext -raw` lines, each table row split into tokens, each total rebuilt from the proactive and next-business-day lines and compared with the stated sum; the 311 page through the HTML parser. One supported (the 311 launch year). Twenty-eight provisional: the 27 from the summary because the copy is a station's release of a department document, not a city publication, and the document leaves its "X (or X%)" placeholder unfilled (the 2018 reports, not-fitting and 311-fill claims also because that row is three requests out); and the yearly service request figure because it is an undated, rounded lower bound across all request types. None demoted.

## Draft result (2026-12-25)

`dossier.md` written from 28 of the 29 claims. The 311 launch year is not cited, since the renderer would print it as a quantity; the prose says only that Houston has long run 311. The definition claim's unit was reworded in `scripts/extract_houston.py` so that it reads in a sentence, and Extract and Assess were re-run (no value changed). Content checks pass. The personal-data warnings are the 311 helpline's own public phone number and email on the archived city pages; the PDF was reviewed by hand and holds yearly aggregates only.

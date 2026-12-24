# New York City: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; New York City is one of them.

## Data regime (appears to be)

A performance-management regime layered over very large open data. The city appears to publish 311 requests with a pothole complaint type, the Department of Transportation's own pothole repair work, a street pavement rating of lane-miles in good, fair and poor condition, and the Mayor's Management Report, which may give potholes repaired and days to close each year. If that holds, New York City tests how an official performance report sits beside the raw data it summarises.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A Department of Transportation street pavement rating, possibly reported as the share of lane-miles rated good | `measured_condition` |
| Demand | 311 service requests with a pothole complaint type on the city's open data portal | `reported_demand` |
| Repair performance | Potholes repaired and average days to close, possibly in the Mayor's Management Report | program_output or response_time |
| Spending and output | Lane-miles resurfaced and the street maintenance budget | spending or program_output |
| Audit | City Comptroller audits of street resurfacing or pothole repair | depends on content |

## Things to watch for in later behaviors

- **Fiscal year.** The city's fiscal year appears to run July to June. Keep periods as each source states them.
- **Report versus data.** Where the Mayor's Management Report and the open data disagree, record both with their methods; never pick one silently.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. What is the pavement rating's name, scale, method and survey cycle?
2. Which 311 complaint types count as potholes, and since when?
3. Does the Mayor's Management Report define potholes repaired and days to close?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Twelve sources listed, found by web search only; no page was opened. Condition has a strong lead in the Street Pavement Rating dataset and the Mayor's Management Report DOT chapters, which appear to report the share of streets rated good and pothole repair times across several years. Repair has the closed pothole work orders dataset and its metadata; demand has the 311 dataset from 2010 on, record-level and to be fetched as aggregates only. Oversight is unusually rich: three Comptroller audits on pothole repair, repair tracking and the MMR's own indicators. The mayor's September 2026 release on the 200,000th pothole is a program_output claim at most.

Open after this run: which street ratings method the MMR uses and its survey cycle; whether the work orders dataset carries both report and repair dates; the dates of the three Comptroller audits.

## Extract result (2026-12-13)

Fourteen claims written, all provisional, all from two NYC Comptroller audit pages, because every current source failed to fetch: the MMR 2026, PMMR 2026, MMR 2025 and MMR 2020 DOT chapters, the work orders metadata PDF and the mayor's September 2026 release. The three archived open data pages are catalog pages and carry no figures.

- **Audit ME15-114A (June 29, 2016), Fiscal Year 2015.** The MMR's potholes repaired (citywide, local streets, arterial highways), DOT's bridge repairs told to the auditors, the arterial and bridge share of repairs, the MMR's average days to repair on local streets in FY2014 and FY2015, the auditors' shares repaired in 16 to 30 days and after 30 days, DOT's 30-day goal and the 15-day liability window in Administrative Code §7-201(c)(2). The audit found duplicate and triplicate entries in the FITS list behind the MMR count, so the repair counts are caveated.
- **Audit MJ02-119A (November 14, 2002).** The MMR's FY2002 potholes repaired, DOT's informal standard of 65 percent of orders within 30 days, and the auditors' FY2001 sample (average days to complete).
- **Audit MJ11-065A (February 6, 2012)** holds no pothole figure. It tested three critical MMR indicators for FY2009 and FY2010, one of them average days to close a pothole work order where repair was done, and gave only limited assurance that they were accurate because of manual calculation errors and no independent check. DOT agreed with the findings. Worth a sentence in the dossier.
- The street pavement rating catalog page states the scale: ratings from 1 to 10, good 8 to 10, fair 4 to 7 (on local streets a 7 counts as good), poor 1 to 3. No percentages were archived.

**Stage set back to discovered.** Current figures need the open data. One source is listed for the next Fetch, `nyc-dataset-columns`: the Socrata catalog entries (column names and descriptions, no row values) for the closed pothole work orders, pavement rating and 311 datasets, whose column names the archived pages do not give.

The dataset queries themselves wait on proposal `queue/proposals/2026-12-13-002-register-new-york-datasets.md`, because the fetcher refuses a query on any dataset not registered in its policy and that file is supervisor-owned. Once approved: a grouped 311 query on Street Condition and Highway Condition requests by descriptor and year (groups of 10 or more, reported demand only), closed work orders by year on `x9wy-ing4` (and report-to-repair days if it has both dates), and pavement rating category by year on `6yyb-pb25`.

**2026-12-24, fetch unblocked.** The `nyc-dataset-columns` source was removed. The Socrata catalog response carries metadata fields named description, contact_email and columns_description, and the personal-data check reads those names as record-level columns, so every scheduled Fetch failed on it and blocked the city (runs 49489897510 on Dec 15 and the Dec 17 run). The column names it was meant to confirm are only needed for the dataset queries that wait on proposal 2026-12-13-002, so nothing is lost now. The draft goes ahead from the archived audits and catalog pages.

## Extract result (2026-12-24)

Sixteen claims, from `scripts/extract_new_york.py`: the fourteen from the two Comptroller audits, unchanged, and two policy claims from the Street Pavement Ratings catalog page, the scale's good floor (8 on a 1 to 10 scale) and poor ceiling (3). The catalog page gives no shares, survey year or coverage. Stage moves to extracted; current figures still wait on proposal 2026-12-13-002 and on the MMR chapters, which failed to fetch.

**Sources wished for:** the Mayor's Management Report and Preliminary MMR DOT chapters at addresses that fetch (they report the share of streets rated good and pothole repair times), the work orders metadata PDF, and the three dataset queries named in the proposal.

## Assess result (2026-12-24)

`scripts/assess_new_york.py` re-derived all 16 claims through html.parser, sentence by sentence, taking each figure by its position among the sentence's numbers: 7 supported, 9 kept provisional, none speculative. The FY2015 citywide count equals its local and arterial parts, and the FY2001 sample leaves the 14 open orders the audit names. Kept provisional: the MMR repair counts and averages (the audit found duplicates and questioned the records behind them), the bridge count DOT gave the auditors, the approximate arterial and bridge share, the FY2002 count and the FY2001 sample.

## Draft result (2026-12-24)

`dossier.md` written from all 16 claims: the pavement rating scale, the FY2015 and FY2002 repair counts with the audits' doubts about them, the FY2014 and FY2015 average repair times and the FY2015 tail past the 15-day liability window, the 2002 standard and sample, and the 2012 audit's limited assurance on the MMR pothole indicator (in words; no figure). It says plainly that nothing describes the city after FY2015 and that pavement shares, complaint counts and spending were not archived.

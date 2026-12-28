# Leeds: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, statistics series and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Leeds is one of them. Scope: the network for which Leeds City Council is the highway authority. The West Yorkshire Combined Authority holds some transport roles and passes on some funding across five councils; its figures count here only where they give Leeds City Council's own network.

## Data regime (appears to be)

An English national statistics and council papers regime, like Manchester's. Leeds City Council appears to be the local highway authority, reporting road condition to the Department for Transport's road condition statistics (shares of principal and non-principal classified roads where maintenance should be considered), with a highways maintenance programme and a highways asset management plan in executive board and scrutiny papers, and, under the Department for Transport's funding conditions, a local highways maintenance transparency report. Leeds also appears to publish some open data through Data Mill North, a regional portal. Pothole reports go through the council's online form. If that holds, Leeds tests a second English metropolitan council beside Manchester, with a regional open data portal as a possible extra strand.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | DfT road condition indicators for Leeds by road class | `measured_condition` |
| Transparency | A local highways maintenance transparency report required by DfT funding | `measured_condition`, `spending`, `program_output` |
| Programme | Highways maintenance programme and capital spend in executive board papers | `spending`, `program_output` |
| Oversight | Scrutiny board reports on highways; internal audit | depends on content |
| Demand | Pothole reports to the council, possibly aggregated on Data Mill North | `reported_demand` |
| Output | Potholes repaired and repair times in performance reports | `program_output`, `response_time` |

## Things to watch for in later behaviors

- **City council, not the combined authority.** Keep Leeds City Council's network apart from West Yorkshire totals; never add or substitute combined authority figures.
- **Condition indicators are not PCI.** The national indicators are shares of road length in a band, by road class, from machine surveys with their own methods; unclassified roads may use a different survey. Record indicator, class, year and method; do not convert.
- **Industry surveys are surveys.** The annual ALARM survey reports what authorities said, not a measurement; label it plainly if used.
- **Financial year.** April to March; keep the year as stated.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank Leeds against another council.
- **Record-level data.** Report datasets, on Data Mill North or FixMyStreet, can hold locations and free text. Rule 7 applies: aggregates only; Data Mill North is not an aggregate-only host in the fetcher, so no row download may be listed.
- **Currency.** Pounds sterling; no conversion without a cited rate.
- **Identifiers.** Any table or dataset id in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does Leeds publish a local highways maintenance transparency report, and which year?
2. Is there a scrutiny or executive board report giving pothole repairs and response times against a target?
3. Does Data Mill North hold a highways or pothole dataset with a human landing page?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

Eleven sources listed, found by web search only; no page was opened. Leeds's council papers are well indexed on democracy.leeds.gov.uk. The strongest leads are the highways maintenance transparency report, which Leeds publishes as a council web page, and the 2024 scrutiny board review of the highway maintenance strategy. Also the Highways Infrastructure Asset Management Strategy 2022-2027 with its decision report and plan page, the February 2025 capital programme and the 2025/26 budget book for spending, a 2026 council news release on pothole repair speed, a Data Mill North dataset page titled potholes and expenditure, and the Department for Transport's road condition tables and its release for the year to March 2026. Spaces in the democracy site's URLs were written as %20, the same address as the search result; two URLs keep the + the search result had.

Passed over: several democracy.leeds.gov.uk results came only with a session segment in the path (the September 2024 scrutiny board pack, the board's statement on highways maintenance, its 2023/24 end of year statement, a cover report appendix of October 2024, quarterly capital updates), and a preview-link copy of the transparency report; none was listed with that segment. Data Mill North also lists historic pothole and pothole claims datasets, which are probably record-level and were not listed.

Open questions: which year the transparency report covers; whether the scrutiny statement and the October 2024 strategy appendix can be found at a clean address; whether the Data Mill North resource is aggregate and current. Not known whether Data Mill North blocks bots.

## Extract result (2026-12-28)

Twenty-five claims written by scripts/extract_leeds.py, all provisional, and two spending claims in pounds (total and carriageway highways maintenance spend for 2025-26) extracted and held by extract_common until the kind_units check accepts sterling. The September 2026 transparency report, a council web page, carries most of them: red, amber and green road condition shares by class for 2023 to 2025, potholes repaired in 2025-26 (the core report and the annex agree), the 40 mm pothole threshold, Category 2 and 3 targets, lengths and areas treated in 2025-26 and the 2026-27 structural plan. Its Category 3 target is 28 days in section A3.1 but 30 calendar days in table B3.1; the table figure was written and the disagreement noted in the caveat. The March 2026 news release gives weekly and year-to-date pothole repairs for early 2026. DfT's 2026 release gives England-wide red shares as context. The Data Mill North page describes a potholes and expenditure dataset for April 2009 to April 2018 but holds no figures; the data file itself was not archived. DfT's tables page is only a list of spreadsheet links. Six council committee documents and the asset management plan page could not be fetched (robots.txt refused on democracy.leeds.gov.uk; the plan page returned HTTP 404).

## Leads for version 2

- The Data Mill North file behind the potholes and expenditure page (294 bytes, April 2009 to April 2018), if it proves to be aggregate only.
- DfT tables RDC0120 and RDC0130 (ODS), for Leeds's red shares on the national series, as the London dossier read them.
- The 2024 scrutiny board review of the highway maintenance strategy, for measured repair performance against the category targets and the backlog.
- The transparency report's unit costs of permanent and temporary pothole repairs and its funding sources, once sterling is accepted.

## Assess result (2026-12-28)

scripts/assess_leeds.py re-derived all twenty-five claims from html.parser table cells. Fourteen are supported (A and B and C road shares, potholes repaired, the threshold, the Category 2 target, lengths and areas treated); eleven stay provisional (unclassified road shares, the Category 3 target the report states two ways, the news release counts, the 2026-27 plan, the England-wide context).

## Draft result (2026-12-28)

dossier.md written from the twenty-five claims. It lists the missing pothole report counts, measured repair times, committee papers, the Data Mill North file, Leeds's DfT table figures and the held sterling spending.

# Stockholm: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Stockholm is one of them. Scope: Stockholms stad (the municipality), not Stockholm County or Region Stockholm.

## Data regime (appears to be)

A Swedish municipal regime with national bodies behind it. The city's traffic office (Trafikkontoret, under the traffic committee, trafiknämnden) appears to manage municipal streets and to report in its annual operating report (verksamhetsberättelse) and committee papers; the city's audit office (Stadsrevisionen) may have reviewed street maintenance. National bodies may add context: the Swedish Transport Administration (Trafikverket) for state roads, the Swedish Association of Local Authorities and Regions (SKR) for municipal street maintenance backlog, and the municipal key figures database (Kolada) for spending per inhabitant. Damage reports appear to go through a city reporting service (Tyck till or a similar app). Sources will be in Swedish. If that holds, Stockholm tests a Nordic capital, beside Oslo and Helsinki, where studded winter tyres shape wear and the city's own annual reports carry the figures.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Spending | Street operation and maintenance in the traffic committee's budget and annual report | `spending` |
| Condition | Street condition from a municipal survey, if published | `measured_condition` |
| Backlog | A maintenance backlog (underhållsskuld) stated by the city or by SKR | `backlog` |
| Oversight | Stadsrevisionen reports on street maintenance | depends on content |
| Demand | Damage reports through the city's reporting service, if published | `reported_demand` |
| Repair output | Potholes repaired or square metres repaved, if published | `program_output` |

## Things to watch for in later behaviors

- **City, not state roads.** Keep the city's street network apart from Trafikverket's roads inside the municipality.
- **Currency.** Swedish kronor spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Winter.** Studded tyres and winter maintenance may be bundled with street maintenance in budgets; record what a figure covers.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Report and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the traffic office publish a street condition survey or a backlog figure?
2. Does the traffic committee's annual report give potholes repaired or repair times?
3. Has Stadsrevisionen reviewed street maintenance?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

Nine sources listed, found by web search only; no page was opened. By type: 6 audit, 2 budget, 1 agency_page. The audit office (Stadsrevisionen) publishes an annual report on each committee, and its reports on the city's traffic committee for 2021, 2022 and 2023 are the strongest leads, with the auditors' 2024 statement on the committee, the city-wide audit report for 2025 and the audit office's own account of 2025. Spending comes from the city's 2025 annual report and the executive board's proposed 2026 budget. No street condition survey, backlog figure or pothole repair count for the city turned up, and no traffic committee operating report (verksamhetsberättelse) for the city surfaced in search.

Passed over: Region Stockholm also has a trafiknämnd, for public transport, and its annual report for 2025 came up first for the city committee's name; it is not the street authority and was not listed. Trafikverket's Stockholm news on state road resurfacing was not listed, since state roads are outside scope. Documents on insynsverige.se, a third-party mirror of municipal papers, were not listed because the search did not say which municipality they come from. Party budget proposals other than the executive board's were not listed.

Notes for Fetch: the audit reports sit on both start.stockholm.se and start.stockholm, as the search returned them.

Open questions: whether the traffic office reports street condition or a backlog at all; where the city traffic committee's own operating report is published (meetingspublic.stockholm.se is the likely place); whether the 2024 audit annual report on the committee exists.

## Extract result (2026-12-28)

5 claims written by `scripts/extract_stockholm.py`; two kronor figures held by extract_common (proposal 2026-12-13-001). Eight sources archived; the executive board's 2026 budget proposal answered 404. What the archives hold:

- **Audit annual report 2021 on the traffic committee** (dated 23 March 2022): the review of street and bridge maintenance found serious gaps in the committee's knowledge of the network's condition and in the financial planning of maintenance; the operation and maintenance strategy had not been revised since 2010; no maintenance plans for streets existed; seven recommendations. A review of customer cases (fault reports, complaints, questions) found no targets for handling times.
- **Audit annual report 2022** (22 March 2023): all seven recommendations still open at follow-up; street and traffic installation costs over budget because of higher street maintenance costs (kronor, held).
- **Audit annual report 2023** (25 March 2024): follow-up review found the committee had not fully acted; bridges get annual condition assessments but streets do not; no city-wide maintenance plan for streets; condition assessment of streets folded into a street scanning project; three further recommendations; the committee's net costs (kronor, held).
- **Auditors' statement on 2024**: internal control still not sufficient; no street figures. **City-wide audit report 2025 and the audit office's account of 2025**: no street maintenance review. **City annual report 2025**: traffic indicators (parking, bus speed, emissions, car traffic), none on street condition or maintenance. **Traffic office page**: responsibilities, and fault reports through the Tyck till app or by phone; no figures.

Not found in the archives: any street condition measure (the audit office says none is made annually), any maintenance backlog figure, any count of fault reports, any repair target or measured repair time, any count of repairs.

## Leads for version 2

- The street scanning and analysis project the 2023 audit mentions, and any condition results it has produced.
- The traffic committee's own operating report (verksamhetsberättelse) and committee papers on meetingspublic.stockholm.se.
- The audit office's 2024 annual report on the traffic committee, which would show whether the three 2023 recommendations were acted on.
- The adopted 2026 city budget, in place of the proposal that answered 404.

## Assess result (2026-12-28)

`scripts/assess_stockholm.py` re-derived all 5 claims from `pdftotext -raw` text: 4 supported, 1 provisional (the 2021 finding of no handling-time target, which covers all customer cases and predates the new case system).

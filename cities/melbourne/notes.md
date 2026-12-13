# Melbourne: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Melbourne is one of them.

## Data regime (appears to be)

A performance-framework regime split by road ownership. State arterial roads appear to be run by the Victorian transport department and local roads by councils, which report standard indicators, including the share of sealed local roads maintained to condition standards, through a statewide local government performance framework. The state Auditor-General may have audited road maintenance. If that holds, Melbourne tests a standard council indicator reported the same way across a state.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition, local roads | A council indicator for sealed local roads maintained to condition standards | `measured_condition` |
| Condition, arterials | State reporting on arterial road condition | `measured_condition` |
| Spending | Council and state road maintenance budgets | `spending` |
| Demand | Council request systems and any state road fault channel | `reported_demand` |
| Audit | Victorian Auditor-General reports on road maintenance | depends on content |

## Things to watch for in later behaviors

- **Which Melbourne.** The City of Melbourne is one small council; record whether a figure covers it, another council, or the metropolitan area.
- **Indicator definition.** A share maintained to a council's own standard depends on that standard; record it.
- **Currency.** Australian dollars; the financial year runs July to June.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. What does the local government performance framework report on roads, and for which councils?
2. Does the state report arterial road condition?
3. What did the Auditor-General find?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Seven sources listed, found by web search only; no page was opened. Victoria's regime is a statewide reporting framework plus audit, and the leads fit it. The City of Melbourne's road management plan (a 2025 edition and the council page) sets inspection and repair standards; the Local Government Performance Reporting Framework dataset on data.gov.au and its 2025-26 indicator guide may give each council's sealed local road condition and requests; and the Victorian Auditor-General's 2021 Maintaining Local Roads report and dashboard audit council road maintenance. VAGO's report on state-controlled roadways covers the roads the state runs through the city.

Open after this run: whether the reporting framework gives the City of Melbourne a sealed road condition figure and how condition is defined; which edition of the road management plan is current; whether the state roads report gives a figure for metropolitan Melbourne.

## Extract result (2026-12-13)

Nine claims, all provisional, all from the Victorian Auditor-General's two audits (scripts/extract_melbourne.py). None is a City of Melbourne figure. The council's own sources were not fetched: its road management plan and its page answered 403, and data.gov.au disallows this bot in robots.txt.

- **State arterial roads (2017 audit, data to 2015-16).** For VicRoads' two metropolitan regions, the change in cracking and roughness from 2005-06 to 2015-16 (Metropolitan North West worsened sharply; Metropolitan South East cracked more but grew smoother), and each region's 2015-16 pavement funding. Also VicRoads' statewide pavement maintenance spend for 2015-16 and its pothole hazard size (more than 300 mm across and 100 mm deep in a sealed traffic lane). The audit does not say which council areas each metropolitan region covers.
- **Local roads (2021 audit).** The statewide average share of councils' sealed roads above their renewal intervention level, 2014-15 to 2019-20. The City of Melbourne was not one of the five councils audited.
- **Kept out of the ledger.** A note under one of the 2021 audit's charts says Melbourne City Council "spent 492 per cent more than total expected network costs", from the unaudited ALG1 grants-commission data for 2016-17 to 2018-19, and was left off the chart. It is a percentage, not money, so it cannot be a `spending` claim, and the audit itself warns the dataset holds reporting errors. Mention it only if a later source confirms the underlying spend.
- **Dashboard.** The VAGO dashboard page holds only the report's summary text; no claim.

Listed for the next fetch: the state data directory's copy of the performance reporting dataset (the likely home of the City of Melbourne's own sealed road condition and request rates), and a customer service requests dataset that may be the City of Melbourne's. The state directory's host could not be reached from this session, so whether the scheduled fetch can reach it is untested. Stage set back to discovered.

# Taipei: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Taipei is one of them.

## Data regime (appears to be)

A Taiwanese open data regime. Taipei appears to publish many datasets on its open data platform, including citizen reports from its 1999 hotline, and its roads office may publish pavement inspection or road smoothness figures. Sources will be in Chinese. If that holds, Taipei tests an East Asian city beside Seoul and Singapore.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 1999 hotline reports with a road category | `reported_demand` |
| Condition | Pavement inspection or smoothness figures | `measured_condition` |
| Repair output | Potholes or road sections repaired | `program_output` |
| Spending | Road maintenance spending | `spending` |

## Things to watch for in later behaviors

- **Currency.** New Taiwan dollar spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Are 1999 hotline reports published with a road category?
2. What measure does the roads office use for pavement condition?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

3 sources listed, found by web search only; no page was opened. Taipei's 1999 hotline has a published table of time limits for each request type, and a commission that runs it. No data.taipei dataset address or pavement condition report turned up in this search.

## Extract result (2026-12-25)

Five claims, all `policy`. Script: `scripts/extract_taipei.py`, which reads the two OpenDocument tables (archived as .bin) with zipfile and ElementTree, row by row.

- **Current 1999 time limits for urban road potholes** (laws.gov.taipei file 0000172469). The row 市區道路坑洞處理 goes to the Public Works Department's New Construction Office (工務局 新工處), with a first stage of reaching the site within a set number of hours and finishing an emergency repair within a set number of hours, and a second stage in days (完成回復及系統登錄). The road subsidence row (路面下陷掏空) has a second stage only.
- **Earlier version** (file 0000162625). Potholes were split by road width: roads over 8 metres to the New Construction Office, with the same limits as the current row (cross-checked), and roads of 8 metres and under to the district offices under the Civil Affairs Department (民政局 各區公所), with an emergency repair limit and no arrival limit.
- Neither table states an effective date; which one is current is read from the file numbers and the files' own properties, and each caveat says so. 回復 in the second stage can mean a reply or a restoration; the table does not say.

Not written:

- **The Research, Development and Evaluation Commission's home page** names the 1999 hotline among its services and lists service awards, with no counts of reports or of potholes and no record of time limits met. It is checked only for the hotline's name.
- **Reports, condition, spending.** None of the three archives gives a count of 1999 reports, a pavement condition measure, a repair count or a budget.

## Leads for version 2

Not listed in sources.yaml in this run, so the city can go on to a draft; each is a lead for a later Discover, not a confirmed source.

1. The commission's 1999 hotline statistics (its menu has 1999市民熱線 and 公文檢核與統計分析), for counts of pothole reports by type and the share handled within the time limits.
2. data.taipei datasets on 1999 cases or road repairs (道路坑洞), if published with a road category.
3. The New Construction Office (新建工程處) for road pavement inspection, smoothness or repaving figures and its maintenance budget.

## Assess result (2026-12-25)

Script: `scripts/assess_taipei.py`, which reads content.xml as a tag-stripped string and finds each limit by position after the request type's name, unlike Extract's ElementTree rows. All five re-derive. The current table's two first-stage limits (reach the site, emergency repair) are supported. The two second-stage limits stay provisional because 回復 can mean a reply or a restoration, and the earlier table's narrow-road limit stays provisional as an earlier, undated version. Units (hours, days) and periods match the tables.

## Draft result (2026-12-25)

`dossier.md` written from the two supported and three provisional claims. It says plainly that no condition measure, report count, achieved repair time, repair output or spending was found. The two ODT archives were reviewed by hand for the personal-data check: they hold only the table of request types, offices and time limits; their file properties carry editor account names, which are not quoted anywhere. The commission's page carries the commission's public contact details only.

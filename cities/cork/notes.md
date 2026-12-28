# Cork, Ireland: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for more cities; Cork is one of them.

## Data regime (appears to be)

A national-grant regime with a shared pavement system. Cork City Council appears to maintain regional and local roads in the city, with national roads under Transport Infrastructure Ireland. Irish local authorities appear to rate regional and local roads in MapRoad, a shared pavement management system, often on the PSCI (Pavement Surface Condition Index) scale of 1 to 10, and to spend Department of Transport regional and local road grants under a yearly roadworks programme that the council adopts. Pothole reports appear to go through the council's customer service line and possibly a national reporting route. Council minutes, the annual roads programme and the National Oversight and Audit Commission's local authority performance indicators may give condition shares and spending. If that holds, Cork tests a city whose condition figure comes from a national system on a 1 to 10 scale and whose money is mainly a central grant, and the city boundary changed in 2019.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Share of regional and local roads by PSCI band | `measured_condition` |
| Spending | Regional and local road grants and the council's roads budget | `spending` |
| Output | Kilometres resurfaced in the roadworks programme | `program_output` |
| Demand | Pothole reports to the council | `reported_demand` |
| Oversight | NOAC performance indicators and reports | `measured_condition`, `policy` |

## Things to watch for in later behaviors

- **Boundary change.** The city boundary was extended into the county in 2019; figures before and after may cover different networks. Record the year and the network.
- **Index.** PSCI is a visual rating on a 1 to 10 scale, not a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **City or county.** Cork County Council is a separate authority; do not take its figures for the city.
- **Grants are not total spending.** Department grants may be only part of road spending; record whose money a figure is.
- **Outputs are not condition.** Kilometres resurfaced are `program_output`.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Rule 7 applies: aggregates only.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Do the NOAC indicators give Cork City's share of roads by PSCI band, and for which years?
2. Does the council publish its annual roads programme with grant amounts?
3. Does the council report pothole counts or a repair target anywhere?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-27)

12 sources listed, found by web search only; no page was opened. Condition: the NOAC Performance Indicators Report 2023 (a copy hosted on a county council's site) and the national indicator trend report for 2014 to 2019, whose roads indicators should give the share of regional and local roads in each PSCI band by authority. Spending: the council's adopted budgets for 2026 and 2025, its 2026 budget release, the audited annual financial statement for 2024, the local government auditor's statutory audit report for 2024, and the Department of Transport's 2026 roads grant announcement. Output: the council's annual reports page. Press as leads: the Irish Examiner on the 2026 resurfacing programme, and two Echo reports on pothole reports and pothole damage claims.

Thin spots. No noac.ie copy of a recent indicators report came up, and no 2024 or 2025 edition was found by title; Fetch should prefer a noac.ie copy if a later Discover finds one. No council page for reporting potholes, no pothole count from the council itself, and no roads programme or schedule of works for the city turned up; council meeting agendas may hold the roads programme but none was identified by subject. Many results were Cork County Council's (corkcoco.ie), a separate authority, and none was listed. The Irish Examiner and the Echo may refuse bots or sit behind a paywall. MapRoad data itself is not public as far as searches show.

Open after this run: which PSCI bands and years the NOAC reports give for Cork City; whether the indicators split the network before and after the 2019 boundary extension; whether any council source gives a pothole count or repair target.

## Extract result (2026-12-28)

Six claims written; four euro spending claims built and held until the publish check accepts euros (proposal 2026-12-13-001). Script: `scripts/extract_cork.py`.

- **Road lengths (policy).** The 2026 adopted budget gives the length of road to be maintained under each maintenance line: national primary (B01), regional (B03) and local (B04). The 2025 adopted budget gives the same three lengths, which may be carried forward rather than recounted.
- **Complaints and liability claims, January 2019 to June 2020 (reported demand).** From an Echo report of September 2020 based on council records released under the Freedom of Information Act: complaints about potholes, and public liability claims relating to potholes. Secondhand.
- **The 2026 resurfacing tender (program output, planned).** From an Irish Examiner report of January 2026 on the council's invitation to tender: the area to be resurfaced and the number of roads. Secondhand and planned, not done.
- **Held (euros):** the 2026 budget for local road maintenance and improvement (the B04 block, which sums to its summary row) and for local road surface restoration (B0402); the amount paid on the pothole liability claims; the tender ceiling.

Not written:

- **No condition figure for Cork City.** The national performance indicator trend report for 2014 to 2019 describes the PSCI scale and the reporting bands but gives national figures only, as the Dublin run also found. The NOAC 2023 indicators report, which would give Cork City Council's own PSCI shares, was refused (HTTP 403).
- **The Echo's June 2025 report** of over 14,000 pothole complaints in three years combines Cork City Council and Cork County Council, separate authorities, so no city figure can be read from it.
- **The 2024 audited annual financial statement** gives euro amounts only (held category). The 2026 budget release and the annual reports page carry no road figures; the annual reports themselves were not archived.
- **The statutory audit report and the Department of Transport's 2026 grant announcement** were refused under robots.txt.

## Leads for version 2

These are leads only; none was listed or fetched in this run.

- The council's annual reports for 2020 to 2025, linked from the archived list page; their NOAC indicator appendix would give the share of regional and local roads rated on the PSCI and the share in each band, and kilometres strengthened and resealed, as Dublin City Council's did.
- A noac.ie copy of the NOAC performance indicators report for 2023 or a later year.
- The council's own Freedom of Information release on pothole complaints, or its service delivery plan reports, for a recent count.

## Assess result (2026-12-28)

Script: `scripts/assess_cork.py`. All six claims re-derive. The three road lengths are read from `pdftotext -raw` lines of both budget books, where each maintenance heading is followed by its payroll, overheads and non-pay lines and then the length; they are supported. The two Echo figures and the Examiner's planned area re-derive from the html.parser text and stay provisional, because each is a newspaper's report of a council record or tender that was not itself archived.

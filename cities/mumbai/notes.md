# Mumbai: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Mumbai is one of them.

## Data regime (appears to be)

A seasonal and court-watched regime. The municipal corporation appears to take pothole complaints through an app and portal, publish counts during the monsoon, and spend heavily on concreting roads, while the Bombay High Court has heard public interest cases on potholes that may have produced affidavits with figures. If that holds, Mumbai tests a regime where courts and the monsoon drive what is published.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Pothole complaints through the municipal corporation's app or portal | `reported_demand` |
| Repair output | Potholes filled and roads concreted | `program_output` |
| Spending | Road budget and concreting contracts in the municipal budget | `spending` |
| Court record | Affidavits or orders in pothole cases before the High Court | depends on content |
| Condition | Any road condition survey by the municipal corporation | `measured_condition` |

## Things to watch for in later behaviors

- **Seasonality.** Counts may cover the monsoon only; record the period exactly.
- **Court documents.** A figure in an affidavit is the filer's statement; record who filed it.
- **Currency.** Indian rupees; the financial year runs April to March.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the municipal corporation publish complaint or repair counts, and for which periods?
2. What figures appear in the court record?
3. How much of the road budget goes to concreting, and does any source measure condition?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Ten sources listed, found by web search only; no page was opened. Mumbai's sources are, as the scout expected, seasonal and press-heavy. No BMC primary document turned up in this run: the complaint counts from the Pothole QuickFix app and the live dashboard, the concreting cost claims and the High Court proceedings were all found through Free Press Journal, Outlook, ThePrint and Indian Kanoon. They are listed so Fetch and Extract can trace each figure to a BMC or court record, and none can be a claim on its own. Indian Kanoon carries one judgment text, which is a court record.

Open after this run: the address of the BMC live pothole dashboard and whether it can be archived; the BMC budget document for roads; which High Court orders carry figures.

## Extract result (2026-12-24)

Twenty-two claims written, all provisional, by `scripts/extract_mumbai.py`. No BMC document was archived, and the Indian Kanoon judgment was unavailable after three attempts, so every figure is the press reporting BMC data, officials or a BMC affidavit.

- **Complaints (reported demand).** Pothole QuickFix app: 3,193 complaints from mid-June to 16 July 2025 (860 deemed invalid), against 413 on the earlier app by mid-July 2024. Citizens' complaints of 3,468 from 11 June to 18 July 2025; 7,675 from June to 2 August 2025 (about 6,500 in the same period of 2024); 10,361 from 1 June to 19 August 2025, of which 5,550 valid (the total less 1,326 invalid, 2,758 unrelated and 727 under other agencies; the script checks the subtraction).
- **Work (program output, backlog).** 2,059 app complaints resolved by 16 July; 3,258 citizen complaints and 2,961 engineer-detected potholes resolved by 18 July; 3,297 potholes found by engineers' inspections; 8,983 complaints resolved and 1,378 pending on 19 August (they sum to the total, so "resolved" includes closures as invalid). About 25,632 tonnes of mastic in 2024; mastic cookers peaking at 33 a day in 2024 and 24 in 2025. The 19 July article gives a total of 6,758 potholes, seven fewer than its citizen plus engineer parts; the caveat says so. The 2 August resolved and pending counts sum to one fewer than the total.
- **Network and concretisation.** A 2,050 km network, 1,333 km concretised by August 2025 and 1,224 km by March 2024 (BMC affidavit via PTI). The concretisation project covers 714.10 km (2,175 roads); 1,575 roads were complete by June 2026. The 48-hour repair standard is a policy claim.
- **Held back (rupees).** Six spending claims built and held by extract_common until the kind_units check reads rupees (proposal 2026-12-13-001): pothole repair spending of 202, 156 and 89 crore rupees in 2023-24, 2024-25 and 2025-26; a 42 crore tender for 2026-27; 273 crore spent in the 2023 monsoon per the BMC's affidavit; and 5,520.48 crore for the concretisation project in the 2026-27 budget. The articles' monsoon allocation figures (154 crore in 2025 against 205 crore in 2024, and a 79 crore tender against 155 crore) conflict with one another and with the year-by-year spending; they were not built.
- **Not extracted.** Ward-level complaint counts, which the articles present as a league table; an official's remark that potholes fell from 92,000 to 32,000 over six years, which does not say what was counted or when; the "64% redressal rate" headline, which is the app's resolved share and adds nothing to the two counts.

**Wanted for a later version:** the BMC's live pothole dashboard (named in the July 2025 article; address not found), any BMC roads department annual or monsoon report, the BMC budget book for roads, the Indian Kanoon judgment text and the BMC's High Court affidavits, and any road condition survey.

## Assess result (2026-12-24)

`scripts/assess_mumbai.py` re-derived all 22 claims by a second path (each article through html.parser, one text node per line, with short patterns of its own) and re-checked the article sums from that reading: valid complaints as the total less exclusions, resolved plus pending as the total on 19 August, and the concretisation project's roads. None failed. All 22 are kept provisional: every figure is the press reporting BMC data or officials, with no BMC document archived. The 2024 app count is attributed only to "reports", the 2024 same-period count is rounded, and the 19 July total is seven short of its parts.

## Draft result (2026-12-24)

`dossier.md` written from all 22 provisional claims. Before drafting, units of the resolved, pending, engineer-found and mastic-cooker claims were shortened ("complaints", "potholes", "mastic cookers") so the rendered markers read cleanly; extract and assess were re-run, values unchanged. Complaint counts are in a table under "What residents reported" with the disclaimer, and resolved counts, engineer-found potholes, mastic and concretisation under repair performance. Ward counts are left out on purpose and the held rupee figures named.

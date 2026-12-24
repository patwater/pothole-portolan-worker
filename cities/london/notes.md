# London: working notes

Behavior: Scout, 2026-12-11. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, statistics series and reports are leads for Discover to confirm, not facts.

An earlier scout of London (2026-11-26, scheduled run 45885560800) failed before writing anything, which left the city blocked with `run_failure`. The supervisor asked for this scout on 2026-12-11, and this run clears that block.

## Data regime (appears to be)

**A national statistics regime layered over a fragmented city.** London has no single highway authority. Transport for London appears to run a small share of the network (the main red routes), while the 32 boroughs and the City of London each run their own roads. Road condition seems to be reported upward to the national Department for Transport, which publishes condition indicators by highway authority in its road condition statistics. Complaints about potholes appear to be scattered across borough reporting systems, TfL's own channel and third-party sites such as FixMyStreet. This is the regime the pilot agenda proposed for London: the condition data may be good and comparable, while demand data has no single home.

| Strand | What appears to exist | Kind when extracted | Lead (unverified) |
|--------|-----------------------|---------------------|-------------------|
| Condition, national | Department for Transport road condition statistics, with tables by local highway authority giving the share of roads where maintenance should be considered, from machine surveys | `measured_condition` | Not found yet. The table ids, the survey method, the road classes covered and whether London boroughs appear in them must all be confirmed |
| Condition, London-wide | A London-wide condition report for borough roads, possibly compiled by the boroughs' technical advisory group or London Councils | `measured_condition` | Not found yet |
| Condition, TfL network | Condition figures for the roads TfL runs, possibly in TfL's annual reports, asset management documents or board papers | `measured_condition` | Not found yet |
| Works and spending | Highway maintenance spending by borough and by TfL, possibly in national local authority finance returns, TfL budgets, or national pothole funding allocations | `spending` (money) or `program_output` (potholes filled, area resurfaced) | Not found yet |
| Demand | Pothole reports through borough systems, TfL, and FixMyStreet; FixMyStreet may publish aggregate counts by council | `reported_demand` | Not found yet. Whether any channel publishes counts for all of London is unknown |
| Audit and oversight | London Assembly committee reports, borough scrutiny reports, or national audit reports on local road maintenance | Depends on the content | Not found yet |
| Industry surveys | An annual industry survey of local authority road maintenance in England and Wales, which may report London as a region | Depends on the content; it is a survey of authorities, not an engineering measurement | Not found yet |

## Things to watch for in later behaviors

- **Which body owns which road.** A London figure must say whether it covers TfL roads, borough roads, or both. Never add TfL and borough figures unless the sources state the same method, year and road class.
- **Condition indicators are not PCI.** The national indicators appear to be a share of road length in a band (for example, where maintenance should be considered), from machine surveys with their own method. Record the indicator name, the road class, the survey year and method as given. Do not convert to a PCI or any other index unless a published crosswalk is cited.
- **Road class matters.** National statistics may report principal roads, non-principal classified roads and unclassified roads separately, with different survey methods for each. Keep the classes apart.
- **Industry surveys are surveys.** A survey of highway authorities that reports estimated backlogs or pothole counts is a report of what authorities said, not a measurement. Record who ran it and how, and label it plainly.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank London against other cities or boroughs against one another.
- **Record-level reports.** FixMyStreet and borough systems publish individual reports with locations and free text. Rule 7 applies: only aggregates, never rows that point to a person or a private address.
- **Currency and years.** Spending is in pounds sterling, and UK public bodies report by financial year (April to March). Keep the financial year as the period and do not relabel it as a calendar year. Any conversion must cite the rate, its date and its source, or be left out.
- **Identifiers.** Any table or dataset id in this file is a guess until Discover confirms it on the live page. Fetch must not build a URL from an id that has not been confirmed.

## Open questions for Discover and Fetch

1. Do the Department for Transport's road condition tables list London's boroughs and TfL, which road classes do they cover, and for which years?
2. Is there a London-wide condition report for borough roads, who publishes it, and is it public?
3. Does TfL publish condition figures for its own network, and with what indicator?
4. Can highway maintenance spending be found per borough and for TfL, separately from other transport spending?
5. Does any reporting channel publish aggregate pothole report counts for London, and does FixMyStreet publish counts by council?
6. Has the London Assembly or a national audit body reported on London road maintenance or pothole repair?

## Scout result (2026-12-11)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-11)

Eighteen sources listed, found by web search only; no page was opened. The national strand is the Department for Transport's road condition tables and annual release, their method page, and the new local road maintenance ratings with their method. The borough strand turned out richer than the scout expected: since 2025 every local highway authority in England publishes a highway maintenance transparency report, and at least 13 London authorities' reports showed up in search. The Department's 2026 index of those reports is listed, with the City of London and Lambeth reports as format tests; the other boroughs should be listed from the fetched index rather than one search at a time. TfL's own network has only weak leads so far (a data.gov.uk indicator listing and a July 2026 Assembly committee letter on capital renewals). The London-wide borough condition report found is the 2019 edition, re-hosted by Hounslow; no newer edition turned up. The 2026 ALARM industry survey appears to have a London breakdown and is listed as a survey, not a measurement. Demand has one aggregate lead, mySociety's FixMyStreet geographic counts.

Open after this run: whether the national tables list London authorities, whether TfL publishes a condition indicator, and whether a current London-wide condition report exists.

## Extract result (2026-12-13)

Thirty-three claims, from `scripts/extract_london.py`, all from four archives: the City of London's 2026 transparency report, Lambeth's 2026-27 annex, TfL's 29 July 2026 letter to the Assembly's Budget and Performance Committee, and the 2026 ALARM industry survey.

- **City of London (Square Mile only).** Red shares for A, B and C, and unclassified roads, 2023 to 2025; about 1,008 potholes and similar defects repaired in 2025-26; the 20 mm investigation threshold; highway spending for 2024-25 and 2025-26.
- **Lambeth.** 642 potholes filled in 2025-26; total and reactive repair spending; its defect response targets. The annex's three repair counts add to 4,344, not the 4,226 it states; that is recorded as a caveat, not corrected.
- **TfL road network (5 percent of London's roads).** The green share of TLRN carriageway for each year from 2015-16 to 2025-26, and TfL's proposed versus steady-state carriageway renewals. The table heading says "condition score of 70+" while its footnote defines green as RCI under 40; the footnote matches DfT's bands.
- **ALARM 2026.** London boroughs' reported red share (18 percent, target 11) and the average one-time catch-up cost per borough (£38.2 million). Both are survey responses to a trade body, extrapolated, and labelled so.

Nothing was taken from the DfT index, notes, ratings or methodology pages (no London figures in them), the TfL KPI listing, the FixMyStreet pages, the 2019 "Pothole City?" release, or the 2024 Assembly motion. The motion quotes London Councils' State of the City report 2022 (a £1.9bn backlog and a £275m annual gap); that report is the lead to list, not the motion's restatement.

**Sent back to discovered.** London-wide condition of borough roads is in DfT's regional tables, which the archived index links to. RDC0121, RDC0123 and RDC0131 are listed from those links for the next Fetch. When they are archived, Extract runs again and adds the London region rows; the claims above stay. The tables are ODS files, so the next Extract will need a converter (LibreOffice is installed here; odfpy is not).

**Held spending figures.** Five spending claims are built by the script but not written, because the publish check accepts only US-dollar units (proposal 2026-12-13-001): City of London highway maintenance spending for 2024-25 and 2025-26, Lambeth's total highway maintenance and reactive repair spending for 2025-26, and TfL's proposed carriageway renewals of £10 million a year. They are written on the next Extract once the check accepts pounds. TfL's £25 million a year steady-state need is a backlog claim and is written now.

## Extract result (2026-12-24)

Thirteen claims added from DfT's three regional tables, archived on 2026-12-15, for 41 in all. The ODS workbooks are read in `scripts/extract_london.py` with the standard library (zipfile and ElementTree on `content.xml`); no spreadsheet program is used.

- **RDC0121, red share of classified roads, London region.** A roads and motorways: 4 percent in 2018-19, then 7, 6, 8 and 8 percent from 2022-23 to 2025-26. B and C roads: 11 percent in 2024-25 and 13 percent in 2025-26. London figures for 2019-20 to 2021-22 are suppressed ([y]) because TfL stopped funding borough SCANNER surveys; A road surveys restarted in 2023. The London B and C figure rests on 22 of 33 authorities in 2024 and 2025 and 26 of 33 in 2026, and the London cell is flagged for non-SCANNER methods. 2018-19 is kept as the last pre-gap year, with a caveat that coverage may differ.
- **RDC0123, red, amber and green, 2025-26.** A roads 60 green, 32 amber, 8 red; B and C roads 56 green, 31 amber, 13 red. Amber and green are voluntary returns.
- **RDC0131, red share of unclassified roads.** 13, 15, 17 and 19 percent from 2022-23 to 2025-26. No mandated survey method; not comparable with the classified tables.
- DfT says FYE 2026 is the last year of these tables: the PAS 2161 standard from April 2026 has five categories not backward compatible with red, amber and green.

The five pound-denominated spending claims stay held (proposal 2026-12-13-001 is still open). Sources wished for: London Councils' State of the City report 2022 (cited by the 2024 Assembly motion), a current LoTAG condition report, the other 31 boroughs' transparency reports, and any aggregate pothole report count.

## Assess result (2026-12-24)

`scripts/assess_london.py` re-derived all 41 claims by a second path: the PDFs as `pdftotext -raw` lines, the DfT workbooks' `content.xml` by regular expressions over the XML text, with no XML parser. 16 supported, 25 kept provisional, none speculative. In raw reading order the City of London's B and C table prints after the unclassified table; it is the only other three-column table, so the reading stands. Kept provisional: the City of London B and C shares (3.56 km of B road), its estimated pothole count and approximate resurfacing, Lambeth's pothole count (the note's own counts do not add up), every TLRN green share (the heading says "condition score of 70+" while the footnote defines green as RCI under 40), TfL's steady-state need, both ALARM figures, DfT's London B and C red shares (partial coverage, some non-SCANNER returns), both green shares (voluntary returns) and the 2018-19 A road share (before the survey gap).

## Draft result (2026-12-24)

`dossier.md` written from all 41 supported and provisional claims in the ledger. Borough roads are described from DfT's regional tables, TfL's network from its letter to the Assembly, and the City of London as one authority up close; ALARM is labelled as a survey. Financial years are written as "the year to March" in prose and tables, so the number check does not read the second half of "2025-26" as a typed figure. The five held sterling spending claims are named under what could not be found. The remaining dossier warnings are years followed by a comma (proposal 2026-11-17-004).

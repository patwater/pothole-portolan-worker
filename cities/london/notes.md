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

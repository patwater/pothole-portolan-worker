# Los Angeles: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Los Angeles is one of them.

## Data regime (appears to be)

A segment-level condition regime. The city's street services bureau appears to publish a pavement condition index for each street segment, alongside MyLA311 service requests on the open data portal and controller audits of the paving program. If that holds, Los Angeles tests a city that may publish condition street by street rather than as one network score.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A pavement condition index by street segment, possibly with a network average and a letter grade | `measured_condition` |
| Demand | MyLA311 service requests with a pothole or street repair type | `reported_demand` |
| Repair performance | Potholes repaired and miles resurfaced, possibly on a bureau dashboard | `program_output` |
| Spending | Paving budgets, including state and county transportation sales-tax money | `spending` |
| Audit | City Controller audits of street paving or pothole repair | depends on content |

## Things to watch for in later behaviors

- **Segment data.** If the index is published per segment, any network figure must say how segments were weighted (by length, by area or by count).
- **Fiscal year.** Keep July-to-June fiscal years as stated.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is the condition index published per segment, and with what scale and survey year?
2. Which MyLA311 request types are potholes?
3. What did controller audits find about paving and repair?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Nine sources listed, found by web search only; no page was opened. Condition has a strong lead: a PCI scores dataset, a historical PCI dataset, an ArcGIS PCI layer from October 2020, and StreetsLA's pages on current statistics and how streets are rated. Demand has an archived 311 dataset for 2013 and 2014 and the MyLA311 FAQ; a current 311 dataset was not found in this run. Repair and policy have the mayor's pothole surge release and a March 2026 Crosstown analysis, which is journalism and can be a lead only. No City Controller paving audit turned up.

Open after this run: the PCI survey year and share of the network surveyed; whether a current MyLA311 dataset exists; whether the Controller has audited street resurfacing.

## Extract result (2026-12-24)

Seven claims, from `scripts/extract_los_angeles.py`, all provisional.

- **StreetsLA, Current Statistics and Data page.** Pothole work in the winter storm response of February 4 to March 12, 2024: service requests closed, individual repairs and square feet repaired (program output; the desktop and mobile versions of the table agree). The average resurfacing cycles StreetsLA states, 15 to 20 years for select streets and 25 to 30 for local streets (policy). The page also gives the network as about 23,000 lane miles; not written, since no claim kind fits a network inventory.
- **Mayor's release, February 21, 2026.** More than 10,000 potholes repaired since the December storm (a rounded lower bound), and the goal of repaving at least 120 lane miles by the end of 2026.
- **Wrong city.** The archived `la-pci-scores` page is San Francisco Public Works' PCI dataset on data.sf.gov, not Los Angeles. Nothing is taken from it. Discover's search matched the wrong catalog entry; Los Angeles PCI must be found again.
- **No figures.** The 2013-2014 311 catalog page describes call sources and wait times and points to the MyLA311 service request dataset from 2016 on (`ndkd-k878`), which was not archived. The MyLA311 FAQ says the new 311 platform did not migrate requests made before March 28, 2025. The Crosstown story (March 2026) is journalism, a lead only: it cites MyLA311 pothole report counts and StreetsLA paving miles, which are the primary data to find.

**Sources wished for:** Los Angeles's own PCI dataset or StreetsLA's citywide PCI and grade shares; StreetsLA's how-streets-are-rated page at a working address; the MyLA311 service request dataset as an aggregate query (would need registration in the fetcher's dataset policy); StreetsLA's miles-paved series; the City Controller's or the budget's figures on street resurfacing spending.

## Assess result (2026-12-24)

`scripts/assess_los_angeles.py` re-derived all seven claims through html.parser: the storm table's pothole row cell by cell (the mobile view agrees), the cycles and the mayor's figures from the joined text. 3 supported (the storm figures), 4 kept provisional: the two average cycles (no period stated), the rounded lower bound of potholes repaired, and the repaving goal.

## Draft result (2026-12-24)

`dossier.md` written from all seven claims. It says plainly that no Los Angeles condition figure, request count, repair time, miles-repaved series or spending figure was archived, names the San Francisco page archived by mistake, and keeps the storm-response counts as crew work for one period, not annual totals. The Crosstown analysis is mentioned only as a lead to StreetsLA's miles-paved series, with no figure from it.

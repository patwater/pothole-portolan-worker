# Rome: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for another dozen cities; Rome is one of them.

## Data regime (appears to be)

An Italian audit and budget regime with famously visible potholes. Roma Capitale splits its streets between a main network run by the city's infrastructure department (the Dipartimento Infrastrutture e Lavori Pubblici, formerly Simu) and a local network run by the fifteen municipi. Road maintenance appears to run through large framework contracts, with a recent push of resurfacing works ahead of the 2025 Jubilee. Oversight may come from the city's own control bodies, the regional section of the Corte dei conti, and the national anti-corruption authority (ANAC), which has looked at road maintenance contracts before. Citizen reports may come through a city contact centre and app, and compensation claims for pothole damage may be counted in council papers. Sources will be in Italian. If that holds, Rome tests a large capital where the evidence is spending, contracts and audits rather than a condition index.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Spending | Road maintenance and resurfacing in the city budget and Jubilee works | `spending` |
| Repair output | Kilometres or square metres resurfaced, potholes repaired | `program_output` |
| Oversight | Audits or opinions on road maintenance contracts | depends on content |
| Demand | Citizen reports or compensation claims for road damage, if counts are published | `reported_demand` |
| Condition | Any road condition survey of the main network | `measured_condition` |

## Things to watch for in later behaviors

- **Jurisdiction.** Record whether each figure covers the main network run by the city department, a municipio's local network, or all of Roma Capitale; ANAS and the region run roads that cross the city too.
- **Currency.** Euro spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Jubilee money.** Separate one-off Jubilee or national recovery plan (PNRR) funding from the regular maintenance budget.
- **Demand is not condition.** Any count of reports or claims stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does Roma Capitale publish any condition survey of its main road network?
2. What do the budget and Jubilee documents say about road maintenance spending and output?
3. Have ANAC, the Corte dei conti or the city's own auditors reported on road maintenance?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-27)

10 sources listed, found by web search only; no page was opened. By type: 5 audit, 1 budget, 1 council_document, 3 other. The strongest lead is the city's own public services oversight agency (Agenzia per il controllo e la qualità dei servizi pubblici locali di Roma Capitale, agenzia.roma.it): a report on accidents and compensation claims from poor road maintenance, its 2024 annual report in full and its mobility chapter, its 2025 quality of life survey and a 2021 report on residents' complaints. Spending and output come from the Jubilee 2025 programme of works on the national commissioner's site and the mayor's November 2025 report to the city, which was found only on a trade press site. Press gives leads on compensation costs and on the plan to resurface 800 km of main roads by 2026.

Open after this run:
- No page on the city's own site (comune.roma.it) came up in any search, for the infrastructure department, the budget or the DUP; the site may be poorly indexed or may turn away bots. A copy of the report to the city on the city's domain would be better than the trade press copy.
- No ANAC or Corte dei conti document specific to Rome's road maintenance was confirmed; ANAC search results were opaque document ids and were not listed.
- No road condition survey of the main network turned up. Condition is likely to be missing; spending, program output and compensation claims look like the strongest strands.
- The agency's claims report has no year in its search result.

## Extract result (2026-12-28)

Eleven claims written; four euro spending claims built and held until the publish check accepts euros (proposal 2026-12-13-001). Script: `scripts/extract_rome.py`.

- **Damage claims, 2015 to 2021 (reported demand).** From the public services oversight agency's April 2022 study of claims for damage from missing or inadequate road maintenance: requests for compensation on the main network received by the infrastructure department, claims filed with the municipi for their roads, the two together, claims passed to the city's insurer (Assicurazioni di Roma) in 2021, and about eleven thousand road surface reports through the city's single reporting system over 2020 and 2021. The chart labels were read by column under each year, and for every year from 2016 to 2020 the main-network figure plus the municipal figure equals the total printed in Figure 5. These count what residents filed, not the roads.
- **Network split, resurfacing and the 2026 contracts (the mayor's report, November 2025).** About 800 km of main roads run by the department out of more than 8,000 km; about 630 km of main roads resurfaced under the roads plan by mid-2025; and fifteen three-year framework agreements from 2026 covering main and municipal roads alike. The administration's own statements, read from a trade press copy.
- **Held (euros):** almost 6 million euros paid by the insurer over 2016 to 2020; an average settlement cost of just under 7,000 euros a claim; more than 330 million euros spent on the roads plan by mid-2025; the 600 million euro tender for 2026 to 2028.

Not written:

- **No condition survey.** No archive gives any engineering measure of the pavement. The auto.it article reports a tyre retailer's "road danger indicator" that ranks Italian cities; it is not a pavement survey and is not used. The AGI article reports an opposition councillor's dossier; journalism, not used.
- **The agency's 2024 annual report, its mobility chapter and its 2025 quality of life survey** carry no road surface figures (transport, waste, street cleaning and lighting only). Its 2021 report on complaints sent to the agency itself is too small to separate road maintenance.
- **The Jubilee 2025 programme of works** gives only euro allocations, and its text layer disagrees on the main roads item (47 million euros in its summary table and one reading of the item, 50 million in the item's funding box), so nothing is read from it.

## Leads for version 2

These are leads only; none was listed or fetched in this run.

- A copy of the report to the city on the city's own domain, in place of the trade press copy.
- The city's annual accounts (rendiconto di gestione), which the agency names as the source of the claim counts, for years after 2020.
- Any survey of the main network's surface that the infrastructure department or its contractors run under the framework agreements.
- The single reporting system's own statistics of road surface reports, by year.

## Assess result (2026-12-28)

Script: `scripts/assess_rome.py`. All eleven claims re-derive from `pdftotext -raw` lines, a different reading from Extract's layout columns. The agency's chart labels come out left to right above each year axis; each total equals both its Figure 5 label and the sum of the Figure 1 and Figure 2 labels for that year, and the insurer's 2021 label is repeated in the text. Seven claims are supported. Four stay provisional: the three from the mayor's report (the administration's own account, read from a trade press copy) and the road surface report count (rounded to thousands, span unclear).

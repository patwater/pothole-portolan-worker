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

10 sources listed, found by web search only; no page was opened. By type: 5 audit, 1 budget, 1 council_document, 3 other. The strongest lead is the city's own services quality agency (Agenzia per il controllo e la qualità dei servizi pubblici locali di Roma Capitale, agenzia.roma.it): a report on accidents and compensation claims from poor road maintenance, its 2024 annual report in full and its mobility chapter, its 2025 quality of life survey and a 2021 report on residents' complaints. Spending and output come from the Jubilee 2025 programme of works on the national commissioner's site and the mayor's November 2025 report to the city, which was found only on a trade press site. Press gives leads on compensation costs and on the plan to resurface 800 km of main roads by 2026.

Open after this run:
- No page on the city's own site (comune.roma.it) came up in any search, for the infrastructure department, the budget or the DUP; the site may be poorly indexed or may turn away bots. A copy of the report to the city on the city's domain would be better than the trade press copy.
- No ANAC or Corte dei conti document specific to Rome's road maintenance was confirmed; ANAC search results were opaque document ids and were not listed.
- No road condition survey of the main network turned up. Condition is likely to be missing; spending, program output and compensation claims look like the strongest strands.
- The agency's claims report has no year in its search result.

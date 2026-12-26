# Bengaluru: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for a dozen more cities; Bengaluru is one of them.

## Data regime (appears to be)

An app-and-court regime. Roads in Bengaluru appear to sit with the municipal corporation, Bruhat Bengaluru Mahanagara Palike (BBMP), which may have been restructured into a Greater Bengaluru Authority and several corporations in 2025. Pothole counts and filling progress appear to be announced by the corporation, often in response to orders of the Karnataka High Court, which has heard public interest litigation on potholes for years. Complaints may come through a corporation app (Fix My Street or Sahaaya) and the corporation may have run pothole tracking dashboards. The Comptroller and Auditor General of India may have audited road works in a performance audit of urban local bodies in Karnataka. If that holds, Bengaluru tests a regime where courts and app dashboards, not engineering surveys, drive what is published; Mumbai, already in the funnel, is the other Indian city to compare with.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Output | Potholes identified and filled, often announced as campaign totals | `program_output` |
| Demand | Pothole complaints through a corporation app or helpline | `reported_demand` |
| Spending | Road maintenance and white-topping budgets | `spending` |
| Oversight | CAG audit, High Court orders and affidavits | `policy`, `backlog` |
| Condition | Unlikely: perhaps a road inventory or survey by a consultant | `measured_condition` |

## Things to watch for in later behaviors

- **Potholes counted are not condition.** A count of potholes identified by the corporation is a program or survey output whose method is usually unstated; record how it was counted, and do not treat it as a condition index.
- **Demand is not condition.** Any count of complaints stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Institutional change.** If BBMP was split or renamed in 2025, record which body published each figure and for what area.
- **Fiscal year and units.** India's financial year runs April to March; amounts in rupees, often in crore (ten million) or lakh (one hundred thousand). Record units as given.
- **Court documents.** High Court orders may name petitioners; use only aggregate figures, and do not list documents that are mainly lists of named people.
- **Record-level data.** Rule 7 applies to any app or complaint data: aggregates only.
- **Identifiers.** Any app, dataset or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the corporation publish any measure of road condition, or only pothole counts?
2. Has the CAG audited Bengaluru road maintenance, and which report?
3. What do the High Court proceedings record about potholes filled and outstanding?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

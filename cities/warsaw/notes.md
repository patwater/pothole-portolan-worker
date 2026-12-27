# Warsaw: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for another dozen cities; Warsaw is one of them.

## Data regime (appears to be)

A Polish regime with a city contact centre and a roads authority. Warsaw's city roads appear to be run by the Zarząd Dróg Miejskich (ZDM, the municipal roads authority), with district offices responsible for some local roads. Residents report road defects through the Warsaw 19115 contact centre, which may publish counts or open data on reports. Polish cities often survey pavement condition with a national system for assessing road surfaces, and the Supreme Audit Office (Najwyższa Izba Kontroli, NIK) has audited road maintenance in local government. Sources will be in Polish. If that holds, Warsaw tests a Central European city with a contact centre and possibly a published condition survey.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Road defect reports to the 19115 contact centre | `reported_demand` |
| Condition | A pavement condition survey of city roads | `measured_condition` |
| Repair output | Potholes repaired or square metres patched, after winter | `program_output` |
| Spending | Road maintenance in the city budget or ZDM reports | `spending` |
| Oversight | NIK audits of local road maintenance | depends on content |

## Things to watch for in later behaviors

- **Jurisdiction.** Record whether each figure covers ZDM's roads, district roads or the whole city; national roads within the city may be under another authority.
- **Currency.** Polish zloty (PLN) spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does ZDM publish a pavement condition survey, and with what index and classes?
2. Does the 19115 contact centre publish counts of road defect reports?
3. Has NIK audited Warsaw's road maintenance?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

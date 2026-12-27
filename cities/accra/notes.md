# Accra: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for a dozen more cities; Accra is one of them, chosen as a West African capital to set beside Nairobi's sparse-data regime.

## Data regime (appears to be)

A sparse-data regime with national road statistics. Urban roads in Accra appear to fall under the national Department of Urban Roads, through its Accra office, with the Accra Metropolitan Assembly holding a smaller local role, while the Ghana Highway Authority manages trunk roads through the city. Greater Accra is split among many metropolitan, municipal and district assemblies, so "Accra" may mean the metropolitan assembly's area or the wider region. There appears to be no open service request system that publishes pothole reports as data. What may exist is the roads ministry's road condition mix (shares of the network in good, fair and poor condition, by agency), the Ghana Road Fund's annual reports on maintenance spending, the Ghana Audit Service's reports on the assemblies and road agencies, and the national budget statement's roads section. If that holds, Accra tests a second "not found" city and whether national statistics break out the capital.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A national road condition mix with an urban roads row, possibly by region | `measured_condition` |
| Spending | Road Fund disbursements to the urban roads department and the assemblies | `spending` |
| Repair output | Kilometres of routine and periodic maintenance, pothole patching, if reports state them | `program_output` |
| Oversight | Audit Service reports on assemblies and road agencies | `policy` or caveats |
| Demand | Little or nothing published as data; complaints likely in news and social media only | `reported_demand` |

## Things to watch for in later behaviors

- **Which Accra.** Record whether a figure covers the metropolitan assembly, Greater Accra region, or the whole country; a national figure is not an Accra figure unless the source breaks it out.
- **Several agencies.** Urban roads department, highway authority and the assemblies each maintain part of the network; record which one a figure covers.
- **Currency.** Spending will be in Ghana cedis; a non-dollar spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Journalism.** Press coverage of potholes is likely to be the most plentiful material; it is a lead only, never a claim.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Rule 7 applies: aggregates only.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the roads ministry's condition mix break out urban roads in Accra or Greater Accra?
2. How much of the Road Fund goes to the urban roads department's Accra office or the assemblies?
3. Do Audit Service reports on the metropolitan assembly or the urban roads department mention road maintenance?
4. Is there any complaints channel whose counts are published?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-27)

Twelve sources listed, found by web search only; no page was opened. The richest lead is the Department of Urban Roads' annual reports for 2024, 2023 and 2022 (2020 and 2021 also exist on the same site), which may give the urban road condition mix and pothole patching output by metropolitan area. The roads ministry's programme based budgets for 2025 and 2026 and its 2026 to 2029 development plan may give the national condition mix by agency; the highway authority's 2018 condition report covers trunk roads, perhaps by region. The Accra Metropolitan Assembly's 2025 composite budget and its 2026 narrative statement cover the assembly's own area. The Auditor-General's 2022 report on ministries and agencies may have roads findings. Two press stories are leads only.

Left out on purpose: press stories about an audit finding against named officials of the department's Accra office (they name individuals), and a press story whose address carries a currency sign.

Not found: any complaints channel publishing counts, which fits the sparse-data hypothesis. Open after this run: whether the department's reports break condition out for Accra; how the assembly's area relates to the department's Accra office; whether the highway authority's page holds figures or only links. Spending figures in cedis are held under proposal 2026-12-13-001. The government sites (dur.gov.gh, mofep.gov.gh, highways.gov.gh, ama.gov.gh) may be slow or unreachable from the runner, as the Kenyan sites were for Nairobi; nothing here suggests they block bots.

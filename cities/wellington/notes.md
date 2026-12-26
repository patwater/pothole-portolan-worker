# Wellington: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for another dozen cities; Wellington is one of them.

## Data regime (appears to be)

A New Zealand council regime. Wellington City Council appears to report against mandatory non-financial performance measures for roads in its annual report, which in New Zealand include smooth travel exposure on sealed roads, the share of the sealed network resurfaced, and the share of service requests responded to within a target time. Transport asset condition may sit in a council asset management plan and in national road asset benchmarks. Sources will be in English. If that holds, Wellington tests a regime where a national rule makes every council publish the same handful of road measures, alongside the smaller network Auckland already covers in this project.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Smooth travel exposure on sealed roads, a roughness-based measure | `measured_condition` |
| Program output | Share of the sealed network resurfaced in the year | `program_output` |
| Response time | Share of roading service requests responded to within target | `response_time` |
| Spending | Road maintenance and renewals in the long-term plan and annual report | `spending` |
| Policy | Levels of service and targets set in the long-term plan | `policy` |

## Things to watch for in later behaviors

- **Mandatory measures.** If annual reports use the national measures, record the target and the result separately, for each financial year (1 July to 30 June).
- **Smooth travel exposure is not a PCI.** Record it as the share of travel on roads within a roughness threshold, as the source defines it, and never convert.
- **Currency.** New Zealand dollar spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which year's annual report is the latest with road measures?
2. Is there a transport asset management plan with condition figures?
3. Has the Office of the Auditor-General reported on council road assets?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

# Hamilton, Ontario: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for about a dozen more cities; Hamilton is one of them.

## Data regime (appears to be)

An Ontario asset management and council report regime. Hamilton appears to be bound by Ontario Regulation 588/17, which requires municipalities to publish asset management plans with levels of service and condition for core assets, roads included. The city may report a Pavement Quality Index or PCI and the share of roads in poor condition, an infrastructure deficit, and a roads capital programme in its budget. Council and committee reports (Public Works Committee) may report pothole repairs, winter pothole volumes and the Ontario Minimum Maintenance Standards (O. Reg. 239/02) repair times by road class. Hamilton was also the subject of a high-profile court case and judicial inquiry over a road friction report, which may make road safety and maintenance reporting more visible. If that holds, Hamilton tests a provincial regulatory regime where condition and repair-time standards are set by the province.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | PQI or PCI and the share of roads by condition band, in the asset management plan | `measured_condition` |
| Backlog | An infrastructure deficit or renewal backlog for roads | `backlog` |
| Spending | Roads capital and operating budgets | `spending` |
| Policy | Minimum Maintenance Standards pothole repair times by road class | `policy` |
| Output | Potholes repaired per year | `program_output` |
| Demand | Pothole service requests | `reported_demand` |
| Response | Repair times against the standard | `response_time` |

## Things to watch for in later behaviors

- **Index.** Ontario municipalities use PQI, PCI or other indices on different scales. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Standards are not results.** The Minimum Maintenance Standards set a time to repair a pothole of a given size on a given road class; that is `policy`, not a measured response time.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Service request data can hold addresses and free text. Rule 7 applies: aggregates only.
- **Currency.** Canadian dollars; no conversion without a cited rate.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Which index does the asset management plan use, and from which survey year?
2. Do council reports give potholes repaired and repair times against the standards?
3. Is there an auditor general report on roads maintenance?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

12 sources listed, found by web search only; no page was opened. Condition and asset management: the 2022 transportation asset management plan, the corporate asset management overview and a 2025 summary of assets. Audits: the City Auditor's releases on the roads value for money audit and the roads quality assurance supplementary audit, and the audit reports list (a lead to the full PDFs). Budget: the 2026 adopted budget book and the 2025 budget and financing plan. City pages: road and sidewalk maintenance, and two freeze-thaw repair releases. Comparative: the 2021 MBNCanada annual performance report, in a copy published by the City of Windsor.

Thin spots. The full roads audit PDFs did not turn up in search, only the city's releases. The 2022 asset management plan appears twice (2022-09 and 2022-12 uploads); only the later one is listed. No dashboard or open data view of pothole service requests turned up, and none was listed. The second audit's release and the freeze-thaw releases carry no year in their addresses; Extract must read the date from the page.

Open after this run: the pavement index, scale and survey year; whether the audit reports give repair times against the Minimum Maintenance Standards; whether a newer (2024 or 2025) roads asset management plan exists.

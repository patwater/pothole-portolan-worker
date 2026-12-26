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

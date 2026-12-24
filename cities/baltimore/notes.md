# Baltimore: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Baltimore is one of them.

## Data regime (appears to be)

A US open data regime. Baltimore appears to publish 311 customer service requests, potholes among them, on Open Baltimore, and may report a pothole repair target in its performance reporting. If that holds, Baltimore tests a city where a repair-time promise can be checked against its own request data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 requests with a pothole type | `reported_demand` |
| Repair performance | Close dates and any published repair target | `response_time` |
| Condition | Any pavement condition survey | `measured_condition` |
| Spending | Street resurfacing in the budget | `spending` |

## Things to watch for in later behaviors

- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the city state a pothole repair target, and in which document?
2. Is any pavement condition survey public?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

9 sources listed, found by web search only; no page was opened. Baltimore exposes its 311 requests as a live ArcGIS layer and older pothole extracts and a repair metric through the federal catalog. The Comptroller has audited the transportation department's performance at least twice, and Repave Baltimore describes the paving plan. Open after this run: whether the paving plan publishes a condition index, and the pothole request type's name in the live layer.

## Extract result (2026-12-24)

Two claims written, both provisional and `policy`, by `scripts/extract_baltimore.py`. Baltimore's archive is thin.

- **Build Better Bmore Spring Service Sprint story map** (April 13, 2023). Its text sits in the page's embedded JSON, which the visible HTML does not show; the script reads the JSON text nodes. Two 90-day targets: repair 9,000 potholes and resurface 9 lane miles (the overview says miles of road, the resurfacing section lane miles). The map names the two pothole request types in Open Baltimore, TRM-Potholes (resident reports) and TRM-Pickup Pothole (found by the department), but gives no totals.
- **Misfiled:** `bal-311-potholes-historical` and `bal-perf-metrics-pothole` are catalog.data.gov records of City of Chicago datasets (Chicago's historical pothole requests and CDOT's pothole repair metric), not Baltimore's. Nothing taken; the script stops if either stops naming Chicago.
- **No figures:** the two Repave Baltimore pages (how DOT plans paving, what residents can expect).
- **Journalism, lead only:** the Baltimore Banner story on Repave Baltimore (about 91 lane miles planned for 2026, about 134,000 potholes filled in 2025 and about 31,000 so far in 2026, a 2026 sprint aiming at 25,000 potholes, and a pavement condition index more than ten years old that DOT said it would update and publish in the fall; it also cites TRIP's share of major roads in poor condition and an estimate of lost state Highway User Revenues).
- **Unavailable at fetch:** the live 311 ArcGIS layer and both Comptroller performance audits of DOT (robots.txt HTTP 403).

**Sources wished for:** Baltimore's own Open Baltimore 311 dataset or an aggregate query on it (yearly TRM-Potholes counts and days to close); the updated pavement condition index the Banner says DOT promised; DOT's budget or Repave Baltimore progress figures (lane miles resurfaced by year, potholes filled by year); the Comptroller's 2020 and FY16-17 DOT performance audits; any sprint results report.

## Assess result (2026-12-24)

`scripts/assess_baltimore.py` re-derived both claims by a second path: it parses the story map's `__NEXT_DATA__` script as JSON, walks the tree for text members and reads each target from its own node. Both re-derive; both are kept provisional, because they are targets with no archived result, and the overview and the resurfacing section word the resurfacing unit differently.

## Draft result (2026-12-24)

`dossier.md` written from both claims. It says plainly that the dossier carries only the 2023 sprint's targets, explains that two catalog records in the source list are Chicago's and were not used, and lists the gaps: request counts and repair times, any condition index, the Comptroller audits, paving output and spending, and sprint results.

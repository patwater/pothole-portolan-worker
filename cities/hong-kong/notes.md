# Hong Kong: working notes

Behavior: Scout, 2026-12-26. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-26 for a dozen more cities; Hong Kong is one of them.

## Data regime (appears to be)

A performance-pledge regime under a single territory-wide highway authority. The Highways Department appears to maintain the public road network across Hong Kong and to publish performance pledges, possibly including a target time for repairing potholes after they are reported, with results reported each year in its annual report or the government's Controlling Officer's Report in the budget estimates. Complaints appear to reach the department through a government hotline (1823) rather than a city 311 system. The Audit Commission may have reviewed road maintenance in a value-for-money report. If that holds, Hong Kong tests a regime where performance targets and audit, not open request data or a published condition index, carry the record.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Response | A pledge on time to repair potholes, with the share met | `response_time` |
| Output | Potholes repaired or road area resurfaced per year | `program_output` |
| Demand | Complaints or reports about road defects, via 1823 or the department | `reported_demand` |
| Spending | Road maintenance expenditure in the budget estimates | `spending` |
| Oversight | An Audit Commission report on road maintenance | `policy`, `backlog` |
| Condition | Possibly a road condition or riding quality survey | `measured_condition` |

## Things to watch for in later behaviors

- **Pledge results are not condition.** A share of potholes repaired on time measures the department's response, not the pavement. Keep it `response_time`.
- **Demand is not condition.** Any count of complaints or reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Fiscal year.** Hong Kong's financial year appears to run April to March; record the period exactly as the source gives it.
- **Index.** Do not assume a PCI. If a riding quality or condition measure turns up, record its name, scale, survey year, share of the network surveyed and method, and never convert without a cited crosswalk.
- **Language.** Sources may exist in English and Chinese. Prefer the English text, and note where a figure appears only in Chinese.
- **Record-level data.** Rule 7 applies to any complaint data: aggregates only.
- **Identifiers.** Any report or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the Highways Department publish a pothole repair pledge, and the share achieved?
2. Has the Audit Commission reported on road maintenance, and when?
3. Does any public source give a condition measure for the road network?

## Scout result (2026-12-26)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-26)

11 sources listed, found by web search only; no page was opened. The regime looks like the scouted one: the Highways Department's performance pledge, two department fact sheets on road and high-speed road maintenance, the 2025-26 Head 60 estimates (Controlling Officer's Report), a March 2024 Legislative Council reply on road surface repairs, a May 2025 transport panel paper, one of the department's replies to LegCo budget questions, two Audit Commission chapters and the Commission's index of Highways Department chapters, and one press report giving a 2023 count of road defect reports as a lead.

Open after this run: the subjects of Audit Report No. 86 Chapter 2 and No. 57 Chapter 5 (the index page should confirm them); whether the pledge gives the share of potholes repaired on time; whether the high-speed road fact sheet or the panel paper describes any condition survey and its index. Most sources are on hyd.gov.hk, aud.gov.hk, info.gov.hk, legco.gov.hk and budget.gov.hk; none is known to block bots. Several sources may have Chinese versions; only English addresses were listed.

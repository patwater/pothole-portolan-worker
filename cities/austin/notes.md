# Austin: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Austin is one of them.

## Data regime (appears to be)

A Socrata-portal regime. The city appears to publish 311 requests, a street segment condition dataset with a pavement condition rating, and a Public Works street preventive maintenance programme with goals for the share of lane miles in good or satisfactory condition. If that holds, Austin tests a city that may publish both segment condition and a network target on the same portal.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | Street segment condition ratings, possibly with a network share in good or satisfactory condition | `measured_condition` |
| Demand | Austin 311 requests with a pothole type | `reported_demand` |
| Repair output | Lane miles maintained under the preventive maintenance programme | `program_output` |
| Spending | Mobility bond and street maintenance budgets | `spending` |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Segment data.** Any network figure must say how segments were weighted.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. What is the condition rating's scale and survey year?
2. Does the 311 data carry close dates?
3. How is the network target defined?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Nine sources listed, found by web search only; no page was opened. Condition is unusually well covered in open data: a street segment condition dataset aggregated by the city's strategic measure, the M.E.8 measure of lane miles in fair to excellent condition in two forms, a draft dataset of street conditions by council district, and an ArcGIS layer of street condition scores. Demand has a 311 dataset for Transportation and Public Works. The preventative maintenance page and a council document are policy leads.

Open after this run: the rating scale and survey cycle behind the M.E.8 measure; whether the council district dataset is still a draft; the subject of council document 465119.

## Extract result (2026-12-13)

Five claims, all from Austin Transportation and Public Works' Right of Way Asset Management Plan (RAMP) presentation of 6 January 2026 (council document 465119), with the 80 per cent goal also read from the street maintenance program page. Script: `scripts/extract_austin.py`.

- **Condition, FY25.** Lane miles by letter grade (A excellent to F failed), the share graded satisfactory (A to C) against the goal, and satisfactory shares by functional class (arterial, collector, residential). The grade table was recomputed and gives the stated satisfactory share.
- **Goal.** At least 80 per cent of streets in fair or better condition, on both the program page and the RAMP slide.
- **Plan, FY26.** Lane miles of street maintenance planned by treatment; the four treatments sum to the stated total.

Not written:

- **Survey method and coverage.** The RAMP slides do not describe the survey. The open data description of the aggregated condition table says a contract vendor surveys a third to a half of the city each year and that each year's value aggregates three survey years; the claims carry that as the method, and the share of the network surveyed is recorded as not stated. The graded lane miles (7,952) fall a little short of the network total on the same deck (7,979).
- **Unit costs per lane mile by treatment.** Unit costs, not spending, so no spending claim.
- **The signals slide's 68.8 per cent** is a work-order proxy for signal health, not streets, and is not used.
- **311 and repair times.** The TPW 311 catalog entry and the M-E-8 entries answered 404, and the segment layer was refused by robots.txt.

Follow-up for Monitor: the aggregated condition tables on data.austintexas.gov (Socrata ids `hik3-m8t2`, FY2018 onward, and `un9d-25i8`, FY2018 to FY2019 by council district, marked draft) are small aggregate tables that would give a condition series; neither has been listed as a source yet.

## Assess result (2026-12-13)

Script: `scripts/assess_austin.py`. Four claims supported and one kept provisional. The second path reads the RAMP deck as raw lines, where each grade's lane miles stand on their own line, and recomputes the satisfactory share from them (70.2, matching the slide). The treatments are summed to the planned total. The arterial share stays provisional because the slide does not say whether the class shares are of lane miles or of segments.

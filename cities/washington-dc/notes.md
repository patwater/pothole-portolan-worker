# Washington, DC: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Washington, DC is one of them.

## Data regime (appears to be)

A district open data regime. The District appears to publish 311 city service requests with a pothole type and a service-level target, and the District Department of Transportation appears to publish a pavement condition index by street segment. If that holds, Washington, DC tests a regime with a stated repair service level against which close times can be checked.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | DC 311 requests with a pothole type | `reported_demand` |
| Repair performance | Share of pothole requests closed within the service-level agreement | `response_time` |
| Condition | Pavement condition index by segment from DDOT | `measured_condition` |
| Spending and audit | Paving budgets and Office of the DC Auditor or Inspector General reports | spending or depends on content |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. What is the pothole service-level target and how is it measured?
2. What is DDOT's index, scale and survey year?
3. Has any auditor reviewed paving or pothole repair?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Eight sources listed, found by web search only; no page was opened. Both strands have yearly open datasets. Demand has the 311 City Service Requests datasets published by year, 2025 and 2026 found here. Condition has DDOT's Pavement Condition Index datasets, including a 2022 edition and a feature service, plus a pavement map service. A PCI 2019 dataset came up in the same search and needs its publisher confirmed. DDOT's request repairs page sets out the pothole standard.

Open after this run: the PCI scale, survey year and network share in each edition; whether the 2019 dataset is DDOT's; whether 311 pothole requests carry resolution dates.

## Extract result (2026-12-24)

One claim, provisional, by `scripts/extract_washington_dc.py`: DDOT's request repairs page says recently restored or repaved streets are closed to excavation for five years, except in emergencies. The page also calls a pothole repair a quick, temporary repair made before milling and paving.

- **Wrong place: the two PCI catalog pages (`dc-pci`, `dc-pci-2022`) are Montgomery County, Maryland's datasets, not DDOT's.** They describe the county's 5,200 lane miles and a 0-100 PCI built from nineteen distresses. Nothing was taken from them for DC, and the script refuses to run if either page stops naming the county, so the mismatch cannot pass silently. The PCI 2019 page that Discover flagged for checking was a 404.
- **DDOT pavement map service (`dc-pavement-map-layers`).** A layer list only: PCI layers for fiscal years 2012, 2013 and 2014 and an IRI (International Roughness Index) layer for fiscal year 2014, with fields by ward, ANC, quadrant and lane. It holds no values, and its newest condition layer is FY2014. Mentioned in the dossier's prose as part of the data regime, with no figure.
- **311 (`dc-311-2026`).** The data.gov catalog entry for the 2026 dataset, published by the Office of Unified Communications: a description and download links, no counts. The 2025 entry was a 404 on catalog-beta.
- **Sources wished for, written into the dossier's "what could not be found":** DDOT's own PCI dataset on opendata.dc.gov (the archived catalog entries pointed to Montgomery County instead); the PavementConditionIndex feature service (three temporary network failures); aggregate statistics queries on that service and on the 311 ServiceRequests feature service (layer 21), grouped by service code and year, with no records; DDOT's Transportation Asset Management Plan and PaveDC plan (both linked in the DDOT site's navigation); DDOT's performance plan or KPI reports for pothole repair times; and DDOT's paving budget.

## Assess result (2026-12-24)

`scripts/assess_washington_dc.py` re-derived the one claim through html.parser, reading the moratorium heading and its description separately (both say five years): supported.

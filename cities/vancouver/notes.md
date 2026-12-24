# Vancouver: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for another dozen cities, prioritising cities with open data; Vancouver is one of them.

## Data regime (appears to be)

A Canadian open data regime. The City of Vancouver appears to publish 311 contact centre data on its open data portal, a pavement condition dataset or index for city streets, and street maintenance figures in its capital plan and annual reports. If that holds, Vancouver tests a Canadian city where 311 data may be published as aggregates rather than records.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | 311 contact centre data, possibly aggregated by service type | `reported_demand` |
| Condition | A pavement condition index for city streets | `measured_condition` |
| Spending | Street maintenance and rehabilitation in the capital plan | `spending` |
| Repair output | Potholes repaired per year | `program_output` |

## Things to watch for in later behaviors

- **Fiscal year.** Keep each source's fiscal year as it states it; do not restate to calendar years.
- **Currency.** Canadian dollars; no conversion without a cited rate.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Is 311 data published as records or aggregates?
2. What is the condition index and year?
3. Does the capital plan give a road backlog?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Seven sources listed, found by web search only; no page was opened. Open data covers both strands. Demand has the 3-1-1 service requests dataset, its 2009 to 2021 archive and a case volume dataset; condition has a pavement condition rating dataset on the same portal. Two city records releases came up in pavement and pothole searches and may hold internal figures; their subjects are unconfirmed.

Open after this run: the rating scale and survey year in the pavement condition dataset; whether 3-1-1 pothole cases carry close dates; the subjects of releases 2024-313 and 2023-464.

## Extract result (2026-12-13)

No claims. The three fetched portal pages are script-rendered shells: the archived HTML holds the dataset title and nothing else, so no field, scale or value can be read. The pavement dataset's title reads "Pavement condition rating 2020", which suggests a single survey year. The case volume dataset answered 404, and vancouver.ca (the data and maps page and both records releases) refused by robots.txt.

Listed for the next fetch: dataset metadata from the portal's Explore API for the pavement condition rating, the 3-1-1 service requests and the 2009 to 2021 archive (fields, description and record count, no records). Aggregate group_by queries follow once the field names are known. Stage set back to discovered.

## Extract result, second pass (2026-12-24)

One claim, provisional, by `scripts/extract_vancouver.py`. The first pass read only the pages' visible text, which is empty; each archived portal page also carries a schema.org Dataset record (JSON-LD) in its head with the dataset's full description, and this pass reads that, after checking the record's creator is the City of Vancouver.

- **Pavement condition rating 2020.** Written: the city's stated survey cycle, every 3 to 4 years (policy, low end of the range). Used in prose and checked by the script: data collected in 2020 by an external contractor with a semi-automated process; PCI under ASTM D6433 from surface and structural distresses; one lane on local roads and one in each direction on arterials, averaged over the segment and extrapolated to the network; the Major Road Network left out because TransLink surveys it (a separate "Pavement Condition Rating - Major Road Network" dataset exists, not listed); five rating classes from Very Good to Very Poor, defined in words only, with no PCI cut-offs.
- **3-1-1 service requests (2022 on) and 2009 to 2021.** Scope and system dates only: the case management system began on June 1, 2009 and was upgraded on August 17, 2022; some request types' addresses are withheld for privacy. No record counts in the archive.

The three catalog API reads listed on 2026-12-13 were refused under robots.txt on 2026-12-21, so no values exist; not sent back to discovered.

**Sources wished for:** the pavement condition rating's distribution by rating class and its mean PCI, length-weighted; the Major Road Network rating dataset; 3-1-1 pothole call types counted by year and their close times; the city's capital plan and budget lines for street rehabilitation and pothole repair; the two records releases on vancouver.ca (2024-313, 2023-464), refused under robots.txt; any City auditor report on street maintenance.

## Assess result (2026-12-24)

`scripts/assess_vancouver.py` re-derived the one claim from the page's og:description meta tag, a separate copy of the description from the JSON-LD record Extract read: it matches and stays provisional (a stated range, low end, with 2020 the only survey year named).

## Draft result (2026-12-24)

`dossier.md` written from the one claim. The survey method and its limits are described in words from the dataset records; no measured condition is reported. Demand, repair and spending say plainly that nothing could be read.

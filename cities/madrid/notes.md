# Madrid: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Madrid is one of them.

## Data regime (appears to be)

A Spanish open data regime. Madrid appears to publish notices from its Avisos Madrid system, with a category for paving, on its open data portal, and may report pavement condition through its paving plans. Sources will be in Spanish. If that holds, Madrid tests a second Spanish city with a different complaints system.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Avisos Madrid notices with a paving category | `reported_demand` |
| Condition | Any pavement condition survey behind the paving plans | `measured_condition` |
| Repair output | Streets or square metres repaved under the paving plans | `program_output` |
| Spending | Paving plans in the city budget | `spending` |

## Things to watch for in later behaviors

- **Currency.** Spending will be in euros; a euro spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Categories.** A paving category is broader than potholes; record the category as the data names it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does Avisos Madrid separate potholes from other pavement defects?
2. Is there a condition survey behind the paving plans?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

6 sources listed, found by web search only; no page was opened. Madrid publishes its citizen reports (Avisa Madrid) as yearly open data files with field documentation and a category guide, and the transparency portal has an older two-year summary. No pavement condition report turned up. Open after this run: the pavement category codes and whether the city publishes a condition index.

## Extract result (2026-12-24)

Seven claims written, all provisional, by `scripts/extract_madrid.py`. Sources are in Spanish; numbers use a dot for thousands.

- **Transparency portal summary, Datos de avisos 2016-2017 (April 2018).** All citizen reports received: 517,344 in 2017 and 546,052 in 2016 (the twelve months add to each total, and the 2017 district table agrees). Table 4 splits 2017 by section and anomaly by month; its pavements row (PAVIMENTOS) has no annual total, so the 2017 figure, 33,777, is the sum of its twelve months, 6.5 percent of all reports. February was the busiest month (3,945) and August the quietest (1,864). The section table's monthly totals match table 1. All of these are reported demand, not condition, and the pavements section is not defined in any archived source.
- **datos.gob.es record of the Avisos ciudadanos dataset.** Yearly files for 13 years, 2014 to 2026, in 47 downloads; coverage 2014-01-01 to 2026-12-18, updated daily. The files moved from the AVISA2 system to the Avisos Madrid application (SIC) in 2018. No counts.
- **Madrid open data page for the 2023 file of processed reports.** The data dictionary lists 27 fields per report, including two category levels, received and resolved dates and times, street name and number and coordinates. Record-level, so only aggregates may ever be taken. The file itself (85.0 MB CSV) was not archived.
- **Not found in the archive:** any pavement condition survey or index, any paving budget (a euro spending figure would be held back by extract_common.run under proposal 2026-12-13-001 in any case), any repair output, and any pothole-specific category. The field documentation (HTTP 404), the June 2024 category guide (robots.txt 403) and the conference presentation on infrastructure technology (HTTP 404) were unavailable.

**Sources wished for, for a later Discover:** an aggregate of the yearly SIC files by CATEGORIA_NIVEL1 and NIVEL2 (computed from the CSV, aggregates only), giving recent pavement report counts and resolution times; the city's paving plan (Plan de asfaltado / operación asfalto) figures for square metres resurfaced and budget; any municipal pavement inventory or condition index; the current category guide.

## Assess result (2026-12-24)

`scripts/assess_madrid.py` re-derived all 7 claims by a second path (the summary PDF's `pdftotext -raw` lines, each table row one line, figures re-added; the two portal pages through html.parser): 4 supported, 3 kept provisional, none speculative. The yearly-file count from the datos.gob.es record matches the year headings on Madrid's own portal page (2014 to 2026). The section table's grand total (517,344) equals table 1's 2017 total, so the pavements share is taken over the same base. Kept provisional: the three pavements figures, because the PAVIMENTOS section is not defined in any archived source and the annual figure is a sum the source does not print.

## Draft result (2026-12-24)

`dossier.md` written from all 7 claims (4 supported, 3 provisional). The dossier says plainly that no condition survey, spending, repair output or response time was found, and that the only pavement report count is from 2017. The two personal-data warnings are the publisher's office contact email in the PDF footer and on the national catalog page; neither is a resident's data, and neither is reproduced in the dossier.

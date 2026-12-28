---
slug: medellin
city: Medellín
version: 1
drafted: 2026-12-28
ledger: claims.yaml
---
# Medellín: potholes and pavement condition

## Summary

Medellín reports the state of its roads as a single score in its development plan, not as a published pavement survey. The planning department's follow-ups of the 2024-2027 indicative plan give a road network state score, computed from road roughness on a scale of 0 to 10, of {{claim:med-road-state-score-2023}} at the plan's baseline and {{claim:med-road-state-score-oct-2026}} at the end of October 2026, against a target of {{claim:med-road-state-score-target-2027}} for 2027. The same follow-ups report kilometres of road maintained each year, and the city's press room reports running counts of potholes filled.

The score is the city's own index, and the follow-ups say it rises as maintenance works are recorded, so it is not a fresh survey each year. A city news item from December 2025 says the road inventory and diagnosis had not been updated in the field since 2014. Resident reports appear only as one rounded count from 2022. Peso amounts for road contracts were found but are held back in this version.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Medellín's regime is a development-plan regime with press-room reporting. The Secretaría de Infraestructura Física maintains the road network ("malla vial") and keeps a road management system, SGVial, that holds a segmented record of every road in the district. The Departamento Administrativo de Planeación publishes follow-ups of the indicative plan, which set a baseline, a four-year target and yearly targets for each indicator and report results against them. Three road indicators matter here: the road network state score, kilometres of urban road maintained, and kilometres of rural road intervened. The plan's road indicators are cumulative, so each follow-up reports running totals from January 2024.

Pothole counts and contract amounts appear only in news items on the city's portal, medellin.gov.co, under two administrations: the 2020-2023 term and the term that began in 2024. Residents report road damage through a city app, named HuecosMed in a 2021 item and ReportesMed in a 2022 item. No dataset of those reports was found.

## What the pavement survey measures

The road network state score ("Estado de la malla vial") is indicator 4.1.3 of the indicative plan. The October 2026 follow-up says it runs from 0 to 10 and is computed in SGVial from the International Roughness Index of the urban and rural road network with flexible pavement, by the kilometres of road in excellent, good, acceptable or bad state. Roads in concrete, pavers or without pavement are not in it. It is a measure of ride roughness, not a Pavement Condition Index, and it is not compared here with any other city's index.

| Point in time | Road network state score |
|---|---|
| Plan baseline, end of 2023 | {{claim:med-road-state-score-2023}} |
| End of 2024 | {{claim:med-road-state-score-2024}} |
| End of 2025 | {{claim:med-road-state-score-2025}} |
| 31 October 2026 | {{claim:med-road-state-score-oct-2026}} |
| Plan target for 2027 | {{claim:med-road-state-score-target-2027}} |

Both follow-ups say the record is updated as interventions are loaded into the system, and the October 2026 follow-up says the score tends to rise as maintenance and improvement works are carried out. A rise in the score can therefore reflect recorded works rather than a new measurement of roughness, and neither follow-up says when roughness was last measured in the field or what share of the network that covered. The December 2025 follow-up gives the shortfall against that year's target as a matter of updating the software. A city news item from December 2025 says the city had contracted an update of the road inventory and diagnosis, the first since 2014, to survey the structure and surface of its roads over five months. Its results were not among the sources fetched.

The only other condition figure is a sentence in a February 2021 city news item, which says {{claim:med-fair-or-bad-share-2020}} of the road network was in fair or bad state ("regular y mal estado") when the previous administration took office in 2020. It names no index, survey date or method, and it does not say whether the share is by length or by area, so it cannot be set beside the score.

## What residents reported

A city news item from December 2022 says the city had received about {{claim:med-reportesmed-requests-2020-2022}} through the ReportesMed app in the first three years of the 2020-2023 term. The Secretary of Physical Infrastructure is quoted as saying that many of these reports were duplicates of the same pothole, and that some turned out to be damage to utility networks that was passed to the companies responsible. This count measures how much residents report, which depends on how many people use the app and how much they trust it. It does not measure the state of the roads.

The February 2021 item quotes the then secretary as saying the city's single information registry held reports of {{claim:med-pothole-registry-feb-2021}}. That is a count of reported potholes waiting on record, shaped by the same reporting habits, and not a survey of the network.

## Spending and repair performance

The plan follow-ups count kilometres of road on which the city recorded work. They do not say whether a kilometre is of road or of lane, or how much of the work was resurfacing rather than patching. These are counts of work, not measures of the network's state.

| Indicator | 2024 | 2025 | January 2024 to October 2026 |
|---|---|---|---|
| Urban road maintained | {{claim:med-urban-road-maintained-2024}} | {{claim:med-urban-road-maintained-2025}} | {{claim:med-urban-road-maintained-to-oct-2026}} |
| Rural road intervened | {{claim:med-rural-road-intervened-2024}} | {{claim:med-rural-road-intervened-2025}} | {{claim:med-rural-road-intervened-to-oct-2026}} |

The 2025 figures are the difference between two running totals, and each matches the kilometres stated in that year's observations.

Pothole counts come only from the press room and are mostly rounded lower bounds. Under the current administration, the city reported {{claim:med-potholes-2024-to-jul}} intervened in 2024 by late July of that year, {{claim:med-potholes-admin-to-sep-2025}} filled by early September 2025, and {{claim:med-potholes-admin-to-oct-2026}} intervened by late October 2026. Under the previous administration, it reported {{claim:med-potholes-2020}} intervened in 2020 and {{claim:med-potholes-2020-2022}} patched from 2020 to the close of 2022. The two series come from different administrations and are not one continuous record, and none of them says whether a repair was temporary or permanent.

No repair time target and no measured repair time were found.

## What could not be found

- **Spending.** News items give peso amounts for road maintenance contracts in 2020, 2021, 2023 and 2025, for road maintenance in the 2024-2027 development plan and for the 2025 diagnosis contract. They are recorded in the working notes but held back from this version, because the ledger's unit check does not yet accept Colombian pesos. No budget execution report for road maintenance was archived.
- **A field condition survey.** No published survey with condition bands, coverage or a survey date was found. The 2025 diagnosis contract should produce one; its results were not among the sources fetched.
- **The score's makeup.** The follow-ups do not give the kilometres in each roughness band behind the score, the band limits, or the date roughness was last measured.
- **Request counts by year.** Only one rounded count of app reports, from 2022, was found. No dataset of ReportesMed or HuecosMed reports was archived. Such counts would not measure the roads in any case.
- **Repair times.** No target or measured time from report to repair was found.
- **An audit.** No report of the Contraloría General de Medellín on road maintenance was found in the searches made.

## Sources

## Version history

Version 1: first draft, queued for review.

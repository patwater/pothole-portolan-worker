---
slug: bogota
city: Bogotá
version: 1
drafted: 2026-12-13
ledger: claims.yaml
---
# Bogotá: potholes and pavement condition

## Summary

Bogotá rates almost its whole road network on an engineering index and publishes the result twice a year. At the end of June 2025, the city's urban development institute (Instituto de Desarrollo Urbano, IDU) rated {{claim:bog-idu-network-good-2025-i}} of its rated lane area in good condition and {{claim:bog-idu-network-poor-or-worse-2025-i}} poor or worse, an improvement on the {{claim:bog-idu-network-poor-or-worse-2021-i}} rated poor or worse four years earlier. Local streets are in much worse shape than arterial roads: {{claim:bog-idu-local-failed-2025-i}} of local street area was rated failed, against {{claim:bog-idu-arterial-failed-2025-i}} of arterial area.

Pothole repair on local and intermediate streets falls to a separate road maintenance unit, which reports filling {{claim:bog-umv-potholes-filled-2025}} in 2025. Those counts come from city press items rather than a published dataset, and the item that gives them does not add up to its own stated total. Resident demand is the thinnest strand, with one rounded figure and no yearly series.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats, and what the sources do not say is listed near the end.

## Data regime

Bogotá's regime is a published survey with press-release reporting on repairs. IDU keeps the inventory of the road network ("malla vial") and its condition, and publishes both as a technical bulletin or infographic for each half-year. It measures the network in km-carril, an area unit equal to one kilometre of a lane three and a half metres wide, so every share below is a share of lane area rather than of length.

Repair work is split between bodies. The Unidad Administrativa Especial de Rehabilitación y Mantenimiento Vial (UMV) fills potholes on local and intermediate streets, IDU maintains arterial roads, and local mayoralties contract their own works. UMV's results appear as news items on the city's portal, bogota.gov.co, not as data. Residents report road damage through the district's complaints and requests system ("Bogotá te escucha", or SDQS) or to UMV directly. The archived SDQS page is a reporting form, and the front page of the district's open data portal shows no pothole dataset, so no request counts by year were found.

## What the pavement survey measures

IDU rates paved roads with the Pavement Condition Index under ASTM D6433 (and ASTM E2840 for pavers), and unsurfaced rural roads with the Unsurfaced Road Condition Index from a US Army technical manual. Both run from zero for failed pavement to a hundred for pavement in good condition, and IDU sorts them into seven classes: good, satisfactory, fair, poor, very poor, serious and failed. Each carriageway is rated from a field survey taken in the period if there is one, otherwise from reports of maintenance works done on it, and otherwise from IDU's deterioration models. So part of every network figure is estimated rather than observed.

| Measure, share of rated lane area | June 2021 | June 2025 |
|---|---|---|
| Good | {{claim:bog-idu-network-good-2021-i}} | {{claim:bog-idu-network-good-2025-i}} |
| Poor, very poor, serious or failed | {{claim:bog-idu-network-poor-or-worse-2021-i}} | {{claim:bog-idu-network-poor-or-worse-2025-i}} |
| Failed | {{claim:bog-idu-network-failed-2021-i}} | {{claim:bog-idu-network-failed-2025-i}} |

The 2021 bulletin says that about three fifths of the rated area was surveyed in the field that half-year, covering all trunk, arterial and intermediate roads but only a small share of local streets; the rest was rated from works reports or models. The 2025 infographic does not say how much was surveyed in the field. In 2025 IDU also moved to the road categories of the city's new land-use plan, so the network totals compare across the two years while figures by road type do not. The grouping of the four lowest classes as "poor or worse" is this dossier's, not IDU's. In June 2025, {{claim:bog-idu-network-poor-2025-i}} of the network sat in the poor class alone.

By road type in June 2025, {{claim:bog-idu-arterial-good-2025-i}} of arterial lane area was rated good, against {{claim:bog-idu-local-good-2025-i}} of local street area. The failed shares were {{claim:bog-idu-arterial-failed-2025-i}} and {{claim:bog-idu-local-failed-2025-i}} respectively.

## What residents reported

The only figure found for resident demand is UMV's statement that it received about {{claim:bog-umv-petitions-2025-26}} about the road network "between 2025 and 2026", in a news item marking its director's first year. The figure is rounded, its dates are not given, and it covers every road-network matter rather than potholes alone. Like any count of requests, it measures how much residents report, which depends on how readily people use the channels, how much they trust them, and who lives where. It does not measure road condition, and it must not be used to compare Bogotá with other cities.

## Spending and repair performance

Counts of potholes filled measure crew work, not the pavement and not resident demand. A city news item from March 2026 gives UMV's counts as {{claim:bog-umv-potholes-filled-2024}} in 2024, {{claim:bog-umv-potholes-filled-2025}} in 2025, and {{claim:bog-umv-potholes-filled-2026}} in 2026 up to mid-March. The same item's text states a total for the period that is about eleven thousand higher than the three figures add up to, and its headline gives a third, rounded number, so these counts stay provisional. They cover UMV's work only, not IDU's work on arterial roads or the local mayoralties' contracts, and they do not say whether a repair was temporary or permanent.

Another city news item says UMV intervened {{claim:bog-umv-area-intervened-2025}} of road surface in 2025 up to the end of November, without saying what an intervention covers.

An earlier campaign, "Por una Bogotá sin huecos", launched in March 2017 with a target of repairing {{claim:bog-sin-huecos-target-2017}} by the end of that year. The district Comptroller's 2018 performance audit of the campaign says the target was met, though it gives no count of its own. The audit's findings concern how contracts were carried out, not road condition.

No spending figure is given here. The audit's peso amounts are for individual contracts, and no budget or investment report for road maintenance was archived.

## What could not be found

- **Request counts by year.** No open dataset of SDQS requests with a road damage or pothole category was found. The archived SDQS page is a reporting form and the open data portal's front page lists no such dataset.
- **Road maintenance spending.** No district budget or investment report separating road maintenance from other works was archived, and procurement records in SECOP are contract-level, so they were not used.
- **The Comptroller's 2025 report on the road network.** Both addresses tried for it returned errors, and IDU's methodology sheet for its road statistics was also unavailable.
- **Later condition figures.** Only the 2021-I bulletin and the 2025-I infographic were archived. Later half-yearly infographics, which would extend the series, were not found in this round.
- **The pothole count conflict.** No source reconciles UMV's yearly counts with the total stated beside them.

## Sources

## Version history

Version 1: first draft, queued for review.

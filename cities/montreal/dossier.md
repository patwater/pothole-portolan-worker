---
slug: montreal
city: Montreal
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Montreal: potholes and pavement condition

## Summary

Montreal publishes more pothole and pavement data than most cities, as open datasets of pavement condition surveys, of mechanised pothole filling and of 311 requests, but none of the files themselves could be read for this dossier, because the servers that hold them refused this project's fetcher under their robots.txt rules. What remains are the city's own statements about its programs. It puts its yearly pothole repairs at {{claim:mtl-potholes-repaired-arterial-yearly}}, on the arterial network alone, and its condition dataset lists {{claim:mtl-pavement-survey-campaigns-2010-2024}} carried out by instrumented vehicles. No condition score, request count for potholes or spending figure could be archived, and a request count would not measure the pavement in any case.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. The sources are in French; the methods are given in English.

## Data regime

Montreal's regime is an open data portal. The city publishes its datasets on its own portal and mirrors them on Données Québec, the provincial portal, which is where the catalog pages used here were archived. Three datasets matter: the pavement condition indicators from periodic survey campaigns, the GPS log of potholes filled by the central road service's mechanised vehicles, and the 311 requests from 2014 to date. Their catalog pages describe each dataset in detail, but the data files on the city's portal and the provincial portal's data interface both refused this fetcher under robots.txt, so no values could be read. Responsibility is split: the central road infrastructure service runs the mechanised filling, concentrated on the arterial network, while the boroughs manage citizen requests and carry out repairs of their own, each with its own procedures. Request counts from the 311 data would not measure the state of the pavement in any case.

## What the pavement survey measures

Montreal measures pavement condition with survey campaigns by multifunction vehicles, and its condition dataset lists {{claim:mtl-pavement-survey-campaigns-2010-2024}}: the complete network in 2010 and in 2015; the arterial network in 2018 and 2020 and again in 2024; and the local network in 2022. The city follows the provincial municipal affairs ministry's reading of condition. The main indicator is the Pavement Condition Index (PCI), computed from surface distress under the ASTM D6433 standard; the ride indicator, the International Roughness Index (IRI) under ASTM E1926, is optional. The data dictionary gives each surveyed street segment a PCI value, an interpretation of that value that depends on the road's place in the hierarchy, an IRI value and its interpretation, the segment's length and the survey date.

No index value could be read. The share of the network in each condition class, the mean PCI, the cut-offs between classes and the share of the network covered by each campaign are all in the survey files, which were refused, so this dossier reports no measured condition for Montreal. A 2020 to 2022 condition map in PDF is listed on the catalog page and was not archived.

## What residents reported

No count of pothole requests could be read. The 311 dataset holds requests from 2014 to date, but its files were refused. Its description gives one figure for scale, across every type of request: from an annual average of one million calls, the city creates {{claim:mtl-311-requests-created-yearly-all-types}}, the rest being general questions answered on the spot. It names no year for that average, and it does not single out potholes. The description warns that boroughs record and process requests differently, use categories of their own, and set their own target times, so request counts are not uniform across the city. Counts of requests measure how much residents ask for, which depends on how readily people call, how much they trust the service and who lives where. They do not measure road condition, and they must not be used to compare Montreal with other cities.

## Spending and repair performance

The city's road maintenance page puts the number of potholes it repairs each year at {{claim:mtl-potholes-repaired-arterial-yearly}}. That is a range with no year attached, and it covers only the arterial network; the boroughs' own repairs are not in it. Holes are cleaned, filled with asphalt mix and compacted. In winter the city uses cold asphalt for urgent but temporary repairs, and hot mix from spring onward.

Since December 2016 the central road infrastructure service has filled potholes with all-in-one mechanised vehicles that log a GPS point at each filling, working first on the arterial network. The published records leave out manual repairs and the boroughs' work, and the raw rows hold duplicates, because a vehicle can fill several nearby holes without moving; a corrected summary table exists but was not archived.

For preventive maintenance, the city seals cracks: those under a threshold of {{claim:mtl-crack-seal-width-threshold}} get an asphalt and rubber compound, and wider ones cold asphalt mix. Larger repairs are rehabilitation (milling the surface, repairing the base where needed and repaving) or full reconstruction when the water and sewer pipes beneath are badly worn or a major redesign is planned.

No spending, backlog or response time figure was found in the archived sources.

## What could not be found

- **Pavement condition values.** The 2024 arterial, 2022 local and earlier survey files, and the 2020 to 2022 condition map, were refused under robots.txt on the city's portal; schema reads of the same files through the provincial portal's data interface were refused the same way.
- **Pothole request counts.** The 311 files, from 2014 to date, were refused, so requests coded as potholes, and how fast boroughs close them, are unknown; such counts would not measure road condition.
- **Potholes filled by year.** The mechanised filling records for 2016 to 2025 and the corrected summary table (an XLSX) were refused.
- **Spending.** No budget or three-year capital program for road rehabilitation or pothole repair was archived.
- **Audit.** No report of the city's auditor general on road maintenance was archived.
- **Borough repairs.** No figure covers the boroughs' own repair work.

## Sources

## Version history

Version 1: first draft, queued for review.

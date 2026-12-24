---
slug: vancouver
city: Vancouver
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Vancouver: potholes and pavement condition

## Summary

Vancouver publishes a pavement condition rating for its streets and its 3-1-1 service requests as open data, but only the datasets' descriptions could be archived; the values themselves, and every city web page, were refused to this project's fetcher. The descriptions say how the pavement is measured: a Pavement Condition Index (PCI) survey carried out in 2020 by an outside contractor, on a cycle the city puts at {{claim:van-pavement-survey-cycle-years}}. This first version therefore reports how Vancouver measures its streets, not what the measurement found, and it has no request count, repair figure or spending figure. A request count would not measure the pavement in any case.

The number below carries a footnote with its source address, retrieval date, archived copy, method and caveats.

## Data regime

Vancouver's regime is an open data portal. The city's portal lists a pavement condition rating dataset for 2020 and a 3-1-1 service requests dataset from 2022 on, with an archive of requests from 2009 to 2021. The portal's pages are drawn by script, so the archived copies hold no visible text, but each carries a machine-readable description of its dataset, which is what this dossier draws on. The portal's data interface, which would give values and record counts, refused this fetcher under robots.txt, and so did the city's main website, vancouver.ca, including two records releases that came up in searches for pavement and potholes. A pre-aggregated 3-1-1 case volume dataset no longer answered at its address. Counts from the 3-1-1 data, once read, will not measure road condition.

## What the pavement survey measures

The pavement condition rating dataset describes a survey of 2020 that reports the overall pavement condition of the network as a PCI. The index considers both surface and structural distresses, and its distress ratings follow the ASTM D6433 standard. An external contractor hired by the city collected the data with a semi-automated process, from one lane on local roads and one lane in each direction on arterial roads; each segment's PCI is averaged over the segment, and the results are extrapolated to the whole network. The city says pavement condition data is collected on a cycle of {{claim:van-pavement-survey-cycle-years}}.

Segments are rated in five classes, defined in words: Very Good (fit for the future), Good (adequate, in the middle of its expected service life), Fair (requires attention), Poor (approaching the end of its service life) and Very Poor (unfit for sustained service). The description gives no PCI value at which one class ends and the next begins.

Two limits matter for anyone using the figures later. The survey leaves out the Major Road Network, which TransLink surveys and for which the portal points to a separate dataset, and because only one or two travel lanes were surveyed, a segment's rating may not represent its full width. No index value, mean PCI or share of the network in each class could be read, so this dossier reports no measured condition for Vancouver.

## What residents reported

No count of pothole requests could be read. The 3-1-1 datasets hold the requests that call for a city department to provide a service, from the start of the case management system in June 2009; the system was upgraded in August 2022 and requests since then are refreshed daily. Call types marked as obsolete have been replaced by others over the years, so a pothole series across that change would need care, and the addresses of some request types are withheld for privacy. Any count taken from these datasets will measure how much residents report, which depends on how readily people use 3-1-1, how much they trust it and who lives where. It will not measure road condition, and it must not be used to compare Vancouver with other cities.

## Spending and repair performance

No figure could be archived. No repair standard, count of potholes filled, response time, street rehabilitation budget or capital plan line was found among the archived sources.

## What could not be found

- **Pavement condition values.** The 2020 rating's values, its distribution by class and its record count were behind the portal's data interface, which refused under robots.txt. The Major Road Network rating dataset was not listed.
- **Pothole requests.** Request counts by call type and their close times, in both 3-1-1 datasets, were behind the same interface. The case volume dataset answered "not found".
- **City pages and releases.** The data and maps page and two records releases on vancouver.ca, whose subjects are unconfirmed, were refused under robots.txt.
- **Repair performance and spending.** No repair standard, count of potholes filled, budget or capital plan for street rehabilitation was archived.
- **Audit.** No audit of street maintenance was archived.

## Sources

## Version history

Version 1: first draft, queued for review.

---
slug: boston
city: Boston
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Boston: potholes and pavement condition

## Summary

Boston publishes its pavement survey as an open map layer rather than a report. The Public Works Department's pavement condition layer holds {{claim:bos-pci-layer-segments}} with a Pavement Condition Index (PCI) score, inspected between 2016 and 2024, and the segments inspected in its two largest survey years averaged {{claim:bos-pci-mean-inspected-2022}} in 2022 and {{claim:bos-pci-mean-inspected-2023}} in 2023. On the layer's second score, arterial streets average lower than residential ones.

For pothole repair, the city's stated target is {{claim:boston-pothole-repair-target}}. The results against that target, and any count of pothole reports, could not be retrieved for this version.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. The condition figures are computed from grouped statistics that the city's map server returns, not from a city report, so the methods are spelled out in each note.

## Data regime

Boston's regime is open data and open maps. The Public Works Department keeps a pavement condition layer on the city's map server, with a PCI score, an inspection year, a functional class and a length for each street segment, and the layer answers statistics queries, which is how the figures below were drawn without downloading any segment records. Residents report potholes through the city's 311 service, whose request records are published on the city's open data portal, and the Analytics Team's CityScore tracks on-time pothole repair against a target. The open data portal refused the request for the 311 dataset, and the CityScore page as archived shows the measure's name and target but no values. In 2023 the Analytics Team also piloted using data from Mercedes-Benz vehicles to spot potholes, and found that the vehicle data picked up potholes on larger, faster streets where 311 reports are rarer. Counts of 311 reports do not measure the pavement; only the survey layer does.

## What the pavement survey measures

The layer records a PCI for each segment. Its recorded values run from zero to about one hundred, and its map legend groups them at 100, 75, 50 and 25 or less. The layer does not say which PCI standard it follows, how the survey was done, or where the city draws the line between good, fair and poor. Each segment carries one inspection year, so the layer is a patchwork of surveys rather than a single citywide snapshot. All the means below are simple averages over segments, not weighted by length.

| Inspection year | Mean PCI of segments inspected that year |
|---|---|
| 2019 | {{claim:bos-pci-mean-inspected-2019}} |
| 2020 | {{claim:bos-pci-mean-inspected-2020}} |
| 2021 | {{claim:bos-pci-mean-inspected-2021}} |
| 2022 | {{claim:bos-pci-mean-inspected-2022}} |
| 2023 | {{claim:bos-pci-mean-inspected-2023}} |
| 2024 | {{claim:bos-pci-mean-inspected-2024}} |

The years cover very different parts of the network: by length, the 2022 and 2023 surveys together account for most of it, while 2019 and 2024 each cover only a few percent. Because each year surveyed different streets, the swings from year to year say as much about which streets were surveyed as about change over time, and the table should not be read as a trend.

By road class, the layer also carries a second score, TodaysPCI, which it does not define. It may be a current value projected from the inspected score, but that is not confirmed.

| Functional class | Mean TodaysPCI |
|---|---|
| Arterial | {{claim:bos-todays-pci-mean-arterial}} |
| Collector | {{claim:bos-todays-pci-mean-collector}} |
| Residential local | {{claim:bos-todays-pci-mean-residential-local}} |
| Residential dead end | {{claim:bos-todays-pci-mean-residential-dead-end}} |

Counting segments by their recorded PCI, {{claim:bos-pci-segments-25-or-less}} sit at 25 or less, the lowest band of the layer's legend, {{claim:bos-pci-segments-over-25-to-50}} sit above 25 and up to 50, and {{claim:bos-pci-segments-over-50-to-75}} sit above 50 and up to 75. The rest score above 75 or have no score; that band could not be counted completely because the query reached the map server's row limit. These are counts of segments of unequal length, so they are not shares of the network's length.

## What residents reported

No count of pothole reports was retrieved. Boston's 311 records are published on the city's open data portal, but the portal refused the request for this version. A count drawn from them would measure how much residents report, which depends on how readily people use 311 and who lives where; it would not measure the roads, and it must not be used to compare Boston with other cities.

## Spending and repair performance

CityScore measures how quickly the Public Works Department repairs potholes reported through 311, and the city's stated target is {{claim:boston-pothole-repair-target}}. The share actually achieved is not shown on the archived page, and the 311 records that would show it could not be retrieved. A closed 311 case is not always a repaired pothole, so any on-time figure would describe how cases are closed as much as how roads are fixed, and it would not measure the pavement itself.

No figure for paving spending, miles repaved or potholes filled was found.

## What could not be found

- **Pothole reports and repair times.** The 311 service requests dataset on the city's open data portal answered with a refusal (HTTP 403), as did the Boston Globe pothole tracker built on it. Such counts would not measure the pavement in any case.
- **On-time repair results.** CityScore names the pothole on-time measure and its target, but the archived page carries no values for it.
- **The survey behind the PCI.** The layer does not state the PCI standard, the survey method or vendor, the unit of its length field, the meaning of TodaysPCI, or the city's thresholds for good, fair and poor.
- **A length-weighted picture.** The figures here are counts and simple means over segments. A share of network length in each PCI band, or a length-weighted mean, would need further queries; the band above 75 also needs a query that does not hit the row limit.
- **Spending and paving output.** No budget, spending, or miles-repaved figure for road paving was archived.
- **An audit.** No audit of pavement management or pothole repair was found.

## Sources

## Version history

Version 1: first draft, queued for review.

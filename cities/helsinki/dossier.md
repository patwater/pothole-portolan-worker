---
slug: helsinki
city: Helsinki
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Helsinki: potholes and pavement condition

## Summary

Helsinki measures the condition of its main street network and publishes the results as open data, but those measurements sit on the regional open data portal, which refused this project's fetcher, so this first version carries no pavement condition figure. What it does carry comes from the city's own pages and one of its reports: the shrinking list of streets never built to their approved plans, which stood at {{claim:hel-unbuilt-gravel-streets-2021}} and {{claim:hel-unbuilt-gravel-streets-km-2021}} in 2021; the volume of resident feedback and how fast the city answers it; and the city's aim for each resurfacing site.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. The main sources are in Finnish and English; methods are given in English. What the sources do not say is listed near the end.

## Data regime

Helsinki runs an open data regime in which the most useful sources were out of reach this round. The city lists a dataset of pavement condition measurements on its main street network, with a WFS interface, on the Helsinki Region Infoshare portal, alongside its Open311 feedback interface and the answers to its summer and winter maintenance surveys. The portal's robots.txt refused the fetcher, so none of them was archived. The city's own Open311 description, which was archived, says the interface lists service codes and returns published feedback, and that feedback appears there only after city staff have approved it for publication, so the interface holds a moderated subset of what residents send. The street resurfacing programme is announced each spring, and the city says it commissions street condition surveys every year to plan it.

## What the pavement survey measures

No measured condition figure was archived for Helsinki. The main street network's pavement measurements are published as open data but could not be fetched; see the list below.

One report shows how the city scores one part of its network. Its 2022 study of unbuilt gravel streets has inspectors score each street's surface for evenness, firmness and dustiness on a scale whose worst score is {{claim:hel-gravel-surface-condition-scale}}, following the Finnish Road Administration's 2008 guideline for gravel roads, with 1 meaning good. The report publishes only each street's combined priority score, which mixes surface condition with land use, traffic, drainage, upkeep needs and residents' wishes, so it gives no picture of how many gravel streets are in each condition band.

## What residents reported

Helsinki does not publish a count of pothole reports on the pages archived here. Its feedback statistics page says the city receives about {{claim:hel-feedback-per-year}} through its feedback service, on every city service, and that about {{claim:hel-feedback-urban-environment-share}} concern the Urban Environment Division, which looks after streets. The page names street maintenance, snow removal and badly parked vehicles as the commonest topics of that division's feedback but gives no figure for streets alone. These counts measure how much residents report, which depends on how readily people use the service, how much they trust it and who lives where. They do not measure road condition, and they must not be used to compare Helsinki with other cities. The series starts when the city introduced its current feedback service in April 2023.

## Spending and repair performance

The city aims to answer feedback within {{claim:hel-feedback-response-aim-days}}, and it reports an average response time of {{claim:hel-feedback-response-time-2025}} in 2025. That is the time taken to answer a resident, across all services, not the time taken to repair a street.

The 2026 resurfacing programme, on the main and collector street network from April to autumn, aims to finish the work at each site within about {{claim:hel-resurfacing-site-weeks-2026}}. The announcement gives no count of streets or kilometres to be resurfaced.

The clearest long-run figure is the backlog of unbuilt streets, mostly gravel tracks that the city took over from road maintenance associations in the 1970s and has never built to their approved plans. The city's first inventory in 1995 counted {{claim:hel-unbuilt-gravel-streets-1995}} with {{claim:hel-unbuilt-gravel-streets-km-1995}}. The 2007 update counted {{claim:hel-unbuilt-gravel-streets-2007}} and {{claim:hel-unbuilt-gravel-streets-km-2007}}. The 2021 inventory, outside the Östersundom area, which the report lists separately, counted {{claim:hel-unbuilt-gravel-streets-2021}} and {{claim:hel-unbuilt-gravel-streets-km-2021}}. The city had aimed to build all of them by 2025 and says that goal will not be met. A street leaves the list when it is built or removed by a plan change, and the report says some will be renovated as gravel streets rather than paved, by residents' wish or for the area's character. The report also gives construction cost estimates and the yearly funding the 2025 goal would have needed, but those are in euros and are held back from this version until the project's checks accept currencies other than the dollar.

## What could not be found

- **Pavement condition measurements.** The open dataset of condition measurements on the main street network, and its WFS interface, are on the Helsinki Region Infoshare portal, whose robots.txt answered with a refusal. Its index, scale, survey year and coverage are therefore unknown here.
- **Pothole report counts.** The Open311 dataset page on the same portal was refused, and the developer site could not be reached after three tries. No count of street or pothole feedback by service code was archived, and the feedback statistics page gives no count for streets.
- **Maintenance satisfaction surveys.** The survey answers dataset was refused by the same portal. They would in any case measure satisfaction, not pavement.
- **Street spending.** No street maintenance or resurfacing budget was archived. The gravel street report's euro cost estimates are held back, as above.
- **Resurfacing output.** No count of streets, square metres or kilometres resurfaced in any year was found in the archived announcement.
- **Pothole repair times.** No repair time or repair standard for potholes was found; the response figures above are for answering feedback.

## Sources

## Version history

Version 1: first draft, queued for review.

---
slug: melbourne
city: Melbourne
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Melbourne: potholes and pavement condition

## Summary

This first version of Melbourne's dossier describes the roads around the city more than the City of Melbourne's own streets. The council's road management plan and the statewide performance data that would give its own condition and request figures could not be archived, so every figure here comes from the Victorian Auditor-General's audits of the state's arterial roads (2017) and of councils' local roads (2021).

Those audits show the state's metropolitan arterial network ageing over the decade to 2015-16: in VicRoads' Metropolitan North West region the Auditor-General records a {{claim:vic-metro-nw-cracking-change-2006-2016}} in cracking and an {{claim:vic-metro-nw-roughness-change-2006-2016}} in roughness, both for the worse. Across all Victorian councils, an average of {{claim:vic-councils-sealed-above-intervention-2015-2020}} were past the point at which each council would act, from 2014-15 to 2019-20. No figure for the City of Melbourne alone, and no count of pothole requests, was found.

## Data regime

Melbourne's roads fall under two authorities. The state's road agency, VicRoads in the 2017 audit, manages the freeways and arterial roads, which it divides into five regional and two metropolitan areas, and local authorities such as the City of Melbourne manage the non-arterial roads, the council under a road management plan that sets inspection and repair standards. The council's plan and its page could not be fetched: both hosts refused this bot.

Victoria runs a statewide reporting framework. Every council must report a fixed set of performance measures each year, roads among them, and the state publishes the results; its catalogue entry, archived here, links a spreadsheet of the 2021-26 data, which was not archived and which the publisher asks users not to turn into simple league tables. The City of Melbourne also publishes a customer service requests dataset on its open data portal; the catalogue entry, archived here, says it holds only a subset of requests, drawn from one of several systems. Neither file was archived. The Victorian Auditor-General audits both tiers, and its two road audits are the sources of every figure below.

## What the pavement survey measures

**State arterial roads.** VicRoads surveys the whole of its network every two years with a contracted laser survey that measures roughness, rutting and cracking. The 2017 audit reports the change in each measure from 2005-06 to 2015-16 by VicRoads region, as a percentage; a positive change is a worsening. The audit does not state the base measure behind each percentage or how the regional figure is averaged, and it does not list which council areas each metropolitan region covers.

| VicRoads region, change 2005-06 to 2015-16 | Cracking | Roughness |
|---|---|---|
| Metropolitan North West | {{claim:vic-metro-nw-cracking-change-2006-2016}} | {{claim:vic-metro-nw-roughness-change-2006-2016}} |
| Metropolitan South East | {{claim:vic-metro-se-cracking-change-2006-2016}} | {{claim:vic-metro-se-roughness-change-2006-2016}} |

In the South East, cracking rose while roughness fell, so the two measures do not move together; each is reported as the audit gives it, without combining them into a single score. These figures are a decade old and describe the state's arterial roads, not the City of Melbourne's streets.

**Council local roads.** Under the statewide reporting framework each council reports the share of its sealed local roads above its renewal intervention level, the condition beyond which the council will not let a road deteriorate before acting. The 2021 audit found that from 2014-15 to 2019-20, councils on average had {{claim:vic-councils-sealed-above-intervention-2015-2020}} above that level. Each council sets its own intervention level from its own condition data, so the shares are not comparable between councils, the share of each network surveyed is not stated, and the average is not the City of Melbourne's figure. The City of Melbourne was not one of the five councils the audit examined in depth.

## What residents reported

No count of pothole requests was found. The City of Melbourne publishes a customer service requests dataset, but the file was not archived, and its catalogue entry says it holds only a subset of requests from one of the council's several systems. Any count taken from it would measure how much residents report through that system, which depends on how readily people use it, how much they trust it and who lives where. It would not measure road condition, and it must not be used to compare Melbourne with other cities.

## Spending and repair performance

**Repair standard.** VicRoads' road management plan, as reproduced in the 2017 audit, treats a pothole in a sealed traffic lane as a hazard requiring a set response once it is more than {{claim:vicroads-pothole-hazard-size-2017}} and more than 100 mm deep, with response times that vary by road category. This applies to the state's arterial roads; the City of Melbourne's own standard is in its road management plan, which could not be archived, and the state's plan may have been revised since 2017.

**State spending.** VicRoads spent {{claim:vicroads-pavement-maintenance-2015-16}} maintaining road pavements statewide in 2015-16, more than half of its road maintenance spending; the audit says maintenance funding had fallen by almost 60 per cent in real terms since 2010-11. In the two metropolitan regions, pavement maintenance funding in 2015-16 was {{claim:vic-metro-nw-pavement-funding-2015-16}} in the North West and {{claim:vic-metro-se-pavement-funding-2015-16}} in the South East. These are nominal amounts, and they cover state arterial roads only.

No spending figure for the City of Melbourne's own roads was found. The 2021 audit left the City of Melbourne off one of its charts because grants commission data showed its road maintenance spending far above the expected cost of its network; the audit warns that this unaudited dataset contains council reporting errors, and the figure is a percentage rather than an amount, so it is not reported here.

## What could not be found

- **The City of Melbourne's road management plan.** The 2025 plan and the council page for it both refused this bot (HTTP 403), so the council's inspection intervals and repair times are missing.
- **The council's own condition figure.** The statewide performance data that would give the City of Melbourne's share of sealed local roads above its intervention level is in a spreadsheet linked from the archived catalogue page; the spreadsheet itself was not archived. The national data portal's copy disallows this bot.
- **Pothole requests.** The City of Melbourne's file of customer requests was not archived, and its catalogue entry says it is a partial extract in any case.
- **The indicator definitions.** The state's 2025-26 guide to the performance indicators could not be fetched (robots.txt answered 403).
- **Current state road condition.** The arterial road figures run only to 2015-16. No later survey result for the metropolitan regions was found.
- **Council spending on roads.** No amount spent by the City of Melbourne on road maintenance or pothole repair was found.

## Sources

## Version history

Version 1: first draft, queued for review.

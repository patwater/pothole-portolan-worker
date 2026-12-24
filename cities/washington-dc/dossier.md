---
slug: washington-dc
city: Washington, DC
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Washington, DC: potholes and pavement condition

## Summary

This first version of the Washington, DC dossier is mostly a map of what is missing. The District's Department of Transportation (DDOT) and its 311 service publish open data on pavement surveys and service requests, but none of the archived sources holds a current figure for either. The one figure found is a rule that protects new pavement: DDOT closes recently restored or repaved streets to excavation for {{claim:dc-excavation-moratorium-years}}, except in emergencies.

Two catalog entries that were expected to hold DC's Pavement Condition Index turned out to belong to Montgomery County, Maryland, and nothing was taken from them.

## Data regime

DC appears to have an open data regime with nothing yet drawn from it here. DDOT maintains the District's streets and runs a pavement map service whose archived layer list includes Pavement Condition Index (PCI) layers for fiscal years 2012, 2013 and 2014 and an International Roughness Index layer for fiscal year 2014, with each street segment tagged by ward, ANC and quadrant. The list holds no values, and its newest condition layer is more than a decade old. Residents request pothole repairs through the Mayor's Citywide Call Center at 311 or online, and the Office of Unified Communications publishes each year's service requests as an open dataset; the archived catalog entry for 2026 describes the dataset but gives no counts. Counts of 311 requests do not measure road condition and will be kept apart from any survey figure.

## What the pavement survey measures

No measurement of DC's pavement was found in the archived sources. DDOT's map service shows that the District has rated its streets on a PCI and on roughness in past years, but the layer list gives no scores, no scale, no survey method and no share of the network surveyed. The catalog entries filed as DC's PCI datasets describe Montgomery County, Maryland's PCI instead, so their scale and method are not used here.

## What residents reported

No count of pothole requests was found. The District's 311 service request datasets are published by year, but only the catalog description of the 2026 dataset was archived. A count drawn from those datasets would measure how much residents report, which depends on how readily people use 311 and who lives where; it would not measure the roads, and it must not be used to compare DC with other cities.

## Spending and repair performance

DDOT describes a pothole repair as a quick, temporary repair to extend the life of the driving surface until the street is milled and repaved. Its request repairs page lists the streets that are closed to excavation for {{claim:dc-excavation-moratorium-years}} after restoration or repaving, a rule that keeps utility cuts out of new pavement. No repair time standard, count of potholes filled, resurfacing output or spending figure was found.

## What could not be found

- **DC's own Pavement Condition Index.** The two archived catalog entries for a PCI dataset (the current edition and the 2022 edition) belong to Montgomery County, Maryland, not DDOT. A third, for 2019, returned "not found". DDOT's PavementConditionIndex feature service could not be reached after three attempts failed on temporary network errors.
- **Current condition figures.** DDOT's pavement map service lists PCI layers only for fiscal years 2012 to 2014, with no values in the archived layer list.
- **Pothole requests and repair times.** No count of pothole service requests or their resolution times was archived. The 2025 dataset's catalog entry returned "not found", and the 2026 entry gives no counts. Grouped statistics from the 311 service requests feature service, by service type and year, would supply both without any record-level data, though such counts would not measure the pavement.
- **Repair standards and performance.** No DDOT target for pothole repair time, and no performance report on it, was archived.
- **Plans and spending.** DDOT's Transportation Asset Management Plan, its PaveDC paving plan and its budget are linked from its website but were not archived, so no resurfacing output, backlog or spending figure is given.

## Sources

## Version history

Version 1: first draft, queued for review.

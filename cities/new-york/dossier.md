---
slug: new-york
city: New York
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# New York: potholes and pavement condition

## Summary

New York publishes a great deal about its streets, but this first dossier can draw only on what was archived, and that is mostly history. The city's Department of Transportation (DOT) rates street pavement on a scale of one to ten, with a street counted good from {{claim:nyc-pavement-rating-good-min}} and poor up to {{claim:nyc-pavement-rating-poor-max}}, but the shares of streets in each band were not archived. Two audits by the city Comptroller give the rest. In Fiscal Year 2015 the Mayor's Management Report counted {{claim:nyc-potholes-repaired-fy2015}} citywide, with an average of {{claim:nyc-local-pothole-avg-days-fy2015}} to repair a reported pothole on a local street; the auditors found duplicates in the list behind that count.

The current Mayor's Management Report chapters and the city's open data on pothole work orders, pavement ratings and 311 requests were not retrieved, so nothing here describes the city after 2015. What could not be found is listed near the end.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats.

## Data regime

New York has an open data regime with strong independent oversight. NYC Open Data publishes a Street Pavement Ratings dataset, a dataset of closed pothole work orders that records when each pothole was reported and when the work was completed, and the 311 service request data from 2010 on. All three are record-level, and only aggregate queries on them may be used; those queries wait on a change to the fetcher's dataset policy that the supervisor has to approve. The Mayor's Management Report (MMR) reports DOT's pothole and pavement indicators each year, but its DOT chapters could not be retrieved. The city Comptroller has audited DOT's pothole repair program in 2002, its indicators in the MMR in 2012, and its tracking of pothole repairs in 2016, and those audit pages are the main archived sources.

## What the pavement survey measures

DOT inspectors rate roadway pavement throughout the five boroughs on a scale from one to ten. A rating from {{claim:nyc-pavement-rating-good-min}} up is good, a rating up to {{claim:nyc-pavement-rating-poor-max}} is poor, and the ratings between are fair, except that on local streets a seven counts as good. The dataset groups streets into those three bands as percentages. The catalog page that describes the dataset gives no shares, no survey year and no share of streets rated, and it does not say how often each street is inspected, so no measure of New York's pavement condition can be given in this version. The rating is the city's own scale, and it is not converted here to a PCI or any other index.

## What residents reported

No count of pothole complaints was archived. Residents report potholes to the city through 311, by phone or online, and the 2016 audit notes that road defects are generally identified that way, with DOT crews finding the rest during other work. The 311 data from 2010 on is published, but no aggregate count was drawn from it in this round. A count, when one is added, will measure how many potholes residents report, which depends on how readily people use 311, how much they trust it and who lives where. It will not measure the condition of the streets, and it must not be used to compare New York with other cities.

## Spending and repair performance

**Repairs counted.** According to the MMR as quoted in the 2016 audit, DOT repaired {{claim:nyc-potholes-repaired-fy2015}} citywide in Fiscal Year 2015, which ran from July 2014 to June 2015: {{claim:nyc-potholes-repaired-local-fy2015}} on local streets and {{claim:nyc-potholes-repaired-arterial-fy2015}} on the arterial highway system. DOT told the auditors that its Division of Bridges made a further {{claim:nyc-bridge-pothole-repairs-fy2015}}. Highways and bridges together made up about {{claim:nyc-arterial-bridge-share-fy2015}}, and the auditors found that the units responsible for them did not track how long their repairs took. The auditors also found duplicate and triplicate entries in the list of repaired potholes behind the MMR count, so the counts above are likely too high. For Fiscal Year 2002 the MMR counted {{claim:nyc-potholes-repaired-fy2002}}; the 2002 audit found repairs missing from the tracking system and orders closed more than once, and whether the counting rules changed between the two years is not known, so the two counts should not be compared. Counts of repairs measure crew work, not the pavement and not resident demand.

**How quickly.** The MMR reported an average of {{claim:nyc-local-pothole-avg-days-fy2014}} to repair a reported pothole on a local street in Fiscal Year 2014, and {{claim:nyc-local-pothole-avg-days-fy2015}} in Fiscal Year 2015. The average hides a tail. The 2016 audit found that {{claim:nyc-street-potholes-16-30-days-fy2015}} were repaired between sixteen and thirty days after the report, and {{claim:nyc-street-potholes-over-30-days-fy2015}} took longer than thirty days. That matters because the city's Administrative Code shields it from lawsuits over pothole damage only when a pothole is repaired within {{claim:nyc-pothole-liability-window-days}} of a complaint, while DOT's own goal at the time was {{claim:nyc-pothole-repair-goal-days-2016}}. The auditors recommended that DOT bring its goal down to the legal window; DOT agreed with three of the audit's recommendations and disagreed with five.

The 2002 audit found a slower program. DOT's informal standard was to complete {{claim:nyc-pothole-informal-standard-2002}} within thirty days, a standard used only for reporting in the MMR, which the auditors said gave DOT no benchmark for the rest. In the auditors' sample of repair orders open in Fiscal Year 2001, DOT completed nearly all of them, in an average of {{claim:nyc-pothole-sample-avg-days-fy2001}}, and some had been open for years. That figure is a sample from three months, not a citywide measure.

**How far the indicators can be trusted.** The Comptroller's 2012 audit of DOT's MMR indicators tested the average days to close a pothole work order, among others, for Fiscal Years 2009 and 2010. It gave only limited assurance that the figures were accurate, because they were calculated by hand with no independent check, and DOT agreed with the findings. Read the MMR averages above with that in mind.

No spending figure for pothole repair or street resurfacing was archived.

## What could not be found

- **Current figures of any kind.** The DOT chapters of the Mayor's Management Report for Fiscal Years 2025 and 2026, the Preliminary MMR for 2026 and the 2020 MMR could not be retrieved, and neither could the mayor's September 2026 release on pothole repairs. Nothing in this version describes New York after Fiscal Year 2015.
- **Pavement condition.** The share of streets rated good, fair and poor is in the Street Pavement Ratings dataset and in the MMR, but neither was retrieved; only the dataset's catalog description was archived.
- **Open data aggregates.** Grouped counts from the closed pothole work orders, pavement ratings and 311 datasets wait on a supervisor proposal to register those datasets in the fetcher's query policy. Until then there is no count of pothole complaints, which in any case would not measure street condition, and no current repair time.
- **The work order dataset's documentation.** The metadata file DOT publishes for the pothole work order dataset could not be retrieved.
- **Spending.** No budget or spending figure for pothole repair or resurfacing was archived.

## Sources

## Version history

Version 1: first draft, queued for review.

---
slug: austin
city: Austin
version: 1
drafted: 2026-12-13
ledger: claims.yaml
---
# Austin: potholes and pavement condition

## Summary

Austin grades its streets from A (excellent) to F (failed) and reports the share graded satisfactory against a goal. In fiscal year 2025 the city graded {{claim:austin-streets-satisfactory-share-fy25}}, short of the city's goal, and {{claim:austin-streets-failed-lane-miles-fy25}}. Arterials fared worst of the three road classes. No count of residents' pothole reports and no repair times could be fetched.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Austin publishes street condition as a city performance measure and in its open data portal, and its Transportation and Public Works department presented a Right of Way Asset Management Plan to council in January 2026. That presentation is the source for every condition figure here. The open data portal lists yearly aggregated condition tables and a draft table by council district, but the pages fetched describe those tables without holding their values, and the segment-level condition layer is closed to automated fetching by the site's robots.txt. The catalog entries for the city's strategic measure of street grades answered "not found" when fetched, and so did the entry for residents' service requests to the department. Such request counts would not measure the streets in any case; they show how often residents report.

## What the pavement survey measures

The department grades each street on a letter scale: A excellent, B good, C fair, D poor and F failed. Grades A to C count as satisfactory and D and F as unsatisfactory. The presentation does not describe the survey; the city's open data description of its condition tables says a contract vendor surveys a third to a half of the city each year and that each year's figure combines the three most recent surveys. The share of the network surveyed in any one year is not stated.

| Measure, fiscal year 2025 | Figure |
|---|---|
| Lane miles graded satisfactory (A to C) | {{claim:austin-streets-satisfactory-share-fy25}} |
| Lane miles graded F | {{claim:austin-streets-failed-lane-miles-fy25}} |
| Arterials graded satisfactory | {{claim:austin-arterials-satisfactory-share-fy25}} |
| City goal | {{claim:austin-pavement-condition-goal}} |

The satisfactory share was recomputed from the lane miles in each grade and matches the figure on the slide. The same slide gives the shares for collectors and residential streets, which are higher than for arterials; it does not say whether the class shares are of lane miles or of segments, so that figure is provisional. The grade is the city's own scale and is not converted to any other index.

## What residents reported

No count of residents' pothole reports could be fetched. The department's service request dataset entry and its "report a pothole" page both answered "not found", so this dossier says nothing about how many potholes Austin residents report.

## Spending and repair performance

For fiscal year 2026 the department planned {{claim:austin-street-maintenance-planned-fy26}} of street maintenance, nearly all of it surface treatments (crack seal, fog seal and seal coat), with the rest overlay. That is a plan, not work done. The presentation also gives an average cost per lane mile for each treatment, from crack seal at the low end to full reconstruction at the high end; those are unit costs rather than spending and are not used as a budget figure.

## What could not be found

- **Residents' reports.** No count of pothole service requests was fetched.
- **Repair times.** No figure for how quickly potholes are repaired was found.
- **Street maintenance spending.** No budget or expenditure total for street maintenance was found in the sources fetched.
- **A series over time.** Only one fiscal year of street grades is available from the fetched sources; the open data portal's yearly aggregated tables were described but not fetched.
- **Survey method in the city's own report.** The presentation does not describe how the grades are assigned.

## Sources

## Version history

Version 1: first draft, queued for review.

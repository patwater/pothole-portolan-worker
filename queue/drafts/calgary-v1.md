---
slug: calgary
city: Calgary
version: 1
drafted: 2026-12-28
ledger: claims.yaml
---
# Calgary: potholes and pavement condition

## Summary

Calgary rates its roads on its own Pavement Quality Index and publishes the result as shares of the network in good, fair and poor condition: at the end of the 2025 construction season, 38 percent of roadways[^1] were rated good or above. The city's Mobility Department publishes yearly counts of pothole service requests and of potholes repaired, and the city states targeted repair timelines by priority. The request counts show how often residents report and do not measure the roads. No measured repair time and no budget or spending figure were found in the pages archived.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Calgary's roads are run by the city's Mobility Department. The city's pavement quality page says its network of nearly 17,000 lane-kilometres (approximate)[^2] is inspected regularly and tracked in a pavement management data system, which the city uses to rate roads and plan its yearly repair programs within the budget available. Residents report potholes through 311, by phone or online; the pothole repair page says repairs come from those reports and from routine inspections, and a status map shows reported, inspected and repaired potholes. Those reports count what residents notice and choose to report; they do not measure the roads.

Each year the department publishes a Mobility status report, and its web page carries a table of service requests and repairs. The city also has a 311 dashboard and monthly 311 summary reports by ward, but the dashboard draws its figures in a frame that was not archived, and the reference page for the summary reports explains them without giving figures. The city's open data portal was not among the sources archived.

## What the pavement survey measures

Calgary's index is the Pavement Quality Index. The city says its assessment captures both the road surface and the structure beneath it, that major roads are typically inspected "bi-annually" (the page does not say whether it means twice a year or every two years) and local roads every four years, and that the data is translated into a rating in three bands: below 4 is poor, 4 to under 6 is fair, and 6 and above is good. The page does not state the index's full range, what share of the network was inspected in 2025, or whether the shares below are of lane kilometres or of road segments. The index is the city's own and is not converted to any other.

| Pavement Quality Index band, end of the 2025 construction season | Share of roadways |
|---|---|
| Good or above | 38 percent of roadways[^1] |
| Fair | 35 percent of roadways[^3] |
| Poor | 27 percent of roadways[^4] |

The same page sets out target levels of service by road class, which the city says it is still developing in response to a 2023 notice of motion, with the question expected back before Council in the November 2024 budget deliberations. The page does not say whether Council adopted them.

| Road class | Target share in good or greater condition |
|---|---|
| Arterial | 60 percent of arterial roads in good or greater condition (target)[^5] |
| Collector | 54 percent of collector roads in good or greater condition (target)[^6] |
| Local | 42 percent of local roads in good or greater condition (target)[^7] |

The page also compares Calgary's share of good roads with a national average drawn from other municipalities' data. That comparison is not repeated here, because nothing on the page says those municipalities rate their roads on the same index.

## What residents reported

The Mobility status report page counts pothole maintenance service requests made through 311.

| Period | Pothole maintenance service requests |
|---|---|
| 2022 | 2,680 pothole maintenance service requests (311)[^8] |
| 2023 | 7,640 pothole maintenance service requests (311)[^9] |
| 2024 | 12,917 pothole maintenance service requests (311)[^10] |
| January to October 2025 | 5,229 pothole maintenance service requests (311)[^11] |

The figure for 2025 covers ten months and is not comparable with the full years. The page does not say whether duplicate requests are removed. These counts show how often residents asked for pothole work, which depends on how many people report and how easy reporting is; they do not measure the roads.

## Spending and repair performance

**Repair targets.** The city prioritises potholes on a five-point scale by severity, safety and location. Its pothole repair page gives these targeted timelines, which it says can vary with weather, resources, equipment and other priorities:

| Measure | Figure |
|---|---|
| Typical time to inspect a pothole | 10 to 14 business days to inspect (city's stated range)[^12] |
| Repair target for high priority potholes (priority 1 and 2) | 5 business days after inspection (target)[^13] |
| Repair target for medium priority potholes (priority 3) | 1 to 2 months after inspection (city's target range)[^14] |

Both repair targets are counted from inspection, not from the resident's report. Alleys and lower priority potholes have no timeline; their repair depends on the volume of higher priority work. No figure for how often the targets are met, and no measured repair time, was found.

**Potholes repaired.** The Mobility status report page gives the number of potholes repaired each year:

| Period | Potholes repaired |
|---|---|
| 2022 | 16,082 potholes repaired[^15] |
| 2023 | 33,490 potholes repaired[^16] |
| 2024 | 37,850 potholes repaired[^17] |
| January to October 2025 | 28,200 potholes repaired[^18] |

These are counts of repairs, a measure of work done and not of the pavement. They sit in a table headed as a count of requests, and the page does not say how a pothole is counted; the pothole repair page notes that crews may repair several potholes at one location.

**Spending.** No budget or spending figure for road maintenance, paving or pothole repair was found in the pages archived.

## What could not be found

- **Spending.** No operating or capital budget line for road maintenance, paving or pothole repair was archived.
- **Measured repair times.** The city states targets and a typical inspection range, but no source archived reports how often the targets are met or how long repairs actually take.
- **Survey coverage and scale.** The pavement quality page does not state the index's full range, the share of the network inspected in 2025, or what the condition shares are shares of.
- **The level of service decision.** Whether Council adopted the target shares of good roads was not found.
- **Monthly and ward detail.** The 311 dashboard's figures sit in a frame that was not archived, and the monthly summary reports themselves were not fetched. Such counts would not measure the roads.
- **The news article.** A CBC News article on pothole complaints could not be retrieved after three temporary network failures.
- **Paving output.** No figure for lane kilometres resurfaced or rehabilitated was found; the full yearly Mobility status reports were not fetched.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [aedf320](https://github.com/patwater/pothole-portolan-worker/tree/aedf320f30e22103e355bf83a700f15db7392b3f) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/cities/calgary/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/cities/calgary/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/scripts/extract_calgary.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/scripts/assess_calgary.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_calgary.py` and `python3 -I scripts/assess_calgary.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Pavement quality. <https://www.calgary.ca/roads/maintenance/pavement-quality.html>, retrieved 2026-12-21, archived copy [sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html).
- Pothole repair. <https://www.calgary.ca/roads/maintenance/pothole-repair.html>, retrieved 2026-12-21, archived copy [sources/797e8e032127e6115c0a2e6a00aafcc11535d681110eb62b1fbf40e27eab0511.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/797e8e032127e6115c0a2e6a00aafcc11535d681110eb62b1fbf40e27eab0511.html).
- Mobility status reports. <https://calgary.ca/roads/mobility-status-reports.html>, retrieved 2026-12-21, archived copy [sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html).
- 311 service request dashboard. <https://www.calgary.ca/311/service-request-dashboard.html>, retrieved 2026-12-21, archived copy [sources/2d51755f7c95a8dee7ebc27ea808270659be2c4606a470b0dd38f840b47ade9c.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/2d51755f7c95a8dee7ebc27ea808270659be2c4606a470b0dd38f840b47ade9c.html).
- Reference for 311 service request summary reports. <https://calgary.ca/311/summary-reports-reference.html>, retrieved 2026-12-21, archived copy [sources/b6fc2af5e844a621748f5afc7897b6162832a9d70c4f3288739ffdc5cb91fdca.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/b6fc2af5e844a621748f5afc7897b6162832a9d70c4f3288739ffdc5cb91fdca.html).
- Cracked-up streets rack up more than 100 complaints a day. <https://amp.cbc.ca/news/canada/calgary/potholes-calgary-311-complaints-roadway-maintenance-1.7220952>, not retrieved (attempted 2026-12-28); see the section on what could not be found.
## Version history

Version 1: first draft, queued for review.

[^1]: 38 percent of Calgary's roadways were classified in good or above condition on the Pavement Quality Index as of the end of the 2025 construction season. Source: <https://www.calgary.ca/roads/maintenance/pavement-quality.html>, retrieved 2026-12-21. Archived copy: [sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html). Method: Read from the pavement quality page's paragraph on what the PQI rating means; the good, fair and poor shares (38, 35, 27) add to 100. Caveats: The page does not say whether the shares are of lane kilometres or of road segments, or what share of the network was inspected in 2025 rather than carried forward from earlier inspections. The PQI is Calgary's own index and is not converted to any other.

[^2]: Calgary has nearly 17,000 lane kilometres of pavement, which are inspected regularly and tracked in a pavement management data system, according to its pavement quality page. Source: <https://www.calgary.ca/roads/maintenance/pavement-quality.html>, retrieved 2026-12-21. Archived copy: [sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html). Method: Read from the pavement quality page's opening paragraph. Caveats: A rounded size of the network ('nearly'), for context. Not a measure of condition or of work done.

[^3]: 35 percent of Calgary's roadways were classified in fair condition on the Pavement Quality Index as of the end of the 2025 construction season. Source: <https://www.calgary.ca/roads/maintenance/pavement-quality.html>, retrieved 2026-12-21. Archived copy: [sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html). Method: same as note [^1]. Caveats: same as note [^1].

[^4]: 27 percent of Calgary's roadways were classified in poor condition on the Pavement Quality Index as of the end of the 2025 construction season. Source: <https://www.calgary.ca/roads/maintenance/pavement-quality.html>, retrieved 2026-12-21. Archived copy: [sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html). Method: same as note [^1]. Caveats: same as note [^1].

[^5]: Calgary's target pavement quality level of service for arterial roads is 60% in good or greater condition on the Pavement Quality Index, according to its pavement quality page. Source: <https://www.calgary.ca/roads/maintenance/pavement-quality.html>, retrieved 2026-12-21. Archived copy: [sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html). Method: Read from the page's list of target pavement quality levels by road class (arterial, collector, local). Caveats: The page says the city is still developing this level of service, in response to a Notice of Motion of 2023, and that it was expected back at Council during budget deliberations in November 2024; the page does not say whether Council adopted it. A target, not a measurement.

[^6]: Calgary's target pavement quality level of service for collector roads is 54% in good or greater condition on the Pavement Quality Index, according to its pavement quality page. Source: <https://www.calgary.ca/roads/maintenance/pavement-quality.html>, retrieved 2026-12-21. Archived copy: [sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html). Method: same as note [^5]. Caveats: same as note [^5].

[^7]: Calgary's target pavement quality level of service for local roads is 42% in good or greater condition on the Pavement Quality Index, according to its pavement quality page. Source: <https://www.calgary.ca/roads/maintenance/pavement-quality.html>, retrieved 2026-12-21. Archived copy: [sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/59dc5bc87472a0e630d000a924482cd375d355f505342b735ed17be6a146b71d.html). Method: same as note [^5]. Caveats: same as note [^5].

[^8]: Calgary's Mobility Department counted 2,680 pothole maintenance service requests in 2022, according to its 2025 Mobility status report page. Source: <https://calgary.ca/roads/mobility-status-reports.html>, retrieved 2026-12-21. Archived copy: [sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html). Method: Read from the Pothole maintenance row of the page's service requests table (2022, 2023, 2024 and January to October 2025). Caveats: A count of requests residents made through 311, which depends on how many people report and how they report, not a measure of the streets. The page does not say whether duplicate requests are removed.

[^9]: Calgary's Mobility Department counted 7,640 pothole maintenance service requests in 2023, according to its 2025 Mobility status report page. Source: <https://calgary.ca/roads/mobility-status-reports.html>, retrieved 2026-12-21. Archived copy: [sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html). Method: same as note [^8]. Caveats: same as note [^8].

[^10]: Calgary's Mobility Department counted 12,917 pothole maintenance service requests in 2024, according to its 2025 Mobility status report page. Source: <https://calgary.ca/roads/mobility-status-reports.html>, retrieved 2026-12-21. Archived copy: [sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html). Method: same as note [^8]. Caveats: same as note [^8].

[^11]: Calgary's Mobility Department counted 5,229 pothole maintenance service requests in January to October 2025, according to its 2025 Mobility status report page. Source: <https://calgary.ca/roads/mobility-status-reports.html>, retrieved 2026-12-21. Archived copy: [sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html). Method: same as note [^8]. Caveats: A count of requests residents made through 311, which depends on how many people report and how they report, not a measure of the streets. The page does not say whether duplicate requests are removed. Ten months only, so not comparable with full years.

[^12]: Calgary says pothole inspections are typically completed within 10 to 14 business days, according to its pothole repair page. Source: <https://www.calgary.ca/roads/maintenance/pothole-repair.html>, retrieved 2026-12-21. Archived copy: [sources/797e8e032127e6115c0a2e6a00aafcc11535d681110eb62b1fbf40e27eab0511.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/797e8e032127e6115c0a2e6a00aafcc11535d681110eb62b1fbf40e27eab0511.html). Method: Read from the note under the repair timelines on the pothole repair page. The value is the low end of the stated range. Caveats: A typical range stated by the city, not a measured distribution of inspection times, and it does not say from what point it is counted. Added to the repair targets, it gives the time a resident might wait, but the page does not add them.

[^13]: Calgary targets repair of high priority potholes (priority 1 and 2) within 5 business days of inspection, according to its pothole repair page. Source: <https://www.calgary.ca/roads/maintenance/pothole-repair.html>, retrieved 2026-12-21. Archived copy: [sources/797e8e032127e6115c0a2e6a00aafcc11535d681110eb62b1fbf40e27eab0511.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/797e8e032127e6115c0a2e6a00aafcc11535d681110eb62b1fbf40e27eab0511.html). Method: Read from the pothole repair page's list of repair timelines by priority; the page writes the number as a word. Caveats: A targeted timeline that the page says can vary with weather, resource capacity, equipment and service priorities; it starts at inspection, not at the resident's report. No achieved repair time is published in the sources fetched.

[^14]: Calgary targets repair of medium priority potholes (priority 3) within 1 to 2 months of inspection, according to its pothole repair page. Source: <https://www.calgary.ca/roads/maintenance/pothole-repair.html>, retrieved 2026-12-21. Archived copy: [sources/797e8e032127e6115c0a2e6a00aafcc11535d681110eb62b1fbf40e27eab0511.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/797e8e032127e6115c0a2e6a00aafcc11535d681110eb62b1fbf40e27eab0511.html). Method: Read from the pothole repair page's list of repair timelines by priority. The value is the low end of the stated range. Caveats: A targeted timeline that can vary, as the page says. Alleys and priority 4 and 5 potholes have no timeline; their repair depends on the volume of higher priority work.

[^15]: Calgary repaired 16,082 potholes in 2022, according to the service requests table of its 2025 Mobility status report page. Source: <https://calgary.ca/roads/mobility-status-reports.html>, retrieved 2026-12-21. Archived copy: [sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html). Method: Read from the Potholes repaired row of the page's service requests table. Caveats: A count of repairs, not of requests and not a measure of the pavement. The row sits in a table headed as a count of requests, and the page does not say how potholes are counted; the pothole repair page says crews may repair several potholes at one location.

[^16]: Calgary repaired 33,490 potholes in 2023, according to the service requests table of its 2025 Mobility status report page. Source: <https://calgary.ca/roads/mobility-status-reports.html>, retrieved 2026-12-21. Archived copy: [sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html). Method: same as note [^15]. Caveats: same as note [^15].

[^17]: Calgary repaired 37,850 potholes in 2024, according to the service requests table of its 2025 Mobility status report page. Source: <https://calgary.ca/roads/mobility-status-reports.html>, retrieved 2026-12-21. Archived copy: [sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html). Method: same as note [^15]. Caveats: same as note [^15].

[^18]: Calgary repaired 28,200 potholes in January to October 2025, according to the service requests table of its 2025 Mobility status report page. Source: <https://calgary.ca/roads/mobility-status-reports.html>, retrieved 2026-12-21. Archived copy: [sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html](https://github.com/patwater/pothole-portolan-worker/blob/aedf320f30e22103e355bf83a700f15db7392b3f/sources/7fe24aa7881615403b1b23bdebec7853522ca240e6b061947cc77a783be7216d.html). Method: same as note [^15]. Caveats: A count of repairs, not of requests and not a measure of the pavement. The row sits in a table headed as a count of requests, and the page does not say how potholes are counted; the pothole repair page says crews may repair several potholes at one location. Ten months only, so not comparable with full years.

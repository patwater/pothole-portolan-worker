---
slug: taipei
city: Taipei
version: 1
drafted: 2026-12-25
ledger: claims.yaml
---
# Taipei: potholes and pavement condition

## Summary

Taipei publishes the time limits its 1999 citizen hotline sets for each kind of street problem, potholes among them, but the sources fetched hold no pavement condition measure, no count of residents' reports and no spending. Under the current rules, the Public Works Department's New Construction Office has 1 hours (time limit to reach the site)[^1] to reach a reported pothole on an urban road and 4 hours (time limit to complete an emergency repair)[^2] to finish an emergency repair. No record of how often those limits are met was found.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Taipei's regime, as far as the fetched sources show it, is a rulebook for a single citizen hotline. Residents report street problems through the 1999 Taipei citizen hotline (1999臺北市民當家熱線), which the city's Research, Development and Evaluation Commission runs; the commission's home page names the hotline among its services and lists the service awards it has won, but gives no figures. The city's legal database publishes the hotline's table of dispatch items and processing time limits, which names, for each type of request, the department and office that must act and two stages of time limits. Two versions of that table were fetched. Neither states the date it took effect, so the current one is identified by its higher file number and its later file properties, not by anything the documents say. No open data set, pavement management report or budget was among the fetched sources.

## What the pavement survey measures

No pavement condition measure for Taipei was found in the sources fetched. The hotline's time limits describe how fast the city must respond to a report; they say nothing about the state of the streets.

## What residents reported

No count of pothole reports to the 1999 hotline was found. Such a count would show how often residents report, which depends on how widely the hotline is used and trusted, and would not be a measure of road condition.

## Spending and repair performance

The current table assigns every reported urban road pothole (市區道路坑洞處理) to the Public Works Department's New Construction Office and sets two stages of limits.

| Measure | Figure |
|---|---|
| Time to reach the site of a reported pothole | 1 hours (time limit to reach the site)[^1] |
| Time to finish an emergency repair and log it | 4 hours (time limit to complete an emergency repair)[^2] |
| Time to finish the second stage and log it in the system | 15 days (time limit for the second stage)[^3] |
| Time to finish the second stage for road subsidence or a cavity, which has no first stage | 15 days (time limit for the second stage)[^4] |

The first stage is an emergency repair, not the permanent one. The second stage reads 完成回復及系統登錄, and 回復 can mean either a reply to the person who reported or the restoration of the road; the table does not say which, so those two figures are provisional. Road subsidence (路面下陷掏空) is a separate type of request from potholes.

The earlier version of the table split potholes by the width of the road. Potholes on roads wider than 8 metres went to the New Construction Office with the same limits as today, while those on roads of 8 metres and under went to the district offices under the Civil Affairs Department, which had 4 hours (time limit to complete an emergency repair)[^5] to finish an emergency repair and no limit for reaching the site. The current table has no such split.

These are limits written into the hotline's rules, not measured repair times. No figure for how many reports were handled within them was found, and no count of potholes repaired, area patched or money spent appears in the sources fetched.

## What could not be found

- **A condition measure.** No pavement condition index, inspection score or smoothness figure for Taipei's roads was found among the fetched sources; the New Construction Office's own publications were not fetched.
- **Residents' reports.** No count of pothole reports to the 1999 hotline was found; the commission's home page gives none. Such a count would not measure the streets.
- **Repair times achieved.** The time limits are published, but no record of how often they are met was found.
- **Repair output and spending.** No count of potholes repaired, no area resurfaced and no road maintenance budget or expenditure was found in the sources fetched.
- **Effective dates.** Neither version of the hotline's time limit table states when it took effect.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [e95a4ba](https://github.com/patwater/pothole-portolan-worker/tree/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/cities/taipei/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/cities/taipei/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/scripts/extract_taipei.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/scripts/assess_taipei.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_taipei.py` and `python3 -I scripts/assess_taipei.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Table of 1999 hotline dispatch items and processing time limits. <https://laws.gov.taipei/Law/File/0000172469>, retrieved 2026-12-24, archived copy [sources/3a77df7ff842c0f6d2eac4dcc8a63401073894f8e307aeffff54d7f3ca78bba8.bin](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/sources/3a77df7ff842c0f6d2eac4dcc8a63401073894f8e307aeffff54d7f3ca78bba8.bin).
- Earlier version of the 1999 dispatch table. <https://laws.gov.taipei/Law/File/0000162625>, retrieved 2026-12-24, archived copy [sources/9988372716d8f86d47bd941888f3f6b37e06738e05257a5426419b4304677f4f.bin](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/sources/9988372716d8f86d47bd941888f3f6b37e06738e05257a5426419b4304677f4f.bin).
- Research, Development and Evaluation Commission. <https://rdec.gov.taipei/>, retrieved 2026-12-24, archived copy [sources/c4eb6e447d3a171f182ea14171b88ca853a4874bbdf16811811d3211b9f1870e.html](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/sources/c4eb6e447d3a171f182ea14171b88ca853a4874bbdf16811811d3211b9f1870e.html).
## Version history

Version 1: first draft, queued for review.

[^1]: Taipei's 1999 hotline rules give the Public Works Department's New Construction Office 1 hour to reach the site of a reported urban road pothole. Source: <https://laws.gov.taipei/Law/File/0000172469>, retrieved 2026-12-24. Archived copy: [sources/3a77df7ff842c0f6d2eac4dcc8a63401073894f8e307aeffff54d7f3ca78bba8.bin](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/sources/3a77df7ff842c0f6d2eac4dcc8a63401073894f8e307aeffff54d7f3ca78bba8.bin). Method: Read from the Taipei City Government's table of dispatch items and processing time limits for the 1999 citizen hotline (「1999臺北市民當家熱線」派工項目及處理時限表), laws.gov.taipei file 0000172469: the row 市區道路坑洞處理 (urban road pothole), department 工務局, office 新工處, first stage 1小時內到達現場、4小時內完成緊急修復處理及登錄. The earlier version's row for roads over 8 metres gives the same. Caveats: A time limit set in the hotline's rules, not a measured time; no record of how often it is met was found. The table states no effective date. That file 0000172469 is the current version and 0000162625 the earlier one is read from the file numbers and the files' own properties (January 2016 and May 2015), not from any statement in the documents.

[^2]: Taipei's 1999 hotline rules give the New Construction Office 4 hours to complete an emergency repair of a reported urban road pothole and log it. Source: <https://laws.gov.taipei/Law/File/0000172469>, retrieved 2026-12-24. Archived copy: [sources/3a77df7ff842c0f6d2eac4dcc8a63401073894f8e307aeffff54d7f3ca78bba8.bin](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/sources/3a77df7ff842c0f6d2eac4dcc8a63401073894f8e307aeffff54d7f3ca78bba8.bin). Method: Read from the Taipei City Government's table of dispatch items and processing time limits for the 1999 citizen hotline (「1999臺北市民當家熱線」派工項目及處理時限表), laws.gov.taipei file 0000172469: the same row, first stage 1小時內到達現場、4小時內完成緊急修復處理及登錄 (緊急修復, emergency repair). The earlier version's row for roads over 8 metres gives the same. Caveats: A time limit set in the hotline's rules, not a measured time; no record of how often it is met was found. An emergency repair is a first-stage fix, not the permanent one. The table states no effective date. That file 0000172469 is the current version and 0000162625 the earlier one is read from the file numbers and the files' own properties (January 2016 and May 2015), not from any statement in the documents.

[^3]: Taipei's 1999 hotline rules give the New Construction Office 15 days to complete the second stage for a reported urban road pothole and log it in the system. Source: <https://laws.gov.taipei/Law/File/0000172469>, retrieved 2026-12-24. Archived copy: [sources/3a77df7ff842c0f6d2eac4dcc8a63401073894f8e307aeffff54d7f3ca78bba8.bin](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/sources/3a77df7ff842c0f6d2eac4dcc8a63401073894f8e307aeffff54d7f3ca78bba8.bin). Method: Read from the Taipei City Government's table of dispatch items and processing time limits for the 1999 citizen hotline (「1999臺北市民當家熱線」派工項目及處理時限表), laws.gov.taipei file 0000172469: the same row, second stage 15日內完成回復及系統登錄. Caveats: A time limit set in the hotline's rules, not a measured time; no record of how often it is met was found. The second stage reads 完成回復及系統登錄; 回復 can mean a reply to the person who reported or restoration of the road, and the table does not say which. The table states no effective date. That file 0000172469 is the current version and 0000162625 the earlier one is read from the file numbers and the files' own properties (January 2016 and May 2015), not from any statement in the documents.

[^4]: Taipei's 1999 hotline rules give the New Construction Office 15 days to complete the second stage for a reported road subsidence or cavity, with no first-stage limit. Source: <https://laws.gov.taipei/Law/File/0000172469>, retrieved 2026-12-24. Archived copy: [sources/3a77df7ff842c0f6d2eac4dcc8a63401073894f8e307aeffff54d7f3ca78bba8.bin](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/sources/3a77df7ff842c0f6d2eac4dcc8a63401073894f8e307aeffff54d7f3ca78bba8.bin). Method: Read from the Taipei City Government's table of dispatch items and processing time limits for the 1999 citizen hotline (「1999臺北市民當家熱線」派工項目及處理時限表), laws.gov.taipei file 0000172469: the row 路面下陷掏空 (road surface subsidence or hollowing), first stage 無 (none), second stage 15日內完成回復及系統登錄. Caveats: A time limit set in the hotline's rules, not a measured time; no record of how often it is met was found. Subsidence is a separate request type from potholes. The second stage reads 完成回復及系統登錄; 回復 can mean a reply to the person who reported or restoration of the road, and the table does not say which. The table states no effective date. That file 0000172469 is the current version and 0000162625 the earlier one is read from the file numbers and the files' own properties (January 2016 and May 2015), not from any statement in the documents.

[^5]: An earlier version of Taipei's 1999 hotline rules gave the district offices 4 hours to complete an emergency repair of a reported pothole on a road 8 metres wide or narrower. Source: <https://laws.gov.taipei/Law/File/0000162625>, retrieved 2026-12-24. Archived copy: [sources/9988372716d8f86d47bd941888f3f6b37e06738e05257a5426419b4304677f4f.bin](https://github.com/patwater/pothole-portolan-worker/blob/e95a4ba86e0c1255f3b1ff58f1c27025a7936c88/sources/9988372716d8f86d47bd941888f3f6b37e06738e05257a5426419b4304677f4f.bin). Method: Read from the earlier version of the same table, laws.gov.taipei file 0000162625: the row 8公尺以下市區道路坑洞處理 (urban road potholes, 8 metres and under), department 民政局 (Civil Affairs), office 各區公所 (district offices), first stage 4小時內完成緊急修復處理及登錄, second stage 15日內完成回復及系統登錄; no arrival limit is set for this row. Caveats: The current table has no road-width split and assigns all urban road potholes to the New Construction Office; the earlier one set the same 15-day second stage for narrow roads. A time limit set in the hotline's rules, not a measured time; no record of how often it is met was found. The table states no effective date. That file 0000172469 is the current version and 0000162625 the earlier one is read from the file numbers and the files' own properties (January 2016 and May 2015), not from any statement in the documents.

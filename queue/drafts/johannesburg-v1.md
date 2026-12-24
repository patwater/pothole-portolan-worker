---
slug: johannesburg
city: Johannesburg
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Johannesburg: potholes and pavement condition

## Summary

Johannesburg's roads are run by the Johannesburg Roads Agency (JRA), a city-owned entity responsible for a network of 13,599 kilometres of road[^1]. According to figures the JRA gave the press, residents filed 23,572 pothole reports[^2] from July to December 2025, and the agency fixed 20,302 potholes fixed[^3] in the same months.

This first version rests on a single news article that quotes the JRA, because the agency's own reports and the city's annual report could not be archived. Every claim is provisional. The city says it rates its roads by a visual condition index every few years, but no result of that survey was found. Budget figures in rand were found and are held back from this version.

## Data regime

Johannesburg's regime is agency reporting under audit. The JRA plans, builds and maintains the city's roads, bridges and stormwater, and reports to the city in integrated annual reports and quarterly performance reports; none of those could be archived in this round. National roads through the city belong to Sanral, the national roads agency, and are outside the JRA's figures. Residents report potholes to the JRA through its own channels, and a separate, privately funded Pothole Patrol programme takes reports through the Discovery app; the JRA's published counts leave the Pothole Patrol's work out.

The Auditor-General of South Africa audits the city and each of its entities separately. Its briefing to Parliament's public accounts committee on the 2024-25 audit, archived here, found that the core municipality regressed to a qualified opinion, with weak controls, vacancies in key posts and low achievement of service delivery targets. It names the JRA as a key service delivery entity but gives no road or pothole finding that can be read from the text.

## What the pavement survey measures

No measured condition was found. The JRA's spokesperson told the press that the city carries out a Visual Road Condition Index (VCI) every 3 years[^4] to assess its roads and bridges and allocates work by the results. No VCI result, scale, survey year or share of the network surveyed was archived; the agency's State of Joburg's Road Network paper, the likely source, could not be fetched. Of the network, 12,431 kilometres of road[^5] are surfaced and 1,168 kilometres of road[^6] are gravel. The JRA gives a general design life for South African roads of 25 years[^7] with regular maintenance; that is a design figure, not a measurement of Johannesburg's roads.

## What residents reported

The JRA says it receives more than 980 pothole reports a week[^8] through its reporting channels, and that residents filed 23,572 pothole reports[^2] from July to December 2025. These are counts of reports, not of distinct potholes, and they do not measure the roads: they depend on how readily residents use the JRA's channels, how much they trust them and who lives where. Reports made through the Pothole Patrol's app are not included, and the article gives no period for the weekly average.

## Spending and repair performance

From July to December 2025 the JRA fixed 20,302 potholes fixed[^3], excluding the Pothole Patrol's work. The article does not say whether a fix is a temporary patch or a permanent repair, whether the potholes fixed are the ones reported in the same months, or how long repairs took. A count of potholes fixed measures crew work, not the pavement.

The press also reports the JRA's 2025/26 budget for ageing road infrastructure and the part of it set aside for pothole repairs. Both are in rand and are held back from this version until the publish checks accept rand as a currency.

## What could not be found

- **The JRA's own reports.** The 2024/25 and 2022/23 integrated reports and two Q2 performance reports were listed, but the agency's robots.txt could not be read on three attempts, so none was fetched. They are the likely source of repair targets, repair times and spending.
- **Condition survey results.** The State of Joburg's Road Network paper, which may give the VCI results and scale, could not be fetched for the same reason. No condition figure was found anywhere else.
- **The city's annual report and accounts.** The 2025 annual integrated report, its citizens' version, the council oversight report and the 30 June 2025 financial statements returned "not found" at the listed addresses.
- **Repair times.** No figure on how long the JRA takes to fix a reported pothole was found.
- **Spending in rand.** The JRA's 2025/26 budget for ageing road infrastructure and for pothole repairs was found in the press but is held back until the checks accept rand, and it is a budget, not money spent.
- **An audit of the JRA.** The Auditor-General's briefing covers the city as a whole; its report on the JRA itself was not archived.
- **The Pothole Patrol.** No count of potholes reported or fixed through the Pothole Patrol programme was found.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [dbb9ff4](https://github.com/patwater/pothole-portolan-worker/tree/dbb9ff48b4057ce168248ceebab42d76c5f247b1) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/cities/johannesburg/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/cities/johannesburg/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/scripts/extract_johannesburg.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/scripts/assess_johannesburg.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_johannesburg.py` and `python3 -I scripts/assess_johannesburg.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- JRA Integrated Report 2024/25. <https://www.jra.org.za/wp-content/uploads/2026/02/Final-JRA-Integrated-Report-24-25.pdf>, not retrieved (attempted 2026-12-17); see the section on what could not be found.
- JRA Integrated Report 2022/23. <https://www.jra.org.za/wp-content/uploads/2024/07/2022-2023_Integrated_Report.pdf>, not retrieved (attempted 2026-12-17); see the section on what could not be found.
- JRA Q2 performance report (published February 2026). <https://www.jra.org.za/wp-content/uploads/2026/02/Final-JRA-Q2-Performance-Report.pdf>, not retrieved (attempted 2026-12-17); see the section on what could not be found.
- JRA Q2 performance report (published February 2025). <https://www.jra.org.za/wp-content/uploads/2025/02/Q2-JRA-Performance-Report.pdf>, not retrieved (attempted 2026-12-17); see the section on what could not be found.
- State of Joburg's road network. <https://jra.org.za/wp-content/uploads/2021/10/State_Joburgs_Road_Network.pdf>, not retrieved (attempted 2026-12-17); see the section on what could not be found.
- City of Johannesburg Annual Integrated Report 2025. <https://joburg.org.za/work_/Documents/Annual-Integrated-Report-2025/City-of-Johannesburg-Annual-Intergrated-Report-2025.pdf>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- City of Johannesburg 2024/25 integrated annual report, citizens' version. <https://joburg.org.za/documents_/Documents/CITY-OF-JOHANNESBURG-2024-25-INTEGRATED-ANNUAL-REPORT/CoJ2024-25-IAR-Citizens-Version-Improved-final.pdf>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Oversight report on the 2024/25 integrated annual report. <https://joburg.org.za/documents_/Documents/CIty-of-Johannesburg-Oversight-Report-on-the-2024-25_Integarted-Annual-Report.pdf>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- Financial statements, 30 June 2025. <https://joburg.org.za/documents_/Documents/CITY-OF-JOHANNESBURG-2024-25-INTEGRATED-ANNUAL-REPORT/30-June-2025-Financial-Statements.pdf>, not retrieved (attempted 2026-12-13); see the section on what could not be found.
- City of Johannesburg presentation to SCOPA, 29 May 2026. <https://static.pmg.org.za/260602CoJ_SCOPA_Slides_29_May_final.pdf>, retrieved 2026-12-13, archived copy [sources/f5b510ad970caabe41f77d36938e0b6da34371eaba3410be857f4f3aecef5381.pdf](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/sources/f5b510ad970caabe41f77d36938e0b6da34371eaba3410be857f4f3aecef5381.pdf).
- The hole story: facts and figures of Joburg's pothole problem (Daily Maverick, March 2026). <https://www.dailymaverick.co.za/article/2026-03-17-the-hole-story-the-facts-and-figures-of-joburgs-pothole-problem/>, retrieved 2026-12-13, archived copy [sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html).
## Version history

Version 1: first draft, queued for review.

[^1]: The Johannesburg Roads Agency maintains a road network of 13,599 kilometres, as reported in 2026. Source: <https://www.dailymaverick.co.za/article/2026-03-17-the-hole-story-the-facts-and-figures-of-joburgs-pothole-problem/>, retrieved 2026-12-13. Archived copy: [sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html). Method: Read from a Daily Maverick article of 17 March 2026 (produced by Our City News) quoting the Johannesburg Roads Agency ('the City's 13,599km road network, of which 12,431km are surfaced and 1,168km are gravel roads'); surfaced and gravel sum to the total. Caveats: Reported by the press from the JRA's own figures; no JRA report was archived. The size of the network the JRA is responsible for, not a measure of its condition. National roads, which Sanral maintains, are not included.

[^2]: Residents filed 23,572 pothole reports (requests) with the Johannesburg Roads Agency from July to December 2025. Source: <https://www.dailymaverick.co.za/article/2026-03-17-the-hole-story-the-facts-and-figures-of-joburgs-pothole-problem/>, retrieved 2026-12-13. Archived copy: [sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html). Method: Read from a Daily Maverick article of 17 March 2026 (produced by Our City News) quoting the Johannesburg Roads Agency ('Figures from July to December last year show that 23,572 potholes were reported to the JRA'). Caveats: Reported by the press from the JRA's own figures; no JRA report was archived. The figures exclude potholes reported on the Discovery app and fixed by the Pothole Patrol teams, a separate privately funded programme. 'Last year' in an article of March 2026 is read as 2025. A count of reports, not of distinct potholes and not a measure of the roads; it depends on how readily residents report.

[^3]: The Johannesburg Roads Agency fixed 20,302 potholes from July to December 2025. Source: <https://www.dailymaverick.co.za/article/2026-03-17-the-hole-story-the-facts-and-figures-of-joburgs-pothole-problem/>, retrieved 2026-12-13. Archived copy: [sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html). Method: Read from a Daily Maverick article of 17 March 2026 (produced by Our City News) quoting the Johannesburg Roads Agency ('with 20,302 fixed'). Caveats: Reported by the press from the JRA's own figures; no JRA report was archived. The figures exclude potholes reported on the Discovery app and fixed by the Pothole Patrol teams, a separate privately funded programme. 'Last year' in an article of March 2026 is read as 2025. The article does not say whether the potholes fixed are the same ones reported in the period, or whether a fix is temporary or permanent.

[^4]: Johannesburg assesses its roads and bridges by a Visual Road Condition Index (VCI) every 3 years, the JRA's spokesperson said in 2026. Source: <https://www.dailymaverick.co.za/article/2026-03-17-the-hole-story-the-facts-and-figures-of-joburgs-pothole-problem/>, retrieved 2026-12-13. Archived copy: [sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html). Method: Read from a Daily Maverick article of 17 March 2026 (produced by Our City News) quoting the Johannesburg Roads Agency, quoting the JRA's spokesperson ('the City conducts a Visual Road Condition Index (VCI) every three years'). Caveats: Reported by the press from the JRA's own figures; no JRA report was archived. No VCI result, scale or survey year was archived.

[^5]: The Johannesburg Roads Agency maintains surfaced roads totalling 12,431 kilometres, as reported in 2026. Source: <https://www.dailymaverick.co.za/article/2026-03-17-the-hole-story-the-facts-and-figures-of-joburgs-pothole-problem/>, retrieved 2026-12-13. Archived copy: [sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html). Method: same as note [^1]. Caveats: same as note [^1].

[^6]: The Johannesburg Roads Agency maintains gravel roads totalling 1,168 kilometres, as reported in 2026. Source: <https://www.dailymaverick.co.za/article/2026-03-17-the-hole-story-the-facts-and-figures-of-joburgs-pothole-problem/>, retrieved 2026-12-13. Archived copy: [sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html). Method: same as note [^1]. Caveats: same as note [^1].

[^7]: The Johannesburg Roads Agency says South African roads generally have a 25-year lifespan with regular maintenance, as reported in 2026. Source: <https://www.dailymaverick.co.za/article/2026-03-17-the-hole-story-the-facts-and-figures-of-joburgs-pothole-problem/>, retrieved 2026-12-13. Archived copy: [sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html). Method: Read from a Daily Maverick article of 17 March 2026 (produced by Our City News) quoting the Johannesburg Roads Agency ('The JRA says that in general South African roads have a 25-year lifespan'). Caveats: Reported by the press from the JRA's own figures; no JRA report was archived. A general design life, not a measure of Johannesburg's roads.

[^8]: The Johannesburg Roads Agency says it receives more than 980 pothole reports (requests) a week through its reporting channels, as reported in 2026. Source: <https://www.dailymaverick.co.za/article/2026-03-17-the-hole-story-the-facts-and-figures-of-joburgs-pothole-problem/>, retrieved 2026-12-13. Archived copy: [sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html](https://github.com/patwater/pothole-portolan-worker/blob/dbb9ff48b4057ce168248ceebab42d76c5f247b1/sources/243eeecd55a5e56927a90fcb8ac78c053fad8b4a336865357543d40fbcc50dc3.html). Method: Read from a Daily Maverick article of 17 March 2026 (produced by Our City News) quoting the Johannesburg Roads Agency ('the JRA says more than 980 potholes are reported per week through its various reporting channels'). Caveats: Reported by the press from the JRA's own figures; no JRA report was archived. A lower bound ('more than') with no period stated for the average. A count of what residents report, which depends on how readily they use the JRA's channels; it is not a measure of the roads.

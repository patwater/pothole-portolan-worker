---
slug: phoenix
city: Phoenix
version: 1
drafted: 2026-12-25
ledger: claims.yaml
---
# Phoenix: potholes and pavement condition

## Summary

Phoenix describes how it measures its streets and what it budgets to maintain them, but in the sources fetched it publishes no figure for the condition of the network. Its Street Transportation Department rates streets on a pavement condition index from a survey van and programs 70 million dollars per year[^1] for street repair and maintenance in each of fiscal years 2027 through 2031. No count of residents' pothole reports, no repair target and no record of work completed was found.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. What the sources do not say is listed near the end.

## Data regime

Phoenix's streets are maintained by the Street Maintenance Division of the Street Transportation Department, which describes a network of more than 4,850 miles of public streets[^2]. The network excludes private streets, state routes and freeways maintained by the Arizona Department of Transportation, and roads maintained by Maricopa County or neighboring cities.

The department's pages explain its method and its budget in words and a few figures, and point to an interactive pavement maintenance dashboard and story maps for completed and planned projects. Those were not archived. The documents that would carry condition figures, a pavement condition report from April 2011, a pavement preservation fact sheet from 2017 and the City Auditor's street maintenance audit, all returned "not found" when fetched in December 2026. This is a published-method regime: the yardstick is described, but the readings are not in the sources fetched.

## What the pavement survey measures

The department surveys its streets with a pavement management vehicle it calls the Automated Road Analyzer, which records surface roughness, environmental stresses and structural condition. From those readings it rates each street on a 0 to 100 PCI scale[^3], running from worst to excellent, and uses the ratings to draw up an initial list of streets for asphalt overlay. That list then goes through a review that weighs coordination with other projects, rights of way, utilities, field inspections, pavement age, traffic and community impacts.

The pages give no average index for the network, no share of streets in any condition band, no survey year and no share of the network surveyed. Phoenix's index is therefore known here only as a scale and a method, and it is not compared with any other city's.

The department says asphalt ages in Phoenix by oxidation, as the oils in it evaporate and it grows brittle under wide temperature swings and traffic, and that its maintenance program aims to extend the life of asphalt to 25 to 30 years (target asphalt life)[^4]. That is an aim, not a measured pavement age.

## What residents reported

No count of residents' pothole reports to the city was found in the sources fetched. Such a count would show how often residents report, which depends on how readily people use the city's channels and how much they trust them; it would not measure the streets.

## Spending and repair performance

| Measure | Figure |
|---|---|
| Street repair and maintenance budget, fiscal years 2027 through 2031 | 70 million dollars per year[^1] |
| Typical yearly budget before the Transportation 2050 sales tax | 24 to 27 million dollars per year[^5] |
| Transportation 2050 funds for arterial and major collector streets | nearly 1 billion dollars[^6] |
| Accelerated pavement maintenance program, fiscal years 2019 and 2020 | 200 million dollars[^7] |

The programmed budget is funded from the Arizona highway user gas tax and the Transportation 2050 sales tax, a voter-approved tax that took effect at the start of 2016 for a term of 35 years. Before that tax, the department says, the yearly budget for street repair and maintenance was typically lower, though it names no years or budget documents for that range. The Transportation 2050 figure is a planned allocation over the life of the tax, for arterial and major collector streets only.

The City Council approved the accelerated program to deliver, in fiscal years 2019 and 2020, pavement maintenance that had been planned for 2019 through 2023, paid for by borrowing from future Transportation 2050 street revenues. It covers mill and overlay on some of the city's most worn major streets, while preservation treatments such as fog seal, crack seal and resurfacing continue on local streets. The page gives no miles treated.

All of these are budgeted or approved amounts, not audited spending, and none separates pothole patching from resurfacing. No pothole repair target, measured repair time, count of potholes filled or miles treated was found.

## What could not be found

- **A network condition figure.** No average index, condition distribution, survey year or share surveyed was found. The 2011 pavement condition report listed for this dossier returned "not found" when fetched.
- **Residents' reports.** No count of pothole reports was found. Such a count would not measure the streets.
- **Repair targets and times.** No pothole repair target or measured repair time was found.
- **Work completed.** No miles treated or potholes filled were found; the 2017 preservation fact sheet returned "not found", and the department's dashboard and story maps were not archived.
- **Audited spending.** No expenditure figure was found, and the City Auditor's street maintenance audit returned "not found".

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [62035b0](https://github.com/patwater/pothole-portolan-worker/tree/62035b0e665aa7f10121060e2c436c07ce10ca0d) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/cities/phoenix/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/cities/phoenix/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/scripts/extract_phoenix.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/scripts/assess_phoenix.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_phoenix.py` and `python3 -I scripts/assess_phoenix.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Pavement. <https://www.phoenix.gov/pavement>, retrieved 2026-12-24, archived copy [sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html).
- Pavement Condition Report (April 2011). <https://www.phoenix.gov:443/streetssite/Documents/Pavement%20Condition%20Report_Final-201104.pdf>, not retrieved (attempted 2026-12-24); see the section on what could not be found.
- Pavement Preservation Program fact sheet (2017). <https://www.phoenix.gov:443/streetssite/Documents/Pavement%20Preservation%20Program%20Fact%20Sheet-2017.pdf>, not retrieved (attempted 2026-12-24); see the section on what could not be found.
- Accelerated pavement maintenance. <https://www.phoenix.gov/administration/departments/streets/initiatives/pavement-maintenance/accelerated-pavement-maintenance.html>, retrieved 2026-12-24, archived copy [sources/a0254b58f6d6629f09de95d86ad927679744cc52921a2caa12cb7f0838f5a5d9.html](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/sources/a0254b58f6d6629f09de95d86ad927679744cc52921a2caa12cb7f0838f5a5d9.html).
- Pavement preservation program. <https://www.phoenix.gov/administration/departments/streets/initiatives/pavement-maintenance/pavement-preservation-program.html>, retrieved 2026-12-24, archived copy [sources/cc856279907825eb816569f921fce4bfef29408f1ec08f7bf3f2bdc5acaea8ea.html](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/sources/cc856279907825eb816569f921fce4bfef29408f1ec08f7bf3f2bdc5acaea8ea.html).
- Street Maintenance audit. <https://phoenix.gov/auditorsite/Documents/Street%20Maintenance.pdf>, not retrieved (attempted 2026-12-24); see the section on what could not be found.
## Version history

Version 1: first draft, queued for review.

[^1]: Phoenix's street repair and maintenance program is programmed to include 70 million dollars per year for fiscal years 2027 through 2031. Source: <https://www.phoenix.gov/pavement>, retrieved 2026-12-24. Archived copy: [sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html). Method: Read from the Pavement program budget paragraph of the pavement maintenance page; the pavement preservation page repeats it word for word. Caveats: As the Street Transportation Department's page read when it was archived in December 2026. A programmed budget, not money spent. The page says it is funded from the Arizona highway user gas tax and the Transportation 2050 sales tax, and it does not split pothole patching from resurfacing.

[^2]: Phoenix's Street Transportation Department describes a roadway network of more than 4,850 miles of public streets, as its pages read in 2026. Source: <https://www.phoenix.gov/pavement>, retrieved 2026-12-24. Archived copy: [sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html). Method: Read from the opening sentence of the pavement maintenance page; the pavement preservation and accelerated maintenance pages give the same figure. Caveats: As the Street Transportation Department's page read when it was archived in December 2026. A lower bound in centreline miles, not lane miles. It excludes private streets and state, county and freeway roads maintained by other agencies.

[^3]: Phoenix ranks streets for asphalt overlay by a pavement condition index rated from 0 to 100, worst to excellent, from data collected by its Automated Road Analyzer van. Source: <https://www.phoenix.gov/pavement>, retrieved 2026-12-24. Archived copy: [sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html). Method: Read from the pavement management paragraph of the pavement maintenance page; the preservation page repeats it. Caveats: As the Street Transportation Department's page read when it was archived in December 2026. The scale and method only: the page gives no network average or distribution. It says the van measures surface roughness, environmental stresses and structural condition, and that the initial overlay list then goes through a coordination review.

[^4]: Phoenix's Street Transportation Department says its maintenance program strives to extend the life of asphalt to 25 to 30 years, and even up to 40 years. Source: <https://www.phoenix.gov/pavement>, retrieved 2026-12-24. Archived copy: [sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html). Method: Read from the Pavement Life paragraph of the pavement maintenance page. Caveats: As the Street Transportation Department's page read when it was archived in December 2026. An aim, not a measured pavement age.

[^5]: Before the Transportation 2050 sales tax took effect on January 1, 2016, Phoenix's annual budget for street repair and maintenance was typically 24 to 27 million dollars, according to the Street Transportation Department. Source: <https://www.phoenix.gov/pavement>, retrieved 2026-12-24. Archived copy: [sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html). Method: Read from the sentence 'the annual budget for street repair and maintenance was typically between $24 - $27 million' on the pavement maintenance page; the preservation page repeats it. Caveats: As the Street Transportation Department's page read when it was archived in December 2026. A typical range stated by the department, with no years or budget documents named.

[^6]: Phoenix's Street Transportation Department says nearly 1 billion dollars of Transportation 2050 funds will be allocated to maintain the city's arterial and major collector streets over the 35-year sales tax that began in 2016. Source: <https://www.phoenix.gov/pavement>, retrieved 2026-12-24. Archived copy: [sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/sources/c92333eb946d9ad6f0dea2028984162fa56259faae587048976dba015a665713.html). Method: Read from the sentence 'Through T2050 nearly $1 billion from Transportation 2050 program funds will be allocated' on the pavement maintenance page; the term and start date are read from the sentence before it. Caveats: As the Street Transportation Department's page read when it was archived in December 2026. A rounded planned allocation over the life of the tax, not money spent, and for arterial and major collector streets only.

[^7]: The Phoenix City Council approved 200 million dollars to accelerate pavement maintenance that had been planned for 2019 through 2023, to be delivered in fiscal years 2019 and 2020. Source: <https://www.phoenix.gov/administration/departments/streets/initiatives/pavement-maintenance/accelerated-pavement-maintenance.html>, retrieved 2026-12-24. Archived copy: [sources/a0254b58f6d6629f09de95d86ad927679744cc52921a2caa12cb7f0838f5a5d9.html](https://github.com/patwater/pothole-portolan-worker/blob/62035b0e665aa7f10121060e2c436c07ce10ca0d/sources/a0254b58f6d6629f09de95d86ad927679744cc52921a2caa12cb7f0838f5a5d9.html). Method: Read from the accelerated pavement maintenance page ('approved $200 million to accelerate pavement maintenance projects'); the page's funding answer and the pavement maintenance page give the same amount. Caveats: As the Street Transportation Department's page read when it was archived in December 2026. An approved amount, borrowed from future Transportation 2050 street revenues, not a record of money spent. The page gives no lane miles or streets completed.

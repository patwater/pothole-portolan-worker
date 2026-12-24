---
slug: nairobi
city: Nairobi
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Nairobi: potholes and pavement condition

## Summary

Very little about Nairobi's potholes or pavement condition is published in a form that can be checked. This first dossier rests on a single archived source with usable figures, Nairobi City County's budget for the year July 2024 to June 2025 as submitted to the County Assembly. It allocates 11.04 percent of the county total budget[^1] to Mobility and Works, the department that looks after county roads among other things, and 23.26 percent of the county development budget[^2], the largest share of any department's capital spending.

No road condition survey for Nairobi, no count of pothole complaints and no repair performance figure was found. The budget's shilling amounts were read but are held back for now, as explained below. The main finding for Nairobi is what is missing, and the list near the end says where each missing figure might be found.

## Data regime

Nairobi has a sparse-data regime split between two kinds of road authority. Nairobi City County maintains most local streets through its Mobility and Works department. National agencies maintain the major roads, the Kenya Urban Roads Authority among them for urban trunk roads, funded from the national budget and the Road Maintenance Levy Fund, a fuel levy that the Kenya Roads Board shares out among the agencies and the counties. A pothole on one street and one on the next can therefore belong to different authorities, and the county budget says nothing about the national agencies' roads.

What is public is budget and audit material. The county's budget estimates are laid before the County Assembly each year. The Auditor-General reports each year on the Kenya Urban Roads Authority's accounts and on its share of the levy fund; the Parliament library lists those reports, but the report files themselves were not archived. The Kenya Roads Board publishes an annual public roads programme and a road sector investment plan, which may give road condition, but neither could be retrieved. No complaints channel that publishes counts of pothole reports was found. Press coverage is plentiful but is used here only as a lead, never as a source of figures.

## What the pavement survey measures

No measure of pavement condition for Nairobi was found. Press coverage describes a Kenya Roads Board value-for-money audit of levy-funded roads that rated the share of roads nationally in good, fair and poor condition, sampling roads across the country, but it does not break the figures out for Nairobi, and the report itself was not archived. A national figure is not a Nairobi figure unless the source says so, so none is given here. Whatever index such a survey uses, its name, scale, survey year and coverage must be recorded before it is used, and it must not be converted to a PCI.

## What residents reported

No count of pothole complaints or service requests for Nairobi was found. The county does not appear to publish its complaints as data, and no third-party channel with published counts turned up. If a count is found later, it will measure how much residents report, which depends on which channels exist, how far people trust them and who uses them. It will not measure road condition, and it must not be used to compare Nairobi with other cities.

## Spending and repair performance

The county's submitted budget for the year to June 2025 gives the Mobility and Works vote 11.04 percent of the county total budget[^1] and 23.26 percent of the county development budget[^2]. Development spending is the county's capital budget, and in this vote most of it goes to the Roads delivery unit, whose list of development projects names road construction, tarmacking, upgrading to bitumen standard and rehabilitation projects in wards across the city. The vote also covers storm water drainage, electrical engineering, building works, transport and traffic management, so its share is not a share spent on road maintenance. It is also a plan as submitted, not the budget the assembly approved and not money spent.

The same budget gives shilling amounts for the Mobility and Works vote, for its Roads delivery unit, and for the county's expected receipt from the Road Maintenance Levy Fund, which it budgets in full for levy-funded road projects. Those amounts were extracted and checked, but they are held back from this version because the publishing checks do not yet accept Kenya shillings as a currency. No figure for potholes repaired, kilometres maintained or repair times was found.

## What could not be found

- **Spending in shillings.** The Mobility and Works vote, the Roads delivery unit and the Road Maintenance Levy Fund receipt for the year to June 2025 were extracted, but they are held back until the publishing checks accept Kenya shillings; a proposal to accept other currencies is open.
- **Road condition.** No survey for Nairobi was archived. The Kenya Roads Board's annual public roads programme for the year to June 2025, its earlier programme summary and its road sector investment plan could not be retrieved, because the Board's site could not be reached on repeated tries. Its value-for-money audit of levy-funded roads, which press coverage cites for national condition shares, was not listed.
- **Audit findings.** The Auditor-General's reports on the Kenya Urban Roads Authority's levy fund account for the year to June 2023 and on the authority's own accounts for the year to June 2024 are listed in the Parliament library, but only the library's item pages were archived, not the reports.
- **The urban roads authority's accounts.** The financial statements for the year to June 2023 returned "not found" at the address listed.
- **Actual spending.** Only a submitted budget was archived. The approved budget and the Controller of Budget's reviews of how the county spent its budget would show what was actually spent on roads.
- **Complaints and repairs.** No count of pothole complaints, potholes repaired, kilometres maintained or repair times was found for the county or for the national agencies in Nairobi.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [0805cb5](https://github.com/patwater/pothole-portolan-worker/tree/0805cb5b010a29556798be22fc9c5fb1bf13e556) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/cities/nairobi/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/cities/nairobi/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/scripts/extract_nairobi.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/scripts/assess_nairobi.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_nairobi.py` and `python3 -I scripts/assess_nairobi.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Kenya Roads Board, Annual Public Roads Programme FY 2024/25. <https://krb.go.ke/our-downloads/aprp24-25.pdf>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Kenya Roads Board, Annual Public Roads Programme FY 2021/22, executive summary. <https://krb.go.ke/our-downloads/KRB%20APRP%202021-2022%20EXECUTIVE%20SUMMARY%20300821(Optimized).pdf>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Kenya Roads Board, Road Sector Investment Programme II. <https://krb.go.ke/our-downloads/Final%20RSIP%20II.pdf>, not retrieved (attempted 2026-12-21); see the section on what could not be found.
- Kenya Urban Roads Authority, financial statements FY 2022/23. <https://www.treasury.go.ke/wp-content/uploads/2024/09/Kenya-Urban-Roads-Authority-2022_2023.pdf>, not retrieved (attempted 2026-12-15); see the section on what could not be found.
- Report of the Auditor-General on the Road Maintenance Levy Fund, Kenya Urban Roads Authority, year ended 30 June 2023. <https://libraryir.parliament.go.ke/items/abf5e653-ee30-4b79-b9aa-a0688e5bc46a>, retrieved 2026-12-17, archived copy [sources/8265e661e9a8567e1092148a30731bde9ff67d2462283720695bcb1ac3dfb1ee.html](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/sources/8265e661e9a8567e1092148a30731bde9ff67d2462283720695bcb1ac3dfb1ee.html).
- Report of the Auditor-General on Kenya Urban Roads Authority, year ended 30 June 2024. <https://libraryir.parliament.go.ke/items/97030b8b-de87-4787-bd8e-3b725e759b72/full>, retrieved 2026-12-17, archived copy [sources/f19ba577ea09016b627e8f894d5a243b819c8e10b1b48231028bc89c80b99f4a.html](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/sources/f19ba577ea09016b627e8f894d5a243b819c8e10b1b48231028bc89c80b99f4a.html).
- Nairobi City County itemized budget estimates FY 2024/25. <https://nairobiassembly.go.ke/ncca/wp-content/uploads/paperlaid/2024/NAIROBI-CITY-COUNTY-ITEMIZED-BUDGET-ESTIMATES-FOR-FY-2024-2025.pdf>, retrieved 2026-12-15, archived copy [sources/ba35fa08cd6087de9fd6e527aae420cdf62843737e6b2ec12f2f6715d500d65e.pdf](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/sources/ba35fa08cd6087de9fd6e527aae420cdf62843737e6b2ec12f2f6715d500d65e.pdf).
- The Standard, Nairobi receives Sh415.8m to fix and build roads. <https://www.standardmedia.co.ke/business/amp/business-news/article/2001350408/nairobi-receives-sh4158m-to-fix-and-build-roads>, retrieved 2026-12-15, archived copy [sources/7c637318f0ae48b26e4901f2942384737a407f2d33b523f83baaa4b0e8c76d40.html](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/sources/7c637318f0ae48b26e4901f2942384737a407f2d33b523f83baaa4b0e8c76d40.html).
- Business Daily, Proportion of good roads rises to 60pc. <https://www.businessdailyafrica.com/bd/economy/proportion-of-good-roads-rises-to-60pc-3842656>, retrieved 2026-12-15, archived copy [sources/caef1376d3acc17919f2c1a5626e394a359bce3b50a2517eea3249f4e6c8763a.html](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/sources/caef1376d3acc17919f2c1a5626e394a359bce3b50a2517eea3249f4e6c8763a.html).
## Version history

Version 1: first draft, queued for review.

[^1]: Nairobi City County's submitted 2024/25 budget allocates 11.04 percent of its total budget to the Mobility and Works vote, which includes roads. Source: <https://nairobiassembly.go.ke/ncca/wp-content/uploads/paperlaid/2024/NAIROBI-CITY-COUNTY-ITEMIZED-BUDGET-ESTIMATES-FOR-FY-2024-2025.pdf>, retrieved 2026-12-15. Archived copy: [sources/ba35fa08cd6087de9fd6e527aae420cdf62843737e6b2ec12f2f6715d500d65e.pdf](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/sources/ba35fa08cd6087de9fd6e527aae420cdf62843737e6b2ec12f2f6715d500d65e.pdf). Method: Read from the '% of total' columns of the budget summary by votes in Nairobi City County's 2024/25 revenue and expenditure estimates as submitted to the County Assembly, row 5334000000 Mobility and Works (Total column); checked against the shilling figures in the same row and the county total row. Caveats: The Mobility and Works vote covers roads and storm water drainage, electrical engineering, building works, transport and traffic management, not road maintenance alone. Roads that the Kenya Urban Roads Authority maintains in Nairobi are funded nationally and are not in the county budget. The budget as submitted to the County Assembly in April 2024; the approved budget and actual spending may differ, and neither was archived. A share of a planned budget, not money spent.

[^2]: Nairobi City County's submitted 2024/25 budget allocates 23.26 percent of its development budget to the Mobility and Works vote, which includes roads. Source: <https://nairobiassembly.go.ke/ncca/wp-content/uploads/paperlaid/2024/NAIROBI-CITY-COUNTY-ITEMIZED-BUDGET-ESTIMATES-FOR-FY-2024-2025.pdf>, retrieved 2026-12-15. Archived copy: [sources/ba35fa08cd6087de9fd6e527aae420cdf62843737e6b2ec12f2f6715d500d65e.pdf](https://github.com/patwater/pothole-portolan-worker/blob/0805cb5b010a29556798be22fc9c5fb1bf13e556/sources/ba35fa08cd6087de9fd6e527aae420cdf62843737e6b2ec12f2f6715d500d65e.pdf). Method: Read from the '% of total' columns of the budget summary by votes in Nairobi City County's 2024/25 revenue and expenditure estimates as submitted to the County Assembly, row 5334000000 Mobility and Works (Devt column); checked against the shilling figures in the same row and the county total row. Caveats: same as note [^1].

# Santiago: working notes

Behavior: Scout, 2026-12-15. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-15 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Santiago is one of them.

## Data regime (appears to be)

A Chilean regime. Greater Santiago is split among many comunas, and the national public works and housing ministries may hold more pavement data than any one municipality; the Municipality of Santiago covers only the centre. Sources will be in Spanish. If that holds, Santiago tests a fragmented metropolis where the national level holds the data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | National pavement condition surveys covering urban roads | `measured_condition` |
| Spending | Paving programmes, possibly national | `spending` |
| Demand | Municipal reports, if published | `reported_demand` |
| Repair output | Paving programme works | `program_output` |

## Things to watch for in later behaviors

- **Boundary.** Record whether a figure covers the comuna of Santiago, the metropolitan region or a national programme.
- **Currency.** Peso spending claims are held under proposal 2026-12-13-001 until it is decided.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Which body publishes urban pavement condition for the metropolitan region?
2. Does the Municipality of Santiago publish any request data?

## Scout result (2026-12-15)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-15)

5 sources listed, found by web search only; no page was opened. Santiago is a region of many comunas; street paving is shared between the comunas and the national ministry through SERVIU, which just launched a pothole plan. No comuna-level request dataset or condition index turned up in this search.

## Extract result (2026-12-25)

Eight claims written and one held. Script: `scripts/extract_santiago.py`.

- **Chao Baches plan** (Minvu release, 28 October 2026). First-stage aim of more than a stated number of square metres of roadway, the number of comunas (five, all named: San Miguel, Estación Central, San Joaquín, Independencia, Quinta Normal), and a planned execution period in months, all `policy`. The works are milling and resurfacing by SERVIU Metropolitano's own crews and asphalt plant. Meganoticias' report of 29 October 2026 cross-checks every figure and adds none.
- **Held:** the plan's investment of $1.000 millones is in Chilean pesos and is held by extract_common under proposal 2026-12-13-001.
- **Communal paving law change** (Minvu release, 4 October 2018). The largest emergency repair a municipality may make without a SERVIU project, and the number of Metropolitan Region municipalities the Comptroller General sanctioned in January 2017 for repairing without SERVIU approval, both `policy`, both the ministry's account.
- **SERVIU Metropolitano manual** (2018, 471 pages). The recommended period from order to finished emergency mechanized patching, and the length of works above which IRI is measured with a laser profilometer (below it, a Hi-Lo straightedge on local roads), both `policy`. The manual sets methods (deflectometry, IRI by MERLIN, laser or Hi-Lo, visual inspection of cracking) but publishes no survey of the network.
- **SIEDU, as reported by El Mercurio** (29 April 2019, via vLex, opening paragraph only). The number of comunas with more than 65 percent of pavement in good condition out of the number analysed nationally, `measured_condition` with the index fields not stated. Journalism and national, so provisional.

Boundary: none of these figures is for the comuna of Santiago alone. The plan covers five other comunas, the law and the 2017 sanctions the region's municipalities, the manual SERVIU's works in the region, and SIEDU urban comunas across Chile.

## Leads for version 2

Not listed in sources.yaml in this run, so the city can go on to a draft; each is a lead for a later Discover.

1. SIEDU itself (the CNDU and INE indicator system): the pavement indicator by comuna, its definition of good condition and its survey year.
2. SERVIU Metropolitano or Minvu on what the Chao Baches first stage achieved, and its second ring of comunas for 2027 and 2028.
3. The Comptroller General's 2017 ruling on unauthorised municipal pothole repairs, and the text of the 2018 amendment to the communal paving law.
4. Municipal request data (the Municipality of Santiago or another comuna) with a pothole category, if any is published.

## Assess result (2026-12-25)

Script: `scripts/assess_santiago.py`, which reads the pages through html.parser lines and the manual as `pdftotext -raw` lines, taking each figure from a different sentence where the source repeats it (the plan's comunas by counting its five numbered intervention zones). All eight re-derive. Supported: the plan's area, comunas and period, and the manual's two figures. Provisional: the 2018 repair cap and the 2017 sanctions (the ministry's account of a law and a ruling not fetched) and the SIEDU figure (a newspaper's partial report of a national indicator). Units and periods match the sources.

## Draft result (2026-12-25)

`dossier.md` written from five supported and three provisional claims. It keeps the boundary plain (no figure is for the comuna of Santiago alone), places the SIEDU figure under condition as national and secondhand, and says that no request counts, repairs completed, achieved repair times or recordable spending were found; the peso investment is mentioned only as not recorded. The manual PDF was reviewed by hand for the personal-data check: it is a technical manual whose only names are the SERVIU professionals credited as chapter authors, none quoted.

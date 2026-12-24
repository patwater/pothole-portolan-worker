# Mexico City: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Mexico City is one of them.

## Data regime (appears to be)

A campaign-driven regime. The city government appears to run a large pothole programme with its own branding and counts of potholes filled, with citizen reports through a city service channel that may be published on the city's open data portal. Sources will be in Spanish. If that holds, Mexico City tests a regime where the main public number is a political campaign's output count.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Repair output | Counts of potholes filled under a city pothole programme | `program_output` |
| Demand | Citizen requests through the city's service channel, possibly on the open data portal | `reported_demand` |
| Condition | Any survey of the primary road network by the works secretariat | `measured_condition` |
| Spending | Budget for road maintenance by the works secretariat and the boroughs (alcaldías) | `spending` |
| Audit | Reports by the city's audit body on road works | depends on content |

## Things to watch for in later behaviors

- **Campaign counts.** A count announced by a campaign is a program_output claim with its definition recorded; never treat it as a measure of condition or demand.
- **Language and currency.** Record the Spanish term behind each figure; Mexican pesos, with no conversion unless a rate is cited.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Who runs the pothole programme, and how does it define a pothole filled?
2. Is there an open dataset of citizen requests with a pothole category?
3. Does any body survey road condition across the city?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-12)

Nine sources listed, found by web search only; no page was opened. Mexico City's published record is mostly programme announcements, not data. The one primary document found is the Secretaría de Obras y Servicios' page on maintaining the primary road network; INFO CDMX's open data diagnostics for 2023 and 2024 may say whether Locatel request data is published at all. The rest is press coverage of the Bachetón programmes, a 2025 INEGI perception finding and a report on repair times, listed so Fetch and Extract can trace the primary figures they cite. No open pothole request dataset turned up.

Open after this run: whether Locatel or the 311 line publishes request data; whether the Bachetón totals come from a government report; whether any condition survey of the primary network exists.

## Extract result (2026-12-24)

Fifteen claims written, all provisional, by `scripts/extract_mexico_city.py`. Every one comes from the press quoting the works secretariat (Sobse) or the head of government, because the one primary document listed, Sobse's paper on maintaining the primary road network, was unavailable after three fetch attempts.

- **Expansión, 28 January 2025.** The first Bachetón's goal (42,000 potholes in 56 colonias, launched 16 October 2024) and more than 42,000 attended by mid-January. The article prints "mediados de enero de 2024"; it was published 28 January 2025 and the programme began in October 2024, so the claim reads January 2025 and says so in its caveat.
- **Expansión, 1 July 2025.** Mega Bachetón: more than 170,000 attended on primary roads by the end of June, of 186,432 planned, called 94 percent; 217 primary roads worked in 120 days. 170,000 of 186,432 is about 91 percent, noted in the caveat. Not extracted: "122.6 toneladas de asfalto" used, which is implausibly small for 170,000 potholes (under a kilogram each) beside the 5,000 tonnes the September article says Sobse allocated; one of the two is likely misprinted.
- **Expansión, 4 September 2025.** The head of government's first report: 257,214 potholes attended from 5 October 2024 to 30 August 2025, over 1.02 million square metres; the Mega Bachetón goal as 183,000 (the July article says 186,432); 46 percent progress in May 2025; the night campaign's goal of 1,000 km of patching in 100 days; 250 km of resurfacing planned for 2025 and 2026.
- **Xataka México, 22 April 2026.** Cualli Ohtli resurfacing: 2.8 million square metres renewed, 80 percent of a 3.5 million square metre (250 linear km) goal, 224 km reached, 10,920 night shifts (52 fronts over 210 nights).
- **Held back (pesos).** Four spending claims are built in the script and held by extract_common until the kind_units check reads Mexican pesos as a currency (proposal 2026-12-13-001): 1,500 million pesos invested in the two Bachetón campaigns, 4,000 million for asphalt in 2026, 500 million for permanent patching and 1,000 million earmarked for the boroughs' secondary streets. Not built: the city's total public investment of 20,480 million pesos and the 200 million for road markings, which are not road maintenance figures.
- **Not extracted.** The INEGI ENSU perception figures (the share of residents in each borough who see potholes as a problem) are opinions from a sample survey: neither a measure of the pavement nor a count of requests, so no claim kind fits them. The ENSU tables themselves would be the source to archive. The INFO CDMX open data diagnostics for 2023 and 2024 describe open data practice, mention an AI classifier for Locatel reports and Sobse's open data micro-sites, and give no pothole or road figure.

**Wanted for a later version:** Sobse's primary network maintenance document (unavailable), the head of government's first report to Congress (1 September 2025), any Locatel or SUAC request dataset with a pothole category, any condition survey of the primary road network, the El Universal report on repair times (blocked by robots.txt) and the city's budget for road maintenance.

## Assess result (2026-12-24)

`scripts/assess_mexico_city.py` re-derived all 15 claims by a second path (each article through html.parser, one text node per line, with its own reading of Spanish numbers such as "257 mil 214"): none failed, none speculative. All 15 are kept provisional because every figure is the press reporting government statements, with no primary government document archived. The night-shift count was checked again as fronts times nights. The two Mega Bachetón goals (183,000 in the September article, 186,432 in the July article) both re-derive from their own articles; the difference is the sources', and the dossier should state both.

## Draft result (2026-12-24)

`dossier.md` written from all 16 claims, every one provisional. Before drafting, the extract script dropped "(goal)" from goal units so the rendered markers read cleanly, and added the 94 percent figure Sobse gave at the end of June as its own claim (`mx-mega-bacheton-progress-june-2025`) rather than typing it in prose; assess was re-run and re-derived it. The condition and demand sections say plainly that nothing was found. The four peso amounts are named in "What could not be found" as held back.

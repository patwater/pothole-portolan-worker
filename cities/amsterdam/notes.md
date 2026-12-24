# Amsterdam: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Amsterdam is one of them.

## Data regime (appears to be)

A Dutch open data regime. Amsterdam appears to publish public space reports (Meldingen openbare ruimte) through its open data or Signalen system, and Dutch road managers commonly grade pavement with the CROW inspection method. Sources will be in Dutch. If that holds, Amsterdam tests a city under a national inspection standard with open report data.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Public space reports with a road surface category | `reported_demand` |
| Condition | Pavement quality graded by a CROW-style visual inspection | `measured_condition` |
| Repair output | Maintenance works counts | `program_output` |
| Spending | Public space maintenance in the city budget | `spending` |

## Things to watch for in later behaviors

- **Currency.** Spending will be in euros; a euro spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Method.** If the CROW method is used, record the quality levels as the source names them, not as a PCI.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the reports dataset have a road surface or pothole category?
2. Is the CROW inspection result published for the city's streets?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

3 sources listed, found by web search only; no page was opened. Amsterdam was the thinnest search of this batch: the city's own data portal did not come back, only its page on the national catalog, the code of its Signalen reporting system, and one news lead on the maintenance backlog. A further Discover pass in Dutch on the city's own portal and council papers is needed. Open after this run: whether Amsterdam publishes its public space reports or any pavement condition measure at all.

## Extract result (2026-12-24)

Four claims written, all provisional, by `scripts/extract_amsterdam.py`; one held. Sources are in Dutch. None of the three archives is a pavement source.

- **data.overheid.nl catalog page.** 137 datasets from the city's catalog (the data owner facet agrees); 27 under traffic and 25 under space and infrastructure. Only the first results page was archived; none of its datasets is about pavement or public reports.
- **Binnenlands Bestuur, 8 February 2019.** Secondhand figures from the Commissie Civiele Constructies report: 850 traffic bridges, only a handful checked for structural safety; 200 km of quay walls, part in poor repair; the alderman's aim to inspect all bridges within eight years. The article writes eight and eleven as words. The eleven million a year for bridge inspections is a euro spending figure and was **held** by extract_common.run (proposal 2026-12-13-001), as expected. The article also mentions a 2015 report by the city's audit office (Rekenkamer) on bridge maintenance; not archived.
- **Signalen code page.** Confirms the reporting system (Signalen, which replaced MORA, Meldingen openbare ruimte Amsterdam) is open source; no report figures.
- **Not found:** any pavement condition measure, any count of public space reports about road surfaces, any road maintenance budget or repair output.

**Sources wished for, for a later Discover (in Dutch):** the city's own open data portal (data.amsterdam.nl) for Signalen report aggregates by category (wegen, verkeer, straatmeubilair; bestrating); the city's road management plan or beheerplan (onderhoudsplan wegen) and any CROW visual inspection (globale visuele inspectie) results; the Rekenkamer Amsterdam reports on maintenance of public space (2015 bridges report and later); the Commissie Civiele Constructies report itself; the city budget's maintenance backlog (achterstallig onderhoud) for roads.

## Assess result (2026-12-24)

`scripts/assess_amsterdam.py` re-derived all 4 claims through html.parser: 1 supported (the catalog's 137 datasets, matched by the data owner facet node), 3 kept provisional (the article's bridge, quay wall and inspection-pledge figures, which are journalism reporting a commission's findings about structures, not pavement). None speculative.

## Draft result (2026-12-24)

`dossier.md` written from all 4 claims. It is mostly a list of what is missing: no pavement condition, no report counts, no road spending or repair figures. The 2019 article's bridge and quay wall figures sit under Data regime, labelled as secondhand figures about structures, not the road surface.

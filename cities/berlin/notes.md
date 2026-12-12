# Berlin: working notes

Behavior: Scout, 2026-12-12. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-12 for a dozen more cities; Berlin is one of them.

## Data regime (appears to be)

A two-tier German regime. Main roads appear to sit with the state-level transport administration and other roads with the twelve districts, a systematic condition survey may be done under German methods, and the state audit court may have reported a road maintenance backlog. Sources will be in German. If that holds, Berlin tests a two-tier city-state and German condition methods.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Condition | A systematic condition survey and rating of the main road network | `measured_condition` |
| Backlog | A road maintenance backlog estimate, possibly from the state audit court | `backlog` |
| Spending | State and district road maintenance budgets | `spending` |
| Demand | Reports through the city's online complaint channel | `reported_demand` |
| Audit | State audit court reports on road maintenance | depends on content |

## Things to watch for in later behaviors

- **Two tiers.** Never add state and district figures unless a source does.
- **Language and currency.** Record the German term behind each figure; euros.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Who surveys road condition in Berlin, with what method and when?
2. What backlog has the state audit court reported?
3. Does any complaint channel publish counts?

## Scout result (2026-12-12)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

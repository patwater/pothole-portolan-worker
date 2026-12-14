# Madrid: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Madrid is one of them.

## Data regime (appears to be)

A Spanish open data regime. Madrid appears to publish notices from its Avisos Madrid system, with a category for paving, on its open data portal, and may report pavement condition through its paving plans. Sources will be in Spanish. If that holds, Madrid tests a second Spanish city with a different complaints system.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Avisos Madrid notices with a paving category | `reported_demand` |
| Condition | Any pavement condition survey behind the paving plans | `measured_condition` |
| Repair output | Streets or square metres repaved under the paving plans | `program_output` |
| Spending | Paving plans in the city budget | `spending` |

## Things to watch for in later behaviors

- **Currency.** Spending will be in euros; a euro spending claim is held until the publish check accepts its currency (proposal 2026-12-13-001).
- **Categories.** A paving category is broader than potholes; record the category as the data names it.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does Avisos Madrid separate potholes from other pavement defects?
2. Is there a condition survey behind the paving plans?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

6 sources listed, found by web search only; no page was opened. Madrid publishes its citizen reports (Avisa Madrid) as yearly open data files with field documentation and a category guide, and the transparency portal has an older two-year summary. No pavement condition report turned up. Open after this run: the pavement category codes and whether the city publishes a condition index.

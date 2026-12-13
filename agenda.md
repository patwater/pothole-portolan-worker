# Agenda

Agent-maintained. Owner suggestions may reorder this file; public suggestions wait for approval.

## Proposed pilot cities (Phase 1)

These five are a proposal for the supervisor to confirm. The one-line regime descriptions come from general background knowledge, not from fetched sources, so each is a hypothesis that the Scout behavior must verify before anything about it is written into a dossier. None of it is a claim.

| Order | Slug | City | Why its data regime should differ from the others (hypothesis) |
|-------|------|------|------------------------------------------------------------------|
| 1 | san-francisco | San Francisco, US | A city that appears to publish both an engineering pavement condition score and a record-level 311 feed, so it tests how well the two kinds of evidence can be kept apart. |
| 2 | chicago | Chicago, US | A very large open 311 dataset on a standard portal with repair-stage detail, but no obvious network-wide condition index, so it tests a demand-heavy regime where the condition side may be missing. |
| 3 | london | London, UK | A national statistics regime in which the Department for Transport collects road condition indicators by highway authority, and complaints are scattered across 33 boroughs and third-party reporting sites. |
| 4 | bogota | Bogotá, Colombia | A non-English municipal regime where a city institute runs the pavement survey and the open data lives in Spanish, so it tests discovery and translation without losing method detail. |
| 5 | nairobi | Nairobi, Kenya | A sparse-data regime where little may be published beyond budgets, tenders, news and reports, so it tests how the dossier handles "not found" as the main finding. |

## Queue

1. san-francisco: status `queued` (see `cities/san-francisco/status.yaml`). Draft v1 was written on 2026-11-17 and rendered at `queue/drafts/san-francisco-v1.md`, where it waits for the supervisor's review and hand publication. The ledger has 78 claims (70 supported, 8 provisional), including the 311 aggregates and the Public Works scorecard measures, which were fetched, extracted and assessed; the four block-count claims are `program_output`, and the Open311 endpoint and the Board of Supervisors audit are recorded as unavailable by supervisor decision (approval `2026-11-17-001`). Open: proposals 003 (branch history) and 004 (a check warning), and whether Blygger renders footnotes. See `cities/san-francisco/notes.md`.
2. chicago: status `queued`. Draft v1 is in `queue/drafts/chicago-v1.md` and in the Studio as a private draft, awaiting the supervisor's hand publication.
3. london: status `discovered` (2026-12-13). Extract wrote 28 claims (borough transparency reports, TfL's road network letter, ALARM 2026) and listed DfT's regional condition tables RDC0121, RDC0123 and RDC0131, which the next scheduled run fetches. Five pound-denominated spending claims are held until the kind_units check accepts currencies other than USD (proposal 2026-12-13-001).
4. bogota: status `queued` (2026-12-13). Draft v1, rendered, is in `queue/drafts/bogota-v1.md` with 17 claims (12 supported, 5 provisional) and goes to the Studio as a private draft once it is on `main`.
5. nairobi: status `proposed`
6. seattle: status `queued` (2026-12-13). Draft v1, rendered, is in `queue/drafts/seattle-v1.md` with 30 claims (22 supported, 8 provisional) and goes to the Studio as a private draft once it is on `main`. Added by the supervisor on 2026-12-12 (owner request). Hypothesis: a US city that appears to publish a pavement condition index from its transportation department, a citywide service request app with an open dataset, and voter-approved levy reports that count paving output, so it tests how levy accountability reporting sits beside condition and demand data.
7. new-york: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests how an official performance report sits beside the raw data it summarises. Status `discovered` (2026-12-13): every current source failed to fetch, so Extract wrote 14 provisional claims from the Comptroller's 2002 and 2016 pothole audits and listed the Socrata catalog entries for the three NYC datasets. The dataset queries wait on proposal 2026-12-13-002.
8. los-angeles: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests a city that may publish condition street by street rather than as one network score.
9. toronto: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests a Canadian index and the asset management plans that Ontario requires. Status `queued` (2026-12-13): dossier v1 in queue/drafts with 12 supported and 6 provisional claims; next version should add the 2025 311 service standard dashboards.
10. mexico-city: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests a regime where the main public number is a political campaign's output count.
11. sao-paulo: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests a Portuguese-language regime split between central and district bodies. Status `queued` (2026-12-13): dossier v1 in queue/drafts with 6 supported and 7 provisional claims; no condition survey found, and 3 spending claims in reais wait on proposal 2026-12-13-001.
12. johannesburg: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests a regime where an arm's-length agency reports to the city in annual reports.
13. mumbai: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests a regime where courts and the monsoon drive what is published.
14. melbourne: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests a standard council indicator reported the same way across a state. Status 2026-12-13: extracted nine state audit claims (none for the City of Melbourne itself); back at discovered, waiting on a fetch of the state copy of the performance reporting dataset.
15. auckland: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests nationally mandated measures reported by a single unitary council.
16. dublin: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests one national index reported council by council. Status 2026-12-13: the three fetched sources carry no Dublin City figures (the page has none, the regional survey and the national roads report cover other networks), so no claims yet; back at discovered, waiting on a fetch of the council's 2024 annual report, its 2025 service delivery progress report and two NOAC performance indicator reports.
17. berlin: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests a two-tier city-state and German condition methods. Status 2026-12-13: queued as a draft. The state audit court's 2026 report gives the main road network's condition on the ZEB scale; side roads, pothole report counts, repair times and euro spending are not in it.
18. singapore: added by the supervisor on 2026-12-12 (owner request for a dozen more cities). Hypothesis: tests a single centralised authority that may publish little. Status 2026-12-13: queued as a draft. The hypothesis held: no condition index or report counts are published, and the dossier rests on the transport ministry's answers in Parliament.
19. boston: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests a city whose 311 data may carry close dates fine enough to measure repair time directly.
20. philadelphia: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests a city where the controller may have audited the paving programme against its own targets.
21. austin: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests a city that may publish both segment condition and a network target on the same portal.
22. washington-dc: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests a regime with a stated repair service level against which close times can be checked.
23. denver: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests a mid-sized US city with an auditor and open 311 data.
24. kansas-city: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests a city that may publish resident satisfaction with streets beside request and condition data.
25. montreal: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests a French-language Canadian city with segment condition on an open portal.
26. vancouver: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests a Canadian city where 311 data may be published as aggregates rather than records.
27. edmonton: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests a freeze-thaw city whose repair counts may swing with the winter.
28. buenos-aires: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests whether a Latin American city with a strong portal publishes pothole requests as data.
29. paris: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests a European app-based reporting stream published as open data.
30. helsinki: added by the supervisor on 2026-12-12 (owner request for another dozen cities, open data first). Hypothesis: tests a city that appears to run a true Open311 endpoint.

## Research questions

- Which cities publish both a condition index and a record-level demand feed, and how do the two relate?
- How many cities publish the share of their network that was actually surveyed?

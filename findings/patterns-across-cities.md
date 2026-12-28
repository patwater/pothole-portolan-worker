---
slug: patterns-across-cities
title: "Seventy-eight cities later: what the public pothole record shows, and where it runs thin"
version: 2
drafted: 2026-12-28
kind: cross-city finding
---
# Seventy-eight cities later: what the public pothole record shows, and where it runs thin

<!--
Cross-city finding, drafted 2026-12-25. Every city figure is a {{claim:<city>/<id>}} marker that
scripts/render_finding.py resolves from that city's ledger. Counts across cities were computed from
the 78 cities/<slug>/claims.yaml and sources.yaml files that have a queued v1 draft, at the commit
that added this file. Each pattern states what would show it wrong (CLAUDE.md, Induct).
-->

Pothole Portolan has now drafted a dossier for 78 cities on six continents. Behind those dossiers sit 1,169 claims in the city ledgers, of which 640 are supported and 529 provisional, and 757 sources listed by the research funnel, of which 553 were fetched and archived. This post steps back from the city-by-city work and asks what the record as a whole shows. It is a reading of what this project could fetch and archive, which is narrower than what cities publish, and the section at the end says where that gap matters most.

Two rules from the dossiers carry over. A count of residents' reports measures how much people report, not the state of the road, so no city is ranked on it. And condition indices differ by method and scale, so no index is compared with another unless a published crosswalk is cited, and none was found.

## 1. Most cities do not publish a measure of the pavement that could be reached

Only 35 of the 78 ledgers hold any measured condition figure at all. The rest either publish none that the funnel found, or describe a survey whose results were not in any archived source. Minneapolis is the clearest case of the second kind: its public works department surveys the city with a data collection van on a cycle of {{claim:minneapolis/mpls-pavement-survey-cycle}}, yet no archived page gives the index, its scale or a single result. Nashville's transportation department reports {{claim:nashville/nash-oci-network-reevaluated-yearly}}, and Phoenix rates its streets on a pavement condition index ({{claim:phoenix/phx-pci-scale}}), yet neither city's network reading was found. These cities describe their method in public, but their readings were not in any source the funnel could reach. Stockholm is the starker case: its city audit office found that an annual condition assessment of the streets was {{claim:stockholm/sthlm-annual-street-condition-assessment-2023}} in 2023.

A further group of the 35 hold only a secondhand figure. Denver's index of {{claim:denver/denver-pci-capa-2025}} comes from a trade association's survey of local agencies. New Orleans's {{claim:new-orleans/nola-streets-poor-or-very-poor-2016}} comes from an Inspector General's account of a 2016 city analysis. Santiago's only figure is a newspaper's 2019 account of a national indicator system, which counted {{claim:santiago/scl-siedu-comunas-over-65pc-good}} out of 117 analysed. Berlin's comes through the state audit court, and Melbourne's through the state auditor and about state roads.

**What would show this wrong:** finding, for most of the 43 cities without a figure, a published network condition result at an address the funnel could have fetched. That would mean the gap is in discovery, not in what cities publish.

## 2. A condition number seldom says how much of the network it covers

Where a city does publish a condition figure, it rarely says what share of the network the figure rests on, and where it does, the share can be small. Dublin rated {{claim:dublin/dub-local-primary-psci-rated-2024}} in two years but only {{claim:dublin/dub-local-tertiary-psci-rated-2024}} in five. Berlin's audit court found that {{claim:berlin/berlin-roads-not-condition-rated-2025}} had no condition rating. Boston's mean of {{claim:boston/bos-pci-mean-inspected-2022}} is an unweighted average of the segments inspected that year, which were about a third of the city's segments. Sacramento combines segments inspected in different years and says no inspection was done in 2023, when its figure was projected. Coverage and age trade off: Salt Lake City's 2017 survey rated almost every centerline mile and found an index of {{claim:salt-lake-city/slc-oci-network-2017}}, but no newer survey was found, and Hamilton's index of {{claim:hamilton/hamilton-oci-network-2021}} is a 2019 assessment modelled forward two years.

The indices themselves come in more than a dozen families across the 35 cities: PCI under ASTM D6433, PCI under the San Francisco Bay Area's MTC method, Ireland's PSCI, Ontario's PQI, Germany's ZEB grades, letter grades in Austin, a one-to-five condition scale in Sydney, ride-quality shares in Auckland and Seoul's own index among them. Even within one family, cities publish competing headline numbers. Cincinnati's consultant report gives {{claim:cincinnati/cin-network-pci-2025}} while the city's own page gives {{claim:cincinnati/cin-page-overall-pci}}. Sydney's adopted strategy put {{claim:sydney/syd-road-pavement-satisfactory-2022}} in satisfactory condition, and its draft 2026 strategy puts {{claim:sydney/syd-roads-condition-4-share-2025}} in condition 4 against a target of under {{claim:sydney/syd-roads-condition-4-target}}, with no reconciliation between the two documents.

**What would show this wrong:** a set of the 20 cities that, on a closer look, state the share surveyed and the survey year for their latest figure in the same document as the figure.

## 3. Promises about repair speed are more common than records of keeping them

Repair targets are easy to find. Taipei's hotline rules allow {{claim:taipei/tpe-pothole-emergency-repair-limit}} for an emergency pothole repair, San Francisco aims for {{claim:san-francisco/sf-pothole-response-target-72h}}, Philadelphia states a standard of {{claim:philadelphia/philly-pothole-repair-standard}}, and Toronto aims to make {{claim:toronto/tor-potholes-made-safe-4-days-target}} safe within four days. Only 15 of the 78 ledgers hold any measured response time, and where the measurement exists it often sits well below the promise. Toronto reached {{claim:toronto/tor-potholes-made-safe-4-days-2023}} in 2023. Barcelona's charter promises 90 percent of priority paving works within 45 days, and it managed {{claim:barcelona/bcn-paving-level1-within-45-days-2022}} in 2022. San Francisco's monthly figure fell to {{claim:san-francisco/sf-pothole-response-72h-2026-07}} in July 2026. Seattle is the clearest case of a city meeting its own promise, with {{claim:seattle/sea-pothole-72h-share-2025}} within 72 hours against a levy commitment of {{claim:seattle/sea-pothole-72h-target}}. Hamilton reports {{claim:hamilton/hamilton-potholes-repaired-to-mms}}, measured against Ontario's provincial minimum maintenance standards. Columbus's own pothole page claims {{claim:columbus/cbus-potholes-filled-within-3-days}}, but publishes no period or data behind the figure.

Philadelphia shows why one number is not enough. The City Controller found {{claim:philadelphia/philly-potholes-repaired-within-standard-2015-2016}} in 2015 and 2016, yet the city's own 311 data gives a median of {{claim:philadelphia/philly-311-street-defect-median-days-to-close-2025}} for street defect requests made in 2025. The two measure different things, a pothole filled and a request closed, and the request category is wider than potholes, so neither contradicts the other. Together they show how much the answer depends on what is timed.

**What would show this wrong:** finding measured on-time shares, published by the cities themselves, for most of the cities that state a target, so that the gap is the funnel's reach and not the cities' reporting.

## 4. Crews fill far more potholes than residents report

Where a city publishes both repairs and reports, the repairs dwarf the reports. Edmonton's crews recorded {{claim:edmonton/edm-potholes-filled-2024}} in 2024, against {{claim:edmonton/edm-311-pothole-reports-2024}}. Houston's crews, working their own rounds, filled {{claim:houston/hou-potholes-filled-proactive-2018}} in 2018, against {{claim:houston/hou-311-pothole-requests-2018}} through 311. Singapore says {{claim:singapore/sg-potholes-detected-by-inspection-2024}}. Calgary's crews logged {{claim:calgary/cal-potholes-repaired-2024}} in 2024, against {{claim:calgary/cal-pothole-requests-2024}}. Chicago's {{claim:chicago/chi-311-pothole-requests-2025}} in 2025 fall to {{claim:chicago/chi-311-pothole-requests-nondup-2025}} once the city's own duplicate flag is applied.

The point is not that resident reports are useless. They show where people notice and bother to report, which is worth knowing. But they are a small and uneven sample of the potholes that crews find, and they rise and fall with app adoption, trust and the weather as much as with the roads. This is the strongest reason the project never ranks cities on 311 counts.

**What would show this wrong:** several cities where resident reports are the main way potholes are found, with published repair counts close to report counts.

## 5. Money is published as need and plan far more than as spending

Twenty-seven ledgers hold any spending figure, and most of those figures are budgets, plans or estimates of need rather than audited spending. Sacramento sets out the gap plainly: an unfunded backlog of {{claim:sacramento/sac-backlog-2025}}, expected funding of {{claim:sacramento/sac-paving-funding-2025}}, and an estimated need of {{claim:sacramento/sac-need-hold-pci-2025}} just to hold its index of {{claim:sacramento/sac-network-pci-2025}} steady, against a goal of {{claim:sacramento/sac-pci-goal}}. Portland's 2025 asset report puts the need at {{claim:portland/pdx-pavement-need-annual-2025}} against an allocation of {{claim:portland/pdx-pavement-allocation-annual-2025}}. Few cities report what was actually spent on streets in a given year.

All the written spending claims are in dollar currencies. That is an artefact of this project, not of the cities: the publishing check does not yet accept euros, pounds, pesos, rand, rupees and other currencies, so spending figures in those units are held back until the supervisor decides the open proposal on currency units. Vienna, London, Dublin, Mumbai, Mexico City, São Paulo, Santiago, Glasgow, Edinburgh, Leeds, Munich, Rome, Cork, Medellín and Lima all have money figures waiting on that decision.

**What would show this wrong:** finding that most of the cities publish yearly actual street maintenance spending in a document the funnel could reach.

## 6. The richest records are council reports, not open data portals

The cities with the fullest dossiers, such as Sacramento, San Diego, Cincinnati, Ottawa and San Francisco, mostly publish long PDF reports written for their councils: pavement condition reports, asset management plans and audits. Several cities with strong open data reputations ended up thin, because their portals render by script, refuse unknown bots or answered with dead links. Of the 203 sources the funnel could not fetch, about 124 failed at robots.txt, either because the site disallowed the project's honest user agent or because the robots.txt file itself answered with an error, about 32 more were refused outright, and about 45 were dead links. Montreal, Vancouver and Helsinki all list condition surveys or request datasets that the funnel could see in a catalogue but could not read. In the newest batch the pattern hardened: Wellington, Raleigh, Manchester and San Jose turned the fetcher away on every page of their own sites, so their dossiers rest on national, regional or press sources, and Manchester has no dossier at all yet.

**What would show this wrong:** the thin portal cities turning out to have little more to offer once their datasets are read, so that the portal's refusal cost nothing.

## 7. Old numbers stay on new pages

A page's last-updated date says little about its figures. New Orleans's pothole page was updated in 2026 but its yearly series stops at {{claim:new-orleans/nola-potholes-filled-2016}} in 2016. Houston's request counts come from a department summary of early 2019. New York's measured repair times come from audits of fiscal 2015, and Seattle's arterial condition series ends in 2018. A reader who sees a figure on a current city page should check the year in its footnote before treating it as current.

**What would show this wrong:** a sample of current city pages in which most figures carry the current or previous year.

## 8. Finding the right city is itself a step that can fail

City names repeat, and a search can match the wrong place. Louisville's first source list mixed in five documents from Louisville, Colorado, a much smaller city, before the Extract step caught them and they were removed. Cork's searches kept returning Cork County Council, a separate authority, and Lima's metropolitan municipality shares the field with 43 district municipalities. The dossiers can only be as right as the source list, which is why each claim names its publisher and each dossier lists every source it tried.

**What would show this wrong:** a review of the source lists that finds no other misattributed publisher among the 78 cities.

## Where this reading is thin

These patterns describe what Pothole Portolan archived, so they inherit its limits.

- **Reach.** The funnel honours robots.txt and identifies itself honestly, so a site that turns bots away is under-represented, and the cities that block bots are not a random sample.
- **Discovery.** Sources were found by web search and from city sites. A figure published somewhere unexpected, or only in a language the search did not reach, may exist and be missing here.
- **Secondhand figures.** Some cities are known only through audits, trade associations, parliament answers or the press. Those claims are provisional, and a pattern that leans on them is weaker.
- **Small numbers.** Seventy-eight cities is not a sample of the world's cities, and the list leans toward North America, Europe and Australia. The counts above describe these 78 and nothing wider.
- **Uneven depth.** A handful of cities hold a large share of the claims, while 15 dossiers rest on three claims or fewer. A city with one claim says more about what could be reached than about the city.

Each pattern above names the evidence that would overturn it. The most useful correction a reader can send is a link to a published figure the funnel missed.

## Version history

Version 1 (2026-12-25) covered 52 cities. Version 2 (2026-12-28) adds 26 more, updates every count, adds examples from Stockholm, Salt Lake City, Hamilton, Columbus, Calgary and Portland, and adds the eighth pattern on misattributed sources.

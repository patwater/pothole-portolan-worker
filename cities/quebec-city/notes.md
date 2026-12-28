# Quebec City, Quebec: working notes

Behavior: Scout, 2026-12-27. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-27 for more cities; Quebec City is one of them.

## Data regime (appears to be)

A French-language municipal regime with an open data portal and a provincial asset framework. The Ville de Québec appears to publish an open data catalogue (Données Québec is the provincial host), to take pothole reports (nids-de-poule) through its 311-style line and online request service, and to describe a yearly road repair programme in its three-year capital plan (programme triennal d'immobilisations, PTI). The city's auditor general (vérificateur général de la Ville de Québec) may have audited road maintenance or asset management. Quebec municipalities file asset management or infrastructure intervention plans with the provincial ministry, which may give a condition rating on a provincial scale. If that holds, Quebec City tests a harsh freeze-thaw city whose sources are in French and whose condition figure may come from a provincial plan rather than a stand-alone city report.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Pothole requests to the city's request line | `reported_demand` |
| Output | Potholes filled, kilometres repaved | `program_output` |
| Spending | Road lines in the PTI and the operating budget | `spending` |
| Condition | A road condition rating in a city or provincial plan | `measured_condition` |
| Oversight | Reports of the city's auditor general | `policy`, `response_time` |

## Things to watch for in later behaviors

- **Language.** Most sources will be in French. Keep the source's own terms (nids-de-poule, chaussée, réfection, indice) in notes and quote figures as given; translate in the dossier only.
- **Units and decimals.** Figures use a decimal comma and may give tonnes of asphalt or square metres rather than counts; record units as stated.
- **Capital plan is not spending.** A PTI is a plan over three years; record the plan period and whether a figure is planned or spent.
- **Outputs are not condition.** Potholes filled and kilometres repaved are `program_output`.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request datasets can hold addresses and free text. Rule 7 applies: aggregates only, and no row download of requests may be listed.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any page or dataset name in this file is a guess until Discover confirms it.

## Open questions for Discover and Fetch

1. Does the city publish a road condition index, and on which scale?
2. Does the open data catalogue hold pothole requests or repairs, and is there a summary page rather than rows?
3. Has the city's auditor general reported on road maintenance?

## Scout result (2026-12-27)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-27)

11 sources listed, found by web search only; no page was opened. All are in French. Demand: two city statistics pages of residents' requests, by season and by neighbourhood, which look like aggregate counts by type. Repair: the city's pothole page and the street works hub. Spending: the capital plan (PTI) page, the detailed 2027 budget and the 2027 budget profile, and the city's brief to the provincial pre-budget consultation. Oversight: the auditor general's 2025 report and the list of the auditor general's reports. Perception: the spring 2026 satisfaction survey.

Thin spots. No city road condition index or pavement management report turned up; the province's road condition reports (bilan des chaussées) cover the provincial network, not city streets, and were not listed. The provincial guide for local road intervention plans (PIIRL) concerns smaller municipalities' local roads and was not listed. The pothole datasets on Données Québec that came up are Montreal's (dataset names beginning vmtl), not Quebec City's, and were not listed; one dataset with the same title (id 944e3221) is of unconfirmed publisher and was left out. Whether the auditor general has ever covered streets is unconfirmed.

Open after this run: whether the request statistics pages give pothole counts by year; whether the budget or PTI states a road condition figure, an infrastructure deficit or a repair target; whether an auditor general report covers roads.

## Extract result (2026-12-28)

Six claims. Script: `scripts/extract_quebec_city.py`.

- **Roadway inventory, value and needs (the 2026 asset portrait).** The length of roadway (chaussée) in the inventory, checked against the 2027 detailed budget's figure for the 2025 inventory; its replacement value (policy) and its ten-year investment needs (backlog), each the same in the portrait's summary table and the engineering department's table, in millions of Canadian dollars.
- **Inspection method (policy).** The portrait says roadway, sidewalk and cycle network condition rests on periodic inspections every three to five years, rating cracking, rutting, structural capacity and ride comfort. It publishes no index, score or share of roadway by condition.
- **Paving increase (spending).** The 2027 budget's increase for more roadway paving and sidewalk repair, in Canadian dollars.
- **311 volume (reported demand).** More than a thousand telephone requests and more than seven hundred email requests a day, all subjects.

Not written:

- **No pothole count.** The two pages of residents' requests by season and by neighbourhood describe a summary of the subjects that draw the most requests over three years, but the summaries themselves (likely dashboards) were not archived.
- **The spring 2026 satisfaction survey** scores residents' satisfaction with pothole repair; opinion is neither condition nor requests, so no figure is taken.
- **The pre-budget brief** gives the city's ten-year maintenance need and investment gap for all assets together, not for roads. The capital plan page and the detailed budget's ten-year plan group road rehabilitation with bridges and water works.
- **The auditor general's 2025 report** and the list of the auditor general's reports show no audit of streets.

## Leads for version 2

These are leads only; none was listed or fetched in this run.

- The summaries behind the two request statistics pages, for a yearly count of pothole requests to 311.
- The city's 2025 infrastructure inventory (bilan des infrastructures 2025) of the engineering department, which may give roadway condition by class.
- The operating budget line for roadway repair (réparation et entretien des chaussées) in the public works budget.

## Assess result (2026-12-28)

Script: `scripts/assess_quebec_city.py`. All six claims re-derive from `pdftotext -raw` lines (each table row is one line) and the html.parser text of the 311 page. The roadway length equals the budget's 2025 inventory line, the value and needs agree between Tables 2 and 6, and the paving increase appears twice in the budget with the same amount. All six are supported: each is the city's own publication, read directly. Their caveats carry the limits (no condition index; the 311 volume covers all subjects).

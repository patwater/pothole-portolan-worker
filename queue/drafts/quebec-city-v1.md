---
slug: quebec-city
city: Quebec City
version: 1
drafted: 2026-12-28
ledger: claims.yaml
---
# Quebec City: potholes and pavement condition

## Summary

Quebec City inspects its roadway and values it as an asset, but it publishes no condition score in the sources this project archived. Its 2026 asset portrait lists 2,410.7 km of roadway[^1] and estimates the investment that roadway needs over ten years at 1,167.9 million Canadian dollars[^2]. No count of pothole requests, no repair target and no repair time was found.

Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. The sources are in French; the methods are given in English. What the sources do not say is listed near the end.

## Data regime

Quebec City's regime is municipal asset management without a published condition index. The city has taken stock of its assets in a periodic inventory (bilan des actifs), most recently in 2025, and updates it each year in an asset portrait published with the budget. The engineering department manages roadway under the principles of the ISO 55000 asset management standard, and the public works department repairs and maintains roadways, sidewalks and cycle paths. Highways and their ramps inside the city are maintained by the provincial transport ministry, not by the city.

Residents report potholes through 311, by telephone or with an online request form, and may claim for damage caused by a pothole, which the city's legal department reviews under the province's Cities and Towns Act. The city publishes pages on residents' requests to 311 by season and by neighbourhood, but the summaries behind them were not archived.

## What the pavement survey measures

The asset portrait says the condition of roadway, sidewalks and the cycle network rests on 3 to 5 years between periodic roadway inspections[^3]. For roadway the criteria are cracking, rutting, structural capacity and ride comfort. The portrait does not name an index, give a score or a share of roadway by condition, or say when each part of the network was last inspected, so no measured condition can be reported here.

What the portrait does give is the roadway's size and value. It lists 2,410.7 km of roadway[^1], the same length the 2027 budget gives for the 2025 inventory, without saying whether that is centreline or lane length. It puts the roadway's replacement value at 5,092.5 million Canadian dollars[^4], estimated from industry unit costs and indexed to 2026. These are measures of the asset's extent and cost, not of its condition.

## What residents reported

No count of pothole requests was found. The city's 311 statistics page says the service receives more than 1,000 telephone requests a day (all subjects)[^5], along with several hundred email requests, on every subject from potholes to street lights. Those counts measure how much residents ask for, which depends on how readily people use 311, how much they trust it and who lives where. They are not a measure of road condition, and they must not be used to compare Quebec City with other cities.

The city's spring 2026 satisfaction survey asks residents to score pothole repair. That is opinion, neither a measure of the pavement nor a count of requests, so no figure from it is given here.

## Spending and repair performance

The asset portrait estimates the roadway's investment needs over ten years at 1,167.9 million Canadian dollars[^2]. The figure combines two estimates the portrait defines: the renewal of roadway that will reach the end of its life within ten years, projected from its present state on theoretical deterioration curves, and the accumulated maintenance deficit on roadway that is already worn out. It is a need estimate, not money budgeted or spent.

The 2027 budget adds 1,000,000 Canadian dollars[^6] to the operating budget for more roadway paving and sidewalk repair. That is an increase over the previous year, not the whole paving budget, which the archived pages do not give. The city's pothole page says it tries to prevent potholes through planned planing and paving, which it says extends a roadway's life, but it gives no count of potholes repaired.

## What could not be found

- **A condition index.** The asset portrait describes periodic roadway inspections and their criteria but publishes no index, score or share of roadway by condition.
- **Pothole requests.** The summaries of 311 requests by season and by neighbourhood, which may count pothole requests, were not archived. Such counts would not measure road condition.
- **Repair target and repair times.** No target or measured time for repairing a pothole was found.
- **Repair output.** No count of potholes repaired or tonnes of asphalt used was found.
- **The paving budget itself.** Only the 2027 increase was found; the whole operating line for roadway repair was not.
- **Roads in the city's funding brief.** The city's brief to the provincial pre-budget consultation gives a ten-year need and investment gap for all its assets together, not for roads, and so is not used.
- **An audit.** The auditor general's 2025 report and the list of the auditor general's reports show no audit of streets.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [1ffeb42](https://github.com/patwater/pothole-portolan-worker/tree/1ffeb42a56aef719cc7370e52a7ce5fa689437c2) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/cities/quebec-city/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/cities/quebec-city/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/scripts/extract_quebec_city.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/scripts/assess_quebec_city.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_quebec_city.py` and `python3 -I scripts/assess_quebec_city.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Nids-de-poule (pothole page). <https://www.ville.quebec.qc.ca/citoyens/travaux_entretien_rues/nids_poule/index.aspx>, retrieved 2026-12-28, archived copy [sources/25bd383640f8f96fb0ab58be75370f3f1210a84e2b23be1ef5c85c988cc4d20b.html](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/25bd383640f8f96fb0ab58be75370f3f1210a84e2b23be1ef5c85c988cc4d20b.html).
- Travaux et entretien des rues. <https://www.ville.quebec.qc.ca/citoyens/travaux_entretien_rues/index.aspx>, retrieved 2026-12-28, archived copy [sources/b37ee20da1a88d97a4ab5203b6b0c2927fd59b3c87e35054625830a0899a93ce.html](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/b37ee20da1a88d97a4ab5203b6b0c2927fd59b3c87e35054625830a0899a93ce.html).
- Demandes des citoyens par saison. <https://www.ville.quebec.qc.ca/apropos/acces-information/rapports-statistiques/demandes-citoyens.aspx>, retrieved 2026-12-28, archived copy [sources/447e65f4af779b828abfc35c16828ecdfd31b683f740666f0e37e171e6948985.html](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/447e65f4af779b828abfc35c16828ecdfd31b683f740666f0e37e171e6948985.html).
- Demandes des citoyens par quartier. <https://www.ville.quebec.qc.ca/apropos/acces-information/rapports-statistiques/demandes-citoyens-quartier.aspx>, retrieved 2026-12-28, archived copy [sources/2b1de5c1a90f3734a5ffb11b428eb71d78c4528964e768eeb9f2512ebe1babfd.html](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/2b1de5c1a90f3734a5ffb11b428eb71d78c4528964e768eeb9f2512ebe1babfd.html).
- Programme triennal d'immobilisations (capital plan page). <https://www.ville.quebec.qc.ca/apropos/profil-financier/pti.aspx>, retrieved 2026-12-28, archived copy [sources/3c0181ee93e6e7ead837ace52b95a2a982588d515075235bdb148f7df6003fd6.html](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/3c0181ee93e6e7ead837ace52b95a2a982588d515075235bdb148f7df6003fd6.html).
- Budget 2027, version détaillée. <https://www.ville.quebec.qc.ca/apropos/profil-financier/docs/budget2027-Detaille.pdf>, retrieved 2026-12-28, archived copy [sources/cb400a7d71e1d2da2e777b0a69398310dfe012f328f827d52d7ee3ffaaddd6cc.pdf](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/cb400a7d71e1d2da2e777b0a69398310dfe012f328f827d52d7ee3ffaaddd6cc.pdf).
- Budget 2027, portrait. <https://www.ville.quebec.qc.ca/apropos/profil-financier/docs/budget2027-Portrait.pdf>, retrieved 2026-12-28, archived copy [sources/183ffeb880a0ed5848a9c599caf15f071b0353c840d4422fd9ab2c0f95c4961d.pdf](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/183ffeb880a0ed5848a9c599caf15f071b0353c840d4422fd9ab2c0f95c4961d.pdf).
- Rapport du vérificateur général 2025. <https://www.ville.quebec.qc.ca/publications/docs_ville/VG_Rapport2025.pdf>, retrieved 2026-12-28, archived copy [sources/efb983faff6eba745b4ae8ffab496e4c808ec08a0c922ea4ad99141abb6e9101.pdf](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/efb983faff6eba745b4ae8ffab496e4c808ec08a0c922ea4ad99141abb6e9101.pdf).
- Vérificateur général, documents. <https://www.ville.quebec.qc.ca/apropos/administration/verificateur-general/documents.aspx>, retrieved 2026-12-28, archived copy [sources/41e03700ed4bb728e8c7317fcd2f300add9bb9eba75b750f62d21a74efce5b04.html](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/41e03700ed4bb728e8c7317fcd2f300add9bb9eba75b750f62d21a74efce5b04.html).
- Sondage de satisfaction, printemps 2026. <https://www.ville.quebec.qc.ca/apropos/acces-information/rapports-statistiques/docs/2026-printemps-sondage-satisfaction.pdf>, retrieved 2026-12-28, archived copy [sources/b8a9c1bf678b935c7b1a5cf5a7838624f21e0921dc12eb855d12fecfda44abe5.pdf](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/b8a9c1bf678b935c7b1a5cf5a7838624f21e0921dc12eb855d12fecfda44abe5.pdf).
- Ville de Québec submission to the 2026-2027 pre-budget consultations. <https://cdn-contenu.quebec.ca/cdn-contenu/adm/min/finances/publications-adm/Consultations_prebudgetaires/2026-2027/Ville_Quebec.pdf>, retrieved 2026-12-28, archived copy [sources/c354b267c1658f5b5e0f3192a8d1c04fcd6f940fd874ce89095e0d034759a1be.pdf](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/c354b267c1658f5b5e0f3192a8d1c04fcd6f940fd874ce89095e0d034759a1be.pdf).
## Version history

Version 1: first draft, queued for review.

[^1]: Quebec City's 2026 asset portrait lists 2410.7 km of roadway (chaussée) among its civil infrastructure. Source: <https://www.ville.quebec.qc.ca/apropos/profil-financier/docs/budget2027-Portrait.pdf>, retrieved 2026-12-28. Archived copy: [sources/183ffeb880a0ed5848a9c599caf15f071b0353c840d4422fd9ab2c0f95c4961d.pdf](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/183ffeb880a0ed5848a9c599caf15f071b0353c840d4422fd9ab2c0f95c4961d.pdf). Method: Read from the Chaussée row of Table 1, the inventory by asset family; the 2027 detailed budget gives the same length for its 2025 inventory of road infrastructure. Caveats: From the city's 2026 asset portrait, which updates its 2025 infrastructure inventory (bilan des infrastructures 2025). The portrait does not say whether the figure is centreline or lane length. Highways and their ramps are maintained by the provincial transport ministry, according to the city's pothole page.

[^2]: Quebec City's 2026 asset portrait estimates the investment its roadway needs over ten years at 1167.9 million Canadian dollars. Source: <https://www.ville.quebec.qc.ca/apropos/profil-financier/docs/budget2027-Portrait.pdf>, retrieved 2026-12-28. Archived copy: [sources/183ffeb880a0ed5848a9c599caf15f071b0353c840d4422fd9ab2c0f95c4961d.pdf](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/183ffeb880a0ed5848a9c599caf15f071b0353c840d4422fd9ab2c0f95c4961d.pdf). Method: Read from the Chaussée row of Table 2 and of Table 6, column 'Besoins en investissements (10 ans)', which agree. Caveats: From the city's 2026 asset portrait, which updates its 2025 infrastructure inventory (bilan des infrastructures 2025). Combines two estimates the portrait defines: renewal of roadway reaching the end of its life within ten years, projected from its present state on theoretical deterioration curves, and the accumulated maintenance deficit on roadway that is already worn out. A need estimate, not money budgeted or spent.

[^3]: Quebec City's 2026 asset portrait says the condition of its roadway rests on periodic inspections carried out every 3 to 5 years, rating cracking, rutting, structural capacity and ride comfort. Source: <https://www.ville.quebec.qc.ca/apropos/profil-financier/docs/budget2027-Portrait.pdf>, retrieved 2026-12-28. Archived copy: [sources/183ffeb880a0ed5848a9c599caf15f071b0353c840d4422fd9ab2c0f95c4961d.pdf](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/183ffeb880a0ed5848a9c599caf15f071b0353c840d4422fd9ab2c0f95c4961d.pdf). Method: Read from 'inspections périodiques réalisées tous les trois à cinq ans' and the roadway (Voirie) row of Table 7, the structural and functional criteria by asset type. Caveats: A statement of method. The portrait gives no condition index, score or share of roadway by condition, and does not name the index or say when the roadway was last inspected.

[^4]: Quebec City's 2026 asset portrait puts the replacement value of its roadway at 5092.5 million Canadian dollars. Source: <https://www.ville.quebec.qc.ca/apropos/profil-financier/docs/budget2027-Portrait.pdf>, retrieved 2026-12-28. Archived copy: [sources/183ffeb880a0ed5848a9c599caf15f071b0353c840d4422fd9ab2c0f95c4961d.pdf](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/183ffeb880a0ed5848a9c599caf15f071b0353c840d4422fd9ab2c0f95c4961d.pdf). Method: Read from the Chaussée row of Table 2 (all asset families) and of Table 6 (the engineering department's assets), which agree. Caveats: From the city's 2026 asset portrait, which updates its 2025 infrastructure inventory (bilan des infrastructures 2025). Estimated from a three-year moving average of industry unit costs and indexed by 2.9 percent to 2026 costs. A valuation, not spending.

[^5]: Quebec City's 311 service receives more than 1,000 telephone requests and more than 700 email requests a day, on all subjects, according to the city's statistics page. Source: <https://www.ville.quebec.qc.ca/apropos/acces-information/rapports-statistiques/demandes-citoyens.aspx>, retrieved 2026-12-28. Archived copy: [sources/447e65f4af779b828abfc35c16828ecdfd31b683f740666f0e37e171e6948985.html](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/447e65f4af779b828abfc35c16828ecdfd31b683f740666f0e37e171e6948985.html). Method: Read from 'plus de 1 000 demandes téléphoniques et plus de 700 demandes par courriel'. Caveats: All subjects together; the page names potholes as one of them but gives no pothole count. Counts what residents ask for, not road condition. A rounded lower bound with no year.

[^6]: Quebec City's 2027 budget adds 1,000,000 Canadian dollars to its operating budget for more roadway paving and sidewalk repair. Source: <https://www.ville.quebec.qc.ca/apropos/profil-financier/docs/budget2027-Detaille.pdf>, retrieved 2026-12-28. Archived copy: [sources/cb400a7d71e1d2da2e777b0a69398310dfe012f328f827d52d7ee3ffaaddd6cc.pdf](https://github.com/patwater/pothole-portolan-worker/blob/1ffeb42a56aef719cc7370e52a7ce5fa689437c2/sources/cb400a7d71e1d2da2e777b0a69398310dfe012f328f827d52d7ee3ffaaddd6cc.pdf). Method: Read from the 'Hausse 2027' column of the table of budget increases under 'Assurer les déplacements des personnes et des biens'; the public works narrative lists added planing, paving and sidewalk work among its increases. Caveats: An increase over the previous budget, not the whole paving budget, which the archived pages do not give. A budget, not spending.

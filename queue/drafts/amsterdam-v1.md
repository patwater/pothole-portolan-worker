---
slug: amsterdam
city: Amsterdam
version: 1
drafted: 2026-12-24
ledger: claims.yaml
---
# Amsterdam: potholes and pavement condition

## Summary

This project found almost nothing public about the state of Amsterdam's road pavement. No condition survey, no count of residents' reports about road surfaces, no road maintenance budget and no repair figures are in the archive. What it does hold is a picture of the city's wider maintenance problem: a 2019 report on its bridges and quay walls found that the city did not know the state of most of its civil structures.

This first version is therefore mostly a list of what is missing, with leads for the next round. Every number below carries a footnote with its source address, retrieval date, archived copy, method and caveats. The sources are in Dutch; the methods are given in English.

## Data regime

Amsterdam's regime, as far as this round reached, is open data and open source without a published pavement measure. The city keeps its own open data catalog, and the national open data portal lists 137 datasets[^1] from it, some of them under traffic and infrastructure themes. Only the first page of that list was archived, and none of the datasets on it is about pavement or about reports from the public. Residents report problems in public space through Signalen, the city's reporting system, which replaced its older system for reports about public space (MORA) and whose code the city publishes openly. The code says nothing about how many reports the city receives or what they concern.

The most specific source archived is journalism. In February 2019 the government news site Binnenlands Bestuur reported the findings of an independent commission on Amsterdam's civil structures, prompted by cost overruns on the renovations of two tunnels, the Piet Heintunnel and the IJ-tunnel. It found that the city lacked any structural form of asset management and had no base funding for repair. Of its 850 traffic bridges[^2], only a handful had been checked for structural safety, and part of its 200 kilometres of quay wall[^3] was in poor repair. The traffic alderman responded with the aim of inspecting every bridge within 8 years[^4], with a yearly sum for the work. These figures concern bridges and quay walls, not the road surface, and they are secondhand: the commission's own report was not archived. The article also recalls a 2015 report by the city's audit office that criticised its bridge maintenance in similar terms.

## What the pavement survey measures

No pavement condition survey, index or rating for Amsterdam's roads was found. Nothing in this dossier measures the pavement. Whether the city surveys its road surfaces, and on what method, is not known from the archive.

## What residents reported

No count of residents' reports about road surfaces or potholes was archived. Reports through Signalen are not in the archived part of the national catalog. Any count found later will measure how much residents report, which depends on how readily people use the system, how much they trust it and who lives where. It will not measure the road surface, and it must not be used to compare Amsterdam with other cities.

## Spending and repair performance

No road maintenance budget, resurfacing figure or pothole repair figure was archived. The 2019 article gives the yearly sum the alderman set aside for bridge inspections, but this project holds back spending figures in currencies other than dollars until its publish check accepts them, so the sum is not reported here; it concerns bridges in any case, not roads.

## What could not be found

- **Pavement condition.** No road condition survey, index or share of roads by condition was found. The city's road management plans and any visual inspection results are the leads for the next round.
- **Residents' reports.** No aggregate of Signalen reports, for road surfaces or anything else, was archived. The city's own open data portal did not come up in the first search and was not fetched.
- **Spending.** No road maintenance budget, backlog figure or actual spending on roads was found. The one spending figure archived, for bridge inspections, is in euros and is held back.
- **Repair output and times.** No count of repairs, area resurfaced or repair time was found.
- **Audits.** Neither the commission's 2019 report on civil structures nor the city audit office's 2015 report on bridges was archived; both are named in the article.
- **The rest of the catalog.** Only the first of the catalog's results pages was archived, so whether the city lists a pavement or reports dataset there is not known.

## Reproduce these figures

Every figure above was read from an archived copy of its source by a script, and read again by a second script before it was used. The code and data behind this dossier are pinned to commit [5bfec24](https://github.com/patwater/pothole-portolan-worker/tree/5bfec24116122f1af670f3bc2ba2f7c18cf3439e) of [patwater/pothole-portolan-worker](https://github.com/patwater/pothole-portolan-worker):

- [Claim ledger](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/cities/amsterdam/claims.yaml): each figure with its source, retrieval date, archived copy, method and caveats.
- [Source list](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/cities/amsterdam/sources.yaml): every source consulted, including those that could not be retrieved.
- [Extract script](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/scripts/extract_amsterdam.py): reads the archived copies and writes the claim ledger.
- [Assess script](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/scripts/assess_amsterdam.py): derives each figure again from the archive and sets its confidence.
- [Fetcher](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/scripts/fetch_source.py): retrieves each source and archives it by content hash.
- [Shared extract helpers](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/scripts/extract_common.py): used by the extract script.
- [Shared assess helpers](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/scripts/assess_common.py): used by the assess script.

To rerun the analysis, clone the repository, check out that commit, install the packages in `scripts/requirements.txt` (and `pdftotext` for PDF sources), then run `python3 -I scripts/extract_amsterdam.py` and `python3 -I scripts/assess_amsterdam.py --dry-run`. The extract script rewrites the claim ledger from the archives, so `git diff` shows nothing when every figure reproduces.

## Sources

- Gemeente Amsterdam datasets on data.overheid.nl. <https://data.overheid.nl/community/catalogi/gemeente_amsterdam>, retrieved 2026-12-21, archived copy [sources/a78126ce8d9e70e9134f6ab046e654432a17950d9a86e11e28cc62828e4407d7.html](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/sources/a78126ce8d9e70e9134f6ab046e654432a17950d9a86e11e28cc62828e4407d7.html).
- Meldingen systeem Amsterdam (Signalen). <https://code.overheid.nl/GemAmsterdam/signals>, retrieved 2026-12-21, archived copy [sources/e617215d0e3172fb8109c1e7ecdd58b7da5808e4a2490ad658b831f3351b0c99.html](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/sources/e617215d0e3172fb8109c1e7ecdd58b7da5808e4a2490ad658b831f3351b0c99.html).
- Amsterdam niet klaar voor herstelopgave. <https://www.binnenlandsbestuur.nl/ruimte-en-milieu/jong-en-ambtenaar/amsterdam-niet-klaar-voor-herstelopgave>, retrieved 2026-12-21, archived copy [sources/f73d73798f950ec56c6626864246b900f0088c0231bcc3e7359ad8203e3b19c2.html](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/sources/f73d73798f950ec56c6626864246b900f0088c0231bcc3e7359ad8203e3b19c2.html).
## Version history

Version 1: first draft, queued for review.

[^1]: The national open data catalog lists 137 datasets from the City of Amsterdam's own catalog, as retrieved in 2026. Source: <https://data.overheid.nl/community/catalogi/gemeente_amsterdam>, retrieved 2026-12-21. Archived copy: [sources/a78126ce8d9e70e9134f6ab046e654432a17950d9a86e11e28cc62828e4407d7.html](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/sources/a78126ce8d9e70e9134f6ab046e654432a17950d9a86e11e28cc62828e4407d7.html). Method: Read from the dataset count on the data.overheid.nl page for the Gemeente Amsterdam catalog; the data owner facet gives the same number. Caveats: The theme facets put 27 of them under traffic (Verkeer) and 25 under space and infrastructure (Ruimte en infrastructuur); a dataset can carry more than one theme. Only the first page of results was archived, and none of the datasets on it concerns pavement or reports from the public.

[^2]: Amsterdam has 850 traffic bridges, of which only a handful had been checked for structural safety, according to a 2019 report on its civil structures. Source: <https://www.binnenlandsbestuur.nl/ruimte-en-milieu/jong-en-ambtenaar/amsterdam-niet-klaar-voor-herstelopgave>, retrieved 2026-12-21. Archived copy: [sources/f73d73798f950ec56c6626864246b900f0088c0231bcc3e7359ad8203e3b19c2.html](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/sources/f73d73798f950ec56c6626864246b900f0088c0231bcc3e7359ad8203e3b19c2.html). Method: Read from the Binnenlands Bestuur article of 8 February 2019, Amsterdam niet klaar voor herstelopgave, reporting the findings of the independent Commissie Civiele Constructies (van de 850 verkeersbruggen). Caveats: Journalism reporting a commission's findings and the alderman's letter to the council; the commission's report itself is not archived. The figure concerns bridges and quay walls, not road pavement. The article says many are at the end of their working life and a large share does not meet national standards, without figures.

[^3]: Amsterdam has 200 kilometres of quay walls, part of which are in poor repair, according to a 2019 report on its civil structures. Source: <https://www.binnenlandsbestuur.nl/ruimte-en-milieu/jong-en-ambtenaar/amsterdam-niet-klaar-voor-herstelopgave>, retrieved 2026-12-21. Archived copy: [sources/f73d73798f950ec56c6626864246b900f0088c0231bcc3e7359ad8203e3b19c2.html](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/sources/f73d73798f950ec56c6626864246b900f0088c0231bcc3e7359ad8203e3b19c2.html). Method: Read from the Binnenlands Bestuur article of 8 February 2019, Amsterdam niet klaar voor herstelopgave, reporting the findings of the independent Commissie Civiele Constructies (de 200 km aan kademuren). Caveats: Journalism reporting a commission's findings and the alderman's letter to the council; the commission's report itself is not archived. The figure concerns bridges and quay walls, not road pavement. The article does not say how much of the quay wall is in poor repair, and adds that the city does not know the state of most of its civil structures.

[^4]: In 2019 Amsterdam's traffic alderman set the aim of inspecting all of the city's bridges within 8 years. Source: <https://www.binnenlandsbestuur.nl/ruimte-en-milieu/jong-en-ambtenaar/amsterdam-niet-klaar-voor-herstelopgave>, retrieved 2026-12-21. Archived copy: [sources/f73d73798f950ec56c6626864246b900f0088c0231bcc3e7359ad8203e3b19c2.html](https://github.com/patwater/pothole-portolan-worker/blob/5bfec24116122f1af670f3bc2ba2f7c18cf3439e/sources/f73d73798f950ec56c6626864246b900f0088c0231bcc3e7359ad8203e3b19c2.html). Method: Read from the Binnenlands Bestuur article of 8 February 2019, Amsterdam niet klaar voor herstelopgave, reporting the findings of the independent Commissie Civiele Constructies; the article writes the number as a word (de komende acht jaar). Caveats: Journalism reporting a commission's findings and the alderman's letter to the council; the commission's report itself is not archived. The figure concerns bridges and quay walls, not road pavement. A pledge in a letter to the council, not a result; whether it was kept is not archived.

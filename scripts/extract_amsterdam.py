#!/usr/bin/env python3
"""Extract behavior for Amsterdam: derive claims from archived copies in sources/.

Amsterdam's archive is thin: three sources, none of them a pavement report. Sources are in Dutch;
methods are given in English.

What is used:
- The national open data catalog's page for the City of Amsterdam's catalog (data.overheid.nl): how
  many datasets it lists and how they fall across themes. Only the first page of results was archived.
- A news article in Binnenlands Bestuur (8 February 2019, "Amsterdam niet klaar voor herstelopgave")
  on an independent commission's report about the city's bridges, tunnels and quay walls. It gives the
  number of traffic bridges, the length of quay walls and the alderman's response. These are figures
  about structures, reported secondhand by a journalist, not pavement figures.

What is not used:
- The code page of Signalen, the city's system for reports about public space, gives no figures about
  reports; its repository statistics (commits, tags) say nothing about potholes.
- The article's eleven million a year for bridge inspections is a spending figure in euros, which
  extract_common.run holds back (proposal 2026-12-13-001).

Run with: python3 -I scripts/extract_amsterdam.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "amsterdam"
C = "ams-catalog"
N = "ams-bb-herstelopgave"
N_DOC = ("the Binnenlands Bestuur article of 8 February 2019, Amsterdam niet klaar voor herstelopgave, reporting the "
         "findings of the independent Commissie Civiele Constructies")
DUTCH_WORDS = {"acht": 8, "elf": 11}
SECONDHAND = ("Journalism reporting a commission's findings and the alderman's letter to the council; the commission's "
              "report itself is not archived. The figure concerns bridges and quay walls, not road pavement.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- data.overheid.nl catalog page -----------------------------------------------------------
    c = led.arc(C)
    c.require(r"Catalogus Gemeente Amsterdam Permanente link", "catalog is Amsterdam's")
    c.require(r"De open data catalogus van de gemeente Amsterdam\.", "catalog description")
    n = num(c.get(r"Bezoek de catalogus Datasets (\d+) datasets", "dataset count"))
    if num(c.get(r"Data eigenaar \(1\) Gemeente Amsterdam \((\d+)\)", "data owner count")) != n:
        raise ExtractError("data owner facet differs from the dataset count")
    traffic, space = (num(x) for x in c.groups(r"Verkeer \((\d+)\) Cultuur en recreatie \(\d+\) Ruimte en infrastructuur "
                                                r"\((\d+)\)", "theme facets"))
    claims.append(led.base(
        C, id="ams-catalog-datasets-2026",
        statement=f"The national open data catalog lists {n} datasets from the City of Amsterdam's own catalog, as "
                  "retrieved in 2026.",
        value=n, unit="datasets", period="2026", kind="policy",
        method="Read from the dataset count on the data.overheid.nl page for the Gemeente Amsterdam catalog; the data "
               "owner facet gives the same number.",
        confidence="provisional",
        caveats=f"The theme facets put {traffic} of them under traffic (Verkeer) and {space} under space and "
                "infrastructure (Ruimte en infrastructuur); a dataset can carry more than one theme. Only the first "
                "page of results was archived, and none of the datasets on it concerns pavement or reports from the "
                "public."))

    # ---- Binnenlands Bestuur article, 8 February 2019 ---------------------------------------------
    a = led.arc(N)
    a.require(r"Amsterdam niet klaar voor herstelopgave", "headline")
    a.require(r"8 februari 2019", "date")
    a.require(r"Amsterdam staat voor een enorme herstel- en onderhoudsopgave", "article names Amsterdam")
    bridges = num(a.get(r"Van de (\d+) verkeersbruggen is er slechts een handjevol gecontroleerd op constructieve "
                        r"veiligheid", "traffic bridges"))
    claims.append(led.base(
        N, id="ams-traffic-bridges-2019",
        statement=f"Amsterdam has {bridges} traffic bridges, of which only a handful had been checked for structural "
                  "safety, according to a 2019 report on its civil structures.",
        value=bridges, unit="traffic bridges", period="2019", kind="policy",
        method=f"Read from {N_DOC} (van de 850 verkeersbruggen).",
        confidence="provisional",
        caveats=SECONDHAND + " The article says many are at the end of their working life and a large share does not "
                             "meet national standards, without figures."))
    quay = num(a.get(r"Daarnaast is een deel van de (\d+) km aan kademuren in slechte staat", "quay walls"))
    claims.append(led.base(
        N, id="ams-quay-walls-km-2019",
        statement=f"Amsterdam has {quay} kilometres of quay walls, part of which are in poor repair, according to a 2019 "
                  "report on its civil structures.",
        value=quay, unit="kilometres of quay wall", period="2019", kind="policy",
        method=f"Read from {N_DOC} (de 200 km aan kademuren).",
        confidence="provisional",
        caveats=SECONDHAND + " The article does not say how much of the quay wall is in poor repair, and adds that the "
                             "city does not know the state of most of its civil structures."))
    years_word, money_word = a.groups(r"Dijksma wil dat alle bruggen de komende (\w+) jaar zijn onderzocht, en trekt daar "
                                      r"(\w+) miljoen per jaar voor uit", "inspection pledge")
    if years_word not in DUTCH_WORDS or money_word not in DUTCH_WORDS:
        raise ExtractError(f"unexpected number words: {years_word}, {money_word}")
    years, money = DUTCH_WORDS[years_word], DUTCH_WORDS[money_word]
    claims.append(led.base(
        N, id="ams-bridge-inspection-pledge-years-2019",
        statement=f"In 2019 Amsterdam's traffic alderman set the aim of inspecting all of the city's bridges within {years} "
                  "years.",
        value=years, unit="years", period="2019", kind="policy",
        method=f"Read from {N_DOC}; the article writes the number as a word (de komende acht jaar).",
        confidence="provisional",
        caveats=SECONDHAND + " A pledge in a letter to the council, not a result; whether it was kept is not archived."))
    claims.append(led.base(
        N, id="ams-bridge-inspection-budget-2019",
        statement=f"In 2019 Amsterdam's traffic alderman set aside {money} million euros a year to inspect the city's "
                  "bridges.",
        value=money, unit="million euros per year", period="2019", kind="spending",
        method=f"Read from {N_DOC}; the article writes the number as a word (elf miljoen per jaar) and does not name the "
               "currency; euros are assumed for the unit.",
        confidence="provisional", caveats=SECONDHAND + " A pledge, not money spent."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

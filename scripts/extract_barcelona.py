#!/usr/bin/env python3
"""Extract behavior for Barcelona: derive claims from archived copies in sources/.

What is used (sources in Catalan; methods given in English):
- The service charter of the city's Mobility and Infrastructure management (Carta de Serveis de
  Mobilitat i Infraestructures (Gerència), updated 6 June 2023). Its annex tracks paving: square
  metres of pavement renewed and repaired each year from 2018 to 2022, and the share of programmed,
  priority paving works that improve drivers' safety (Level 1) carried out within 45 days, against a
  target of 90 percent. Numbers are written the Catalan way (219.234, 91,00%).
- The city's resolution on a freedom of information request about urban pavement incidents (file
  2024_EXP_2931065, signed 4 November 2024): the number of court cases in progress over accidents
  and injuries tied to poor pavement, and the number of case files the legal services said they
  would have to review to give the amounts of final judgments. The archived copy is a print of a
  redacted document, and parts of its text are cut off; only sentences that read whole are used.
- The datos.gob.es catalog record of the IRIS dataset (incidents, complaints, suggestions, queries
  and thanks): which years of request files it lists. It gives no counts.

What is not used:
- The charter's other indicators (traffic signals, escalators and lifts, signs, crossings) are not
  pavement figures, and its 30-day maximum response time applies to every complaint, not to paving.
- The IRIS resource on Open Data BCN was refused under robots.txt (HTTP 403); no request counts.
- The spreadsheet of app reports by district that the resolution says was delivered with it is not
  part of the archived PDF.

Run with: python3 -I scripts/extract_barcelona.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, num_es, run  # noqa: E402

SLUG = "barcelona"
G = "bcn-gami-service-charter"
G_DOC = ("the service charter of Barcelona City Council's Mobility and Infrastructure management (Carta de Serveis de "
         "Mobilitat i Infraestructures, Gerència), updated 6 June 2023, annex on indicators and objectives")
T = "bcn-transparency-pavement-incidents"
T_DOC = ("Barcelona City Council's resolution on a request for access to public information about urban pavement "
         "incidents (file 2024_EXP_2931065, signed 4 November 2024)")
YEARS = (2018, 2019, 2020, 2021, 2022)
COVID = ("The charter notes that the COVID-19 state of alarm from March 2020 sharply reduced many services that year, "
         "so 2020 indicators fell and some objectives could not be met or assessed.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Service charter -------------------------------------------------------------------------
    g = led.arc(G)
    if "Barcelona" not in g.flat:
        raise ExtractError("service charter does not name Barcelona")
    g.require(r"Carta de Serveis de Mobilitat i Infraestructures \(Gerència\) Data d'actualització: 06/06/2023",
              "charter title and update date")
    g.require(r"Reparar i rehabilitar el paviment viari", "paving commitment")
    g.require(r"El manteniment comprèn tant grans actuacions de recobriment de carrers sencers com petites actuacions de "
              r"reparació de la calçada", "scope of pavement maintenance")
    g.require(r"arran de la declaració d'estat d'alarma per la gestió de la situació de crisis sanitària", "COVID note")
    row = g.get(r"M ?ODALITAT 2: M ?ANTENIMENT DELS PAVIMENTS I ?NDICADORS DE GESTIÓ 2018 2019 2020 2021 2022 "
                r"Metres quadrats de paviments renovats i reparats ((?:[\d.]+ ){4}[\d.]+)", "square metres row")
    first = g.get(r"Metres quadrats de paviments renovats i reparats ((?:[\d.]+ ){4}[\d.]+)", "square metres row, service")
    if row != first:
        raise ExtractError("the service table and the modality table disagree on square metres")
    sqm = [num_es(x) for x in row.split()]
    for y, v in zip(YEARS, sqm):
        claims.append(led.base(
            G, id=f"bcn-pavement-renewed-repaired-sqm-{y}",
            statement=f"Barcelona's Mobility and Infrastructure management renewed and repaired {v:,} square metres of "
                      f"pavement in {y}.",
            value=v, unit="square metres of pavement", period=str(y), kind="program_output",
            method=f"Read from the pavement maintenance indicators of {G_DOC} (metres quadrats de paviments renovats i "
                   "reparats), the same in the service and the modality tables; the source writes thousands with a dot.",
            confidence="provisional",
            caveats="A measure of work done, covering both resurfacing of whole streets and small roadway repairs; it "
                    "is not a measure of the pavement's state. The charter does not split it by type of work."
                    + (" " + COVID if y == 2020 else "")))

    target = num(g.get(r"Execució en un termini màxim de 45 dies de les actuacions programades i prioritàries de "
                       r"pavimentació que milloren la seguretat de conductors i conductores \(Nivell 1\): (\d+)%",
                       "45-day target"))
    g.require(r"Proposta per al 2023: .{0,260}?Execució en un termini màxim de 45 dies les actuacions programades i "
              r"prioritàries de pavimentació que milloren la seguretat dels conductors \(Nivell 1\): 90%", "2023 proposal")
    claims.append(led.base(
        G, id="bcn-paving-level1-45-day-target",
        statement=f"Barcelona's Mobility and Infrastructure service charter sets a target of carrying out {target} percent "
                  "of programmed, priority paving works that improve drivers' safety (Level 1) within 45 days.",
        value=target, unit="percent of Level 1 paving works", period="2018-2023", kind="policy",
        method=f"Read from the service objectives of {G_DOC}; the same target is proposed for 2023.",
        confidence="provisional",
        caveats="The charter does not define which works count as Level 1 or from when the 45 days run."))
    ach = g.get(r"que milloren la seguretat dels conductors \(Nivell 1\): 90% 2018 2019 2020 2021 2022 % assolit "
                r"((?:[\d,]+% ){4}[\d,]+%)", "45-day achievement")
    vals = [num_es(x.rstrip("%")) for x in ach.split()]
    for y, v in zip(YEARS, vals):
        claims.append(led.base(
            G, id=f"bcn-paving-level1-within-45-days-{y}",
            statement=f"Barcelona carried out {v} percent of its programmed, priority Level 1 paving works within 45 days "
                      f"in {y}, against a 90 percent target.",
            value=v, unit="percent of Level 1 paving works", period=str(y), kind="response_time",
            method=f"Read from the achievement row (% assolit) of the 45-day objective in {G_DOC}; the source writes "
                   "decimals with a comma.",
            confidence="provisional",
            caveats="Measures how quickly programmed priority works were done, not how quickly reported potholes were "
                    "repaired; the charter does not say how many works the share is taken over."
                    + (" " + COVID if y == 2020 else "")))

    # ---- Access to information resolution ----------------------------------------------------------
    a = led.arc(T)
    if "Barcelona" not in a.flat:
        raise ExtractError("resolution does not name Barcelona")
    a.require(r"NÚM\. EXPEDIENT: 2024_EXP_2931065", "file number")
    a.require(r"Data: 2024\.11\.04", "signature date")
    a.require(r"accidentes y daños a personas presuntamente relacionados con el mal estado del pavimento urbano",
              "request point 3")
    cases = num(a.get(r"processos judicials en curs que tinguin per objecte accidents i danys relacionats amb el mal estat "
                      r"del paviment urbà, .{0,40}?hi consten un total de (\d+) expedients judicials actualment en tràmit "
                      r"amb aquestes característiques", "court cases in progress"))
    claims.append(led.base(
        T, id="bcn-pavement-court-cases-in-progress-2024",
        statement=f"Barcelona's central legal services had {cases} court cases in progress over accidents and injuries tied "
                  "to poor urban pavement, as reported in the city's November 2024 transparency resolution.",
        value=cases, unit="court cases in progress", period="2024", kind="policy",
        method=f"Read from the legal considerations (point VI) of {T_DOC}.",
        confidence="provisional",
        caveats="A count of open court cases at the time of the answer, not of accidents or of pavement defects; claims "
                "settled outside the courts are not in it. The archived copy is a redacted print with parts of the text "
                "cut off; this sentence reads whole."))
    files = num(a.get(r"haurien de revisar un per un cadascun dels (\d+) expedients", "files to review"))
    a.require(r"Procesos judiciales con sentencia firme dictada contra el Ayuntamiento de Barcelona", "request point 4")
    claims.append(led.base(
        T, id="bcn-pavement-judgment-files-to-review-2024",
        statement=f"Barcelona's November 2024 transparency resolution says the city would have to review {files} case "
                  "files one by one to give the amounts of final judgments over damage tied to poor pavement or road "
                  "maintenance, and declined that part of the request.",
        value=files, unit="case files", period="2024", kind="policy",
        method=f"Read from the legal considerations (point VII) of {T_DOC}.",
        confidence="provisional",
        caveats="The redacted print cuts off part of the sentence that introduces this figure, so it is not plain from "
                "the archived text whether all 822 files are final judgments since 2010; the city treated the review as "
                "too large a task under the transparency law."))

    # ---- IRIS catalog record -------------------------------------------------------------------------
    c = led.arc("bcn-iris-catalog")
    if "Ajuntament de Barcelona" not in c.flat:
        raise ExtractError("catalog record does not name Barcelona City Council")
    c.require(r"Publicador Ayuntamiento de Barcelona", "publisher")
    n_dist = num(c.get(r"Distribucions \((\d+)\)", "distribution count"))
    years = sorted({int(y) for y in re.findall(r"\b(20\d\d)_(?:IRIS_)?Peticions_[Cc]iutadanes", c.flat)})
    if years != list(range(years[0], years[-1] + 1)):
        raise ExtractError(f"yearly files are not continuous: {years}")
    claims.append(led.base(
        "bcn-iris-catalog", id="bcn-iris-yearly-files",
        statement=f"The national catalog record of Barcelona's IRIS request dataset lists yearly files for {len(years)} "
                  f"years, {years[0]} to {years[-1]}, in {n_dist} downloads.",
        value=len(years), unit="years of yearly request files", period=f"{years[0]}-{years[-1]}", kind="policy",
        method="Count of the distinct years in the file names listed on the datos.gob.es record of the IRIS dataset "
               "(incidents, complaints, suggestions, queries and thanks managed by Barcelona City Council).",
        confidence="provisional",
        caveats="The record lists the files but gives no counts. The dataset covers every theme of request, not only "
                "pavement; counts taken from it would measure how much residents report, not the pavement."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

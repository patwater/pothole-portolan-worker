#!/usr/bin/env python3
"""Extract behavior for Madrid: derive claims from archived copies in sources/.

What is used (sources in Spanish; methods given in English):
- The transparency portal's summary of citizen reports for 2016 and 2017 (Datos de avisos 2016-2017,
  Servicio de Implantación y Seguimiento de Servicios, April 2018). It gives the total reports received
  each year and, for 2017, a table of reports by section and anomaly by month, with a row for pavements
  (PAVIMENTOS). That row has no total column, so the 2017 pavement figure is the sum of its twelve
  months. Numbers are written the Spanish way (517.344).
- The datos.gob.es record of the citizen reports dataset (Avisos ciudadanos): the years its yearly
  files cover and how many downloads it lists. It gives no counts.
- The city's open data page for the 2023 file of processed reports (Avisos ciudadanos tramitados
  (SIC), 2023): the fields each report carries. It gives no counts; the file itself was not archived.

What is not used:
- The field documentation and the June 2024 guide to report categories were unavailable (HTTP 404 and
  a robots.txt refusal), so the categories behind the pavement row are not defined here.
- No pavement condition survey, paving budget or repair figure is archived.

Run with: python3 -I scripts/extract_madrid.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, num_es, run  # noqa: E402

SLUG = "madrid"
P = "mad-avisos-2016-2017"
P_DOC = ("the transparency portal's summary of citizen reports for 2016 and 2017 (Datos de avisos 2016-2017, "
         "Dirección General de Transparencia y Atención a la Ciudadanía, April 2018)")
C = "mad-avisa-catalog"
R = "mad-avisa-2023"
ALL_KINDS = ("The total covers every kind of report on the public way (cleaning, lighting, waste, trees, parks, "
             "public bicycles and others), not only pavement. A count of reports measures how much residents report, "
             "not the state of the streets.")
PAVE = ("The pavements section (PAVIMENTOS) is broader than potholes and may include footways as well as roadways; "
        "the category guide that would define it was not retrievable. A count of reports measures how much residents "
        "report, which depends on the channels people use and trust, not the state of the pavement.")
MONTHS = ("ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL", "AGO", "SEPT", "OCT", "NOV", "DIC")
NUM = r"\d{1,3}(?:\.\d{3})*"


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Transparency portal summary, 2016-2017 --------------------------------------------------
    p = led.arc(P)
    if "28002 MADRID" not in p.flat or "www.madrid.es" not in p.flat:
        raise ExtractError("the 2016-2017 summary does not name Madrid")
    p.require(r"DATOS DE AVISOS 2016 - 2017 Servicio de Implantación y Seguimiento de Servicios Abril 2018",
              "title and date")
    head = r"AÑO " + " ".join(MONTHS) + r" TOTAL "
    totals = {}
    for year in (2017, 2016):
        row = p.get(head + r"(?:.*?)" + rf"{year} ((?:{NUM} ){{12}}{NUM})", f"{year} monthly totals row")
        vals = [num_es(x) for x in row.split()]
        if sum(vals[:12]) != vals[12]:
            raise ExtractError(f"{year} months do not add to the printed total")
        totals[year] = vals[12]
    by_district = p.get(rf"BARAJAS {NUM} {NUM} -?[\d,]+% TOTAL ({NUM}) ({NUM}) -5,26%", "district table total")
    if num_es(by_district) != totals[2017]:
        raise ExtractError("district table total differs from the monthly total for 2017")
    for year in (2017, 2016):
        claims.append(led.base(
            P, id=f"mad-reports-received-all-{year}",
            statement=f"Madrid received {totals[year]:,} citizen reports (service requests) of all kinds about the public "
                      f"way in {year}.",
            value=totals[year], unit="reports received", period=str(year), kind="reported_demand",
            method=f"Read from the total column of table 1 (total avisos recepcionados) of {P_DOC}; the twelve monthly "
                   "figures add to it" + ("; the district table gives the same total." if year == 2017 else "."),
            confidence="provisional",
            caveats=ALL_KINDS + " The summary's source is the city's data warehouse of the AVISA2 system."))

    p.require(r"4\. AVISOS RECEPCIONADOS POR SECCIÓN/ANOMALÍA Y MES EN 2017 SECCIÓN-ANOMALÍA " + " ".join(MONTHS),
              "section and anomaly table head")
    pave = [num_es(x) for x in p.get(rf"PAVIMENTOS ((?:{NUM} ){{11}}{NUM})", "pavements row").split()]
    if len(pave) != 12:
        raise ExtractError("pavements row does not have twelve months")
    p.require(r"TOTAL 41\.270 39\.382 44\.218 36\.923 44\.346 52\.515 46\.919 39\.195 51\.628 47\.399 40\.462 33\.087 "
              r"TOTAL GENERAL 517\.344", "section table totals match table 1")
    pave_total = sum(pave)
    claims.append(led.base(
        P, id="mad-reports-pavements-2017",
        statement=f"Madrid received {pave_total:,} citizen reports (service requests) in its pavements section "
                  "(PAVIMENTOS) in 2017.",
        value=pave_total, unit="reports received", period="2017", kind="reported_demand",
        method=f"Sum of the twelve monthly figures in the PAVIMENTOS row of table 4 (avisos recepcionados por "
               f"sección/anomalía y mes en 2017) of {P_DOC}; the table prints no annual total for the row.",
        confidence="provisional", caveats=PAVE))
    share = round(100 * pave_total / totals[2017], 1)
    claims.append(led.base(
        P, id="mad-reports-pavements-share-2017",
        statement=f"Reports in the pavements section made up {share} percent of the citizen reports (service requests) "
                  "Madrid received in 2017.",
        value=share, unit="percent of reports received", period="2017", kind="reported_demand",
        method=f"The 2017 pavements sum ({pave_total:,}) divided by the 2017 total of all reports ({totals[2017]:,}), "
               f"both from {P_DOC}, rounded to one decimal.",
        confidence="provisional", caveats=PAVE))
    peak = max(pave)
    peak_month = MONTHS[pave.index(peak)]
    if peak_month != "FEB":
        raise ExtractError(f"pavements peak month is {peak_month}, not February")
    claims.append(led.base(
        P, id="mad-reports-pavements-peak-month-2017",
        statement=f"Madrid's busiest month for pavement reports (service requests) in 2017 was February, with {peak:,}.",
        value=peak, unit="reports received", period="February 2017", kind="reported_demand",
        method=f"The largest of the twelve monthly figures in the PAVIMENTOS row of table 4 of {P_DOC} (the FEB column).",
        confidence="provisional",
        caveats=PAVE + f" March was close behind with {pave[2]:,}; August was the lowest month with {pave[7]:,}."))

    # ---- datos.gob.es record of the citizen reports dataset --------------------------------------
    c = led.arc(C)
    c.require(r"Avisos ciudadanos Sociedad y bienestar Publicador Ayuntamiento de Madrid", "publisher is Madrid")
    c.require(r"incidencias en vía pública \(limpieza, parquímetros, alumbrado, recogida de residuos, aceras y calzadas, "
              r"zonas verdes y otros\)", "scope of the dataset")
    n_dist = num(c.get(r"Distribuciones \((\d+)\)", "distribution count"))
    years = sorted({int(y) for y in re.findall(r"Avisos ciudadanos (?:recibidos|tramitados) \((?:AVISA|SIC)\)\. (20\d\d)",
                                               c.flat)})
    if not years or years != list(range(years[0], years[-1] + 1)):
        raise ExtractError(f"yearly files are not continuous: {years}")
    c.require(rf"Cobertura temporal Desde {years[0]}-01-01 hasta {years[-1]}-12-18", "temporal coverage")
    claims.append(led.base(
        C, id="mad-avisos-yearly-files",
        statement=f"The national catalog record of Madrid's citizen reports dataset lists yearly files for {len(years)} "
                  f"years, {years[0]} to {years[-1]}, in {n_dist} downloads.",
        value=len(years), unit="years of yearly request files", period=f"{years[0]}-{years[-1]}", kind="policy",
        method="Count of the distinct years in the file names (avisos recibidos and avisos tramitados) listed on the "
               "datos.gob.es record of the Avisos ciudadanos dataset published by Madrid City Council.",
        confidence="provisional",
        caveats="The record lists the files but gives no counts. Files from 2014 to 2018 come from the older AVISA2 "
                "system and files from 2018 on from the Avisos Madrid application (SIC), with a different structure; "
                "the current year's file is updated as the year goes on. The dataset covers sidewalks and roadways "
                "among other services, so counts from it measure how much residents report, not the pavement."))

    # ---- Madrid open data page for the 2023 file of processed reports -------------------------------
    r = led.arc(R)
    r.require(r"Portal de datos abiertos del Ayuntamiento de Madrid", "Madrid portal")
    r.require(r"Avisos ciudadanos tramitados \(SIC\)\. 2023 Descarga", "2023 processed reports file")
    table = r.get(r"Column Tipo Label Descripción (.*?) Portal dedicado", "data dictionary")
    cols = re.findall(r"\b([A-Z][A-Z0-9_]+) text\b", table)
    if not table.startswith("TIPO_INCIDENCIA_ID text") or len(re.findall(r"\btext\b", table)) != len(cols):
        raise ExtractError("the data dictionary does not read as field and type pairs")
    for need in ("CATEGORIA_NIVEL1", "CATEGORIA_NIVEL2", "NOMBRE_DE_VIAL", "NUMERO", "COORDENADA_REAL_X",
                 "FECHA_DE_RECEPCION", "FECHA_RESOLUCION"):
        if need not in cols:
            raise ExtractError(f"field {need} missing from the 2023 file's data dictionary")
    if len(cols) != len(set(cols)):
        raise ExtractError("a field is listed twice in the data dictionary")
    claims.append(led.base(
        R, id="mad-avisos-2023-fields",
        statement=f"Each report in Madrid's 2023 file of processed citizen reports carries {len(cols)} fields, among them "
                  "two category levels, the dates received and resolved, the street name and number, and map coordinates.",
        value=len(cols), unit="fields per report", period="2023", kind="policy",
        method="Count of the fields in the data dictionary on Madrid's open data page for the 2023 file of processed "
               "reports (Avisos ciudadanos tramitados (SIC), 2023).",
        confidence="provisional",
        caveats="The file is record-level, with street addresses and coordinates, so only aggregates may be taken from "
                "it; it was not archived in this round, and the page gives no counts. The received and resolved dates "
                "would allow a resolution time to be computed."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

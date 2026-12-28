#!/usr/bin/env python3
"""Extract behavior for Medellín: derive claims from archived copies in sources/.

Two kinds of record carry numbers. The Departamento Administrativo de Planeación's follow-ups of the
2024-2027 indicative plan ("Seguimiento Plan Indicativo", to 31 December 2025 and to 31 October 2026)
and the plan as formulated give, for each indicator, a baseline, a four-year target, yearly targets and
results. Three road indicators are read here: 4.1.3 "Estado de la malla vial", a 0 to 10 score that the
Secretaría de Infraestructura Física computes in its SGVial system from the International Roughness Index
(IRI); 4.1.1.2, kilometres of urban road maintained; and 4.1.1.3, kilometres of rural road intervened.
Both follow-ups give the 2024 and 2025 results, so each is read from one and checked against the other.
Cumulative indicators (FC "A") report the running total, so a year's own figure is the difference of two
running totals; it is checked against the kilometres the observations give for that year.

The city's press room supplies the rest: pothole counts under two administrations, a 2020 baseline of
roads in fair or bad state, a count of residents' reports through the ReportesMed app, and peso amounts
for road contracts. Publication dates are read from each page's article:published_time meta tag in the
archived HTML. Peso amounts are written as spending in COP, which the kind_units check does not yet
accept, so extract_common holds them (they are listed in notes.md and the dossier says so).

Not written: the indicator for urban roads built and improved (4.1.1.1) is new construction, not
maintenance; the network length figures in two news items (kilometres, linear metres) are given without
a method and disagree in unit; the 2023 contract article's kilometre and pothole figures are targets for
a six-month contract. Spanish terms are kept in each method so a reader can check the original wording.

Run with: python3 -I scripts/extract_medellin.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num_es, run  # noqa: E402

SLUG = "medellin"
DIC25 = "medellin-plan-indicativo-sgto-2025-12"
OCT26 = "medellin-plan-indicativo-sgto-2026-10"
FORM = "medellin-plan-indicativo-formulacion"
N = r"([\d.]+(?:,\d+)?)"
INDEX = dict(
    name="Estado de la malla vial (road network state score), indicator 4.1.3 of the 2024-2027 indicative plan, "
         "computed in the Secretaría de Infraestructura Física's SGVial road management system",
    scale="0 to 10 (stated in the October 2026 follow-up); higher is better (the indicator's sense is 'creciente')",
    network_share_surveyed=NOT_STATED,
    survey_method=("Computed in SGVial from the International Roughness Index (IRI) of the urban and rural "
                   "flexible-pavement network, by kilometres in excellent, good, acceptable or bad state; the "
                   "record is updated as interventions are loaded, so the score rises with maintenance work as "
                   "well as with any new measurement. The follow-ups do not say when roughness was last measured "
                   "in the field."))
INDEX_CAVEAT = ("The score is the city's own composite of roughness bands, not a PCI, and the follow-ups say it is "
                "updated when maintenance works are recorded, so a rise can reflect recorded work rather than a new "
                "survey. A December 2025 city news item says the road inventory and diagnosis had not been updated "
                "in the field since 2014 and that a new one was contracted in 2025. Rigid and unpaved roads are not "
                "in the score.")
PHRASE = {"med-road-state-score-2023": "as the plan's baseline at the end of 2023",
          "med-road-state-score-2024": "at the end of 2024", "med-road-state-score-2025": "at the end of 2025",
          "med-road-state-score-oct-2026": "at 31 October 2026"}
PRESS = "A city press item, not a plan follow-up or audit; the count is the Secretaría de Infraestructura Física's own."


def published(arc):
    raw = arc.path.read_bytes().decode("utf-8", "replace")
    m = re.search(r'article:published_time" content="(\d{4}-\d{2}-\d{2})T', raw)
    if not m:
        raise ExtractError(f"no publication date in {arc.entry['id']}")
    return m.group(1)


def row(arc, code, name, unit, cols, what):
    """The numbers after an indicator's code, name, unit, FC and sense, up to the two percentages."""
    g = arc.groups(re.escape(code) + r" " + name + r" " + unit + r" A C " + r" ".join([N] * cols) +
                   r" ([\d,]+)% ([\d,]+)%", what)
    return [num_es(x) for x in g[:cols]], [num_es(x) for x in g[cols:]]


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Indicative plan follow-ups: indicator 4.1.3, road network state score -------------------
    d25 = led.arc(DIC25)
    d25.require(r"Seguimiento Plan Indicativo Diciembre 31 de 2025", "December 2025 title")
    o26 = led.arc(OCT26)
    o26.require(r"Seguimiento Plan Indicativo octubre 31 de 2026", "October 2026 title")
    o26.require(r"Forma de cálculo del Cumplimiento y el Avance Físico\. Puede ser: NoA: No Acumulada; A: Acumulado",
                "FC glossary")
    form = led.arc(FORM)

    (lb, meta, m25, l24, l25, acc25), (c25, av25) = row(d25, "4.1.3", "Estado de la malla vial", "Número", 6,
                                                        "4.1.3 row, Dec 2025")
    (lb2, meta2, m26, l24b, l25b, l26, acc26), (c26, av26) = row(o26, "4.1.3", "Estado de la malla vial", "Número", 7,
                                                                 "4.1.3 row, Oct 2026")
    if (lb, meta, l24, l25) != (lb2, meta2, l24b, l25b):
        raise ExtractError(f"4.1.3 baseline, target or results differ between follow-ups: {lb, meta, l24, l25} "
                           f"vs {lb2, meta2, l24b, l25b}")
    if abs(round(100 * acc26 / meta, 1) - av26) > 0.1 or abs(round(100 * acc25 / m25, 1) - c25) > 0.1:
        raise ExtractError("4.1.3 percentages do not reproduce")
    stated = num_es(o26.get(r"registra actualmente un valor de ([\d,]+) en una escala de 0 a 10", "0-10 scale"))
    if stated != l26:
        raise ExtractError(f"4.1.3 text value {stated} differs from table {l26}")
    o26.require(r"con base en el Índice de Rugosidad Internacional \(IRI\) de la red vial urbana y rural con pavimento "
                r"flexible", "IRI basis")
    d25.require(r"El parámetro principal a evaluar es el IRI \(Índice de Rugosidad Internacional\)", "IRI in 2025")
    fg = form.groups(r"4\.1\.3 Estado de la malla vial Número A C " + r" ".join([N] * 6), "4.1.3 formulation row")
    flb, fmeta, f24, f25, f26, f27 = [num_es(x) for x in fg]
    if (flb, fmeta, f25, f26, f27) != (lb, meta, m25, m26, meta):
        raise ExtractError(f"formulation targets differ from follow-ups: {fg}")

    for cid, val, period, src, how in (
            ("med-road-state-score-2023", lb, "baseline (end of 2023)", DIC25,
             "the baseline column (LB), which the glossary defines as the 2020-2023 figure or the inventory at the "
             "close of 2023"),
            ("med-road-state-score-2024", l24, "2024 (to 31 December)", DIC25, "the 'Logro 2024' column"),
            ("med-road-state-score-2025", l25, "2025 (to 31 December)", DIC25, "the 'Logro 2025' column"),
            ("med-road-state-score-oct-2026", l26, "2026 (to 31 October)", OCT26,
             "the 'Logro octubre 2026' column; the observation gives the same value 'en una escala de 0 a 10'")):
        year = re.search(r"20\d\d", period).group(0)
        claims.append(led.base(
            src, id=cid,
            statement=f"Medellín's road network state score (Estado de la malla vial) was {val} on a scale of 0 to 10 "
                      f"{PHRASE[cid]}, in the city's indicative plan follow-up.",
            value=val, unit="score (0 to 10)", period=period, kind="measured_condition",
            condition_index=dict(INDEX, survey_year=f"not stated; value as recorded in SGVial for {year}"),
            method=f"Indicator 4.1.3 row of the plan follow-up, {how}. The 2024 and 2025 results, the baseline and the "
                   f"four-year target are identical in the December 2025 and October 2026 follow-ups.",
            confidence="provisional", caveats=INDEX_CAVEAT))
    claims.append(led.base(
        FORM, id="med-road-state-score-target-2027",
        statement=f"Medellín's 2024-2027 indicative plan sets a target of {meta} for the road network state score by "
                  f"2027, from a baseline of {lb}, with yearly targets of {f24}, {f25}, {f26} and {f27}.",
        value=meta, unit="score (0 to 10)", period="2024-2027 plan", kind="policy",
        method="Indicator 4.1.3 row of the plan as formulated (baseline, four-year target and the targets for 2024 to "
               "2027); the follow-ups repeat the baseline and four-year target, and their 2025 and 2026 targets match.",
        confidence="provisional",
        caveats="A target, not a measurement. " + INDEX_CAVEAT))

    # ---- Indicators 4.1.1.2 (urban road maintained) and 4.1.1.3 (rural road intervened) --------------
    for code, label, cid, word, place in (
            ("4.1.1.2", r"Infraestructura vial urbana mantenida", "urban-road-maintained", "maintained", "urban"),
            ("4.1.1.3", r"Infraestructura vial rural intervenida", "rural-road-intervened", "intervened", "rural")):
        (lb_, meta_, m25_, a24, a25, acc_), _ = row(d25, code, label, "Kilómetros", 6, f"{code} row, Dec 2025")
        (lb_b, meta_b, m26_, a24b, a25b, a26, acc26_), _ = row(o26, code, label, "Kilómetros", 7, f"{code} row, Oct 2026")
        if (lb_, meta_, a24, a25) != (lb_b, meta_b, a24b, a25b) or a25 != acc_ or a26 != acc26_:
            raise ExtractError(f"{code} rows disagree: {lb_, meta_, a24, a25, acc_} vs {lb_b, meta_b, a24b, a25b, a26}")
        year25 = round(a25 - a24, 2)
        pat = (r"Logramos el mantenimiento de ([\d,]+) Km de infraestructura vial urbana" if place == "urban" else
               r"Logramos la intervención de ([\d,]+) Km de infraestructura vial rural")
        said = num_es(d25.get(pat, f"{code} 2025 kilometres in observation"))
        if abs(said - year25) > 0.01:
            raise ExtractError(f"{code}: running totals give {year25} km for 2025, observation says {said}")
        common = (f"Indicator {code} is cumulative (FC 'A'): each column is the running total since 1 January 2024.")
        cav = ("Kilometres of road on which the city recorded work, as reported by the Secretaría de Infraestructura "
               "Física; the follow-ups do not say whether a kilometre is of road or of lane, or what share of it was "
               "resurfaced rather than patched. A count of work, not a measure of the road network's state.")
        claims.append(led.base(
            DIC25, id=f"med-{cid}-2024",
            statement=f"Medellín reported {a24} kilometres of {place} road {word} in 2024, in its indicative plan follow-up.",
            value=a24, unit="kilometres of road", period="2024", kind="program_output",
            method=f"{common} Read from the 'Logro 2024' column of the {code} row; the October 2026 follow-up gives the same.",
            confidence="provisional", caveats=cav))
        claims.append(led.base(
            DIC25, id=f"med-{cid}-2025",
            statement=f"Medellín reported {said} kilometres of {place} road {word} in 2025, in its indicative plan follow-up.",
            value=said, unit="kilometres of road", period="2025", kind="program_output",
            method=f"{common} The 2025 running total ({a25}) less the 2024 total ({a24}); the observation states "
                   f"the same {said} km for 2025.",
            confidence="provisional", caveats=cav))
        claims.append(led.base(
            OCT26, id=f"med-{cid}-to-oct-2026",
            statement=f"Medellín reported {a26} kilometres of {place} road {word} from January 2024 to 31 October 2026, "
                      f"against a four-year target of {meta_} kilometres, in its indicative plan follow-up.",
            value=a26, unit="kilometres of road", period="1 January 2024 to 31 October 2026", kind="program_output",
            method=f"{common} Read from the 'Logro Acumulado' column of the {code} row of the October 2026 follow-up; "
                   f"the four-year target is the 'Meta 2024-2027' column.",
            confidence="provisional", caveats=cav))

    # ---- Press room: potholes filled --------------------------------------------------------------
    a = led.arc("medellin-23000-huecos")
    n = num_es(a.get(r"ya suman más de ([\d.]+) baches intervenidos en lo que va de la administración", "23,000"))
    day = published(a)
    claims.append(led.base(
        "medellin-23000-huecos", id="med-potholes-admin-to-oct-2026",
        statement=f"Medellín's city government said it had intervened more than {n:,} potholes since the administration "
                  f"began in 2024, in a news item published on {day}.",
        value=n, unit="potholes (lower bound)", period=f"January 2024 to {day} (publication date)", kind="program_output",
        method="Read from the news item: 'ya suman más de ... baches intervenidos en lo que va de la administración'. "
               "The date is the page's article:published_time.",
        confidence="provisional",
        caveats=PRESS + " A rounded lower bound ('más de'). 'Intervenido' does not say whether a repair is temporary "
                        "or permanent, and the item says this round of patching used cold asphalt mix for the first time."))
    a = led.arc("medellin-14970-huecos-30km")
    n = num_es(a.get(r"ya hemos tapado más de ([\d.]+) huecos", "14,970"))
    day = published(a)
    claims.append(led.base(
        "medellin-14970-huecos-30km", id="med-potholes-admin-to-sep-2025",
        statement=f"Medellín's Secretary of Physical Infrastructure said the city had filled more than {n:,} potholes, "
                  f"in a news item published on {day}.",
        value=n, unit="potholes (lower bound)", period=f"January 2024 to {day} (publication date)", kind="program_output",
        method="Read from the secretary's quoted statement: 'ya hemos tapado más de ... huecos'. The item does not "
               "give a start date; the administration began in January 2024.",
        confidence="provisional",
        caveats=PRESS + " A lower bound in a quotation; the start of the count is not stated."))
    a = led.arc("medellin-2180-huecos-2024")
    n = num_es(a.get(r"ha intervenido más de ([\d.]+) huecos en 2024", "2,180"))
    day = published(a)
    claims.append(led.base(
        "medellin-2180-huecos-2024", id="med-potholes-2024-to-jul",
        statement=f"Medellín's city government said it had intervened more than {n:,} potholes in 2024, in a news item "
                  f"published on {day}.",
        value=n, unit="potholes (lower bound)", period=f"1 January 2024 to {day} (publication date)",
        kind="program_output",
        method="Read from the item's caption and title: 'ha intervenido más de ... huecos en 2024'.",
        confidence="provisional",
        caveats=PRESS + " A partial-year lower bound. The same item announces a contract to fill more than 5,000 more."))
    a = led.arc("medellin-20000-huecos-tres-anos")
    n = num_es(a.get(r"Durante lo que va del cuatrienio, ([\d.]+) huecos han sido reparchados", "20,619"))
    a.require(r"el año 2022 cierra con un balance positivo", "2022 close")
    q = num_es(a.get(r"Tenemos ([\d.]+) reportes y ([\d.]+) huecos intervenidos", "quoted pair", 2))
    if q != n:
        raise ExtractError(f"three-year pothole counts disagree: {n} vs {q}")
    day = published(a)
    claims.append(led.base(
        "medellin-20000-huecos-tres-anos", id="med-potholes-2020-2022",
        statement=f"Medellín's city government said {n:,} potholes were patched in urban and rural roads in the 2020-2023 "
                  f"term up to the close of 2022, in a news item published on {day}.",
        value=n, unit="potholes", period="2020 to 2022 (the previous administration's first three years)",
        kind="program_output",
        method="Read from 'Durante lo que va del cuatrienio, ... huecos han sido reparchados'; the secretary's quotation "
               "repeats the same count.",
        confidence="provisional",
        caveats=PRESS + " From the previous administration (2020-2023), so not a continuous series with the counts "
                        "since 2024."))
    reps = num_es(a.get(r"se han recibido cerca de ([\d.]+) solicitudes", "ReportesMed requests"))
    q = num_es(a.get(r"Tenemos ([\d.]+) reportes y", "quoted reports"))
    if q != reps:
        raise ExtractError(f"ReportesMed counts disagree: {reps} vs {q}")
    a.require(r"existen varios ciudadanos reportando el mismo hueco", "duplicates")
    claims.append(led.base(
        "medellin-20000-huecos-tres-anos", id="med-reportesmed-requests-2020-2022",
        statement=f"Medellín's city government said it had received about {reps:,} road requests from residents through "
                  f"the ReportesMed app in the 2020-2023 term up to the close of 2022, in a news item published on {day}.",
        value=reps, unit="requests", period="2020 to 2022 (the previous administration's first three years)",
        kind="reported_demand",
        method="Read from 'mediante esta plataforma, se han recibido cerca de ... solicitudes'; the secretary's quotation "
               "repeats it as 'reportes'.",
        confidence="provisional",
        caveats="A rounded count ('cerca de') in a press item. The secretary says many reports are duplicates of the same "
                "pothole and that some turn out to be utility damage passed to other companies. A count of what "
                "residents reported, which depends on app use and trust; it does not measure the state of the roads."))

    # ---- Press room, February 2021: the 2020 baseline and 2020 output --------------------------------
    a = led.arc("medellin-inversion-2021-98422")
    day = published(a)
    share = int(a.get(r"recibió el (\d+) % del total de la malla vial en regular y mal estado", "31 percent"))
    claims.append(led.base(
        "medellin-inversion-2021-98422", id="med-fair-or-bad-share-2020",
        statement=f"Medellín's city government said {share} percent of the road network was in fair or bad state "
                  f"('regular y mal estado') when the administration took office in 2020, in a news item published on {day}.",
        value=share, unit="percent", period="2020 (start of the 2020-2023 administration)", kind="measured_condition",
        condition_index=dict(name="Share of the road network in fair or bad state ('regular y mal estado'), as stated by "
                                  "the city", scale="not stated", survey_year="not stated (described as the state in 2020)",
                             network_share_surveyed=NOT_STATED, survey_method=NOT_STATED),
        method="Read from 'Medellín Futuro recibió el ... % del total de la malla vial en regular y mal estado'.",
        confidence="provisional",
        caveats="A single sentence in a press item, with no index, survey date or method; it does not say whether the "
                "share is by length or area. Not comparable with the 0 to 10 score in the plan follow-ups."))
    n20 = num_es(a.get(r"lo que permitió repavimentar \d+ kilómetros de vía, intervenir ([\d.]+) huecos", "2020 potholes"))
    km20 = int(a.get(r"lo que permitió repavimentar (\d+) kilómetros de vía", "2020 km"))
    claims.append(led.base(
        "medellin-inversion-2021-98422", id="med-potholes-2020",
        statement=f"Medellín's city government said its 2020 maintenance contracts let it intervene {n20:,} potholes and "
                  f"repave {km20} kilometres of road in 2020, in a news item published on {day}.",
        value=n20, unit="potholes", period="2020", kind="program_output",
        method="Read from 'lo que permitió repavimentar ... kilómetros de vía, intervenir ... huecos'.",
        confidence="provisional",
        caveats=PRESS + " The item says the maintenance contract ended in September 2020 and the last quarter was "
                        "worked by the city's own small crew."))
    reg = num_es(a.get(r"Tenemos en nuestro registro único de información el reporte de ([\d.]+) huecos", "registry"))
    claims.append(led.base(
        "medellin-inversion-2021-98422", id="med-pothole-registry-feb-2021",
        statement=f"Medellín's Secretary of Physical Infrastructure said the city's single information registry held "
                  f"reports of {reg:,} potholes, in a news item published on {day}.",
        value=reg, unit="potholes on record", period=f"as of {day} (publication date)", kind="backlog",
        method="Read from the secretary's quotation: 'Tenemos en nuestro registro único de información el reporte de ... "
               "huecos'.",
        confidence="provisional",
        caveats="A quoted figure in a press item. The registry holds reported potholes, so the count depends on how many "
                "residents report and on duplicates; it is neither a survey of the network nor a measure of its state."))

    # ---- Spending in Colombian pesos (held by extract_common until the check accepts COP) -------------
    for src, cid, pat, period, what in (
            ("medellin-inversion-2021-98422", "med-contracts-2021",
             r"adjudicó contratos por \$([\d.]+) millones que permiten una atención continua", "2021",
             "road maintenance contracts awarded for 2021"),
            ("medellin-inversion-2021-98422", "med-contracts-2020",
             r"En 2020, se invirtieron \$([\d.]+) millones en contratos para la conservación", "2020",
             "conservation and maintenance contracts in 2020"),
            ("medellin-inversion-malla-vial-diez-anos", "med-contract-2023",
             r"Por un valor de \$([\d.]+) millones, el Distrito adjudicó el contrato", "2023",
             "the road renewal contract awarded in June 2023"),
            ("medellin-14970-huecos-30km", "med-contract-2025",
             r"Con una inversión superior a \$([\d.]+) millones, la Administración Distrital avanza", "2025",
             "the 2025 road rehabilitation and maintenance contract (lower bound)"),
            ("medellin-2180-huecos-2024", "med-plan-2024-2027-road-maintenance",
             r"contempla m\S+ de \$([\d.]+) millones para el mantenimiento de la malla vial", "2024-2027",
             "road maintenance in the 2024-2027 development plan (lower bound)"),
            ("medellin-diagnostico-malla-vial", "med-diagnosis-contract-2025",
             r"El contrato N\.° \d+ de 2025, por más de \$([\d.]+) millones", "2025",
             "the 2025 contract for a road inventory and condition diagnosis (lower bound)")):
        v = num_es(led.arc(src).get(pat, cid))
        claims.append(led.base(
            src, id=cid,
            statement=f"Medellín's city government gives {v:,} million Colombian pesos for {what} ({period}).",
            value=v, unit="million COP", period=period, kind="spending",
            method=f"Read from the news item: /{pat}/.", confidence="provisional",
            caveats="A press figure in pesos of its year, not audited expenditure."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

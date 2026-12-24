#!/usr/bin/env python3
"""Extract behavior for Mexico City: derive claims from archived copies in sources/.

Mexico City's public record on potholes is a run of government campaigns, and every figure archived
here reaches us through the press quoting the city's Secretaría de Obras y Servicios (Sobse) or the
head of government. The one primary document listed, Sobse's paper on maintaining the primary road
network, could not be fetched. So every claim below is provisional and its method names the article
and the official it quotes.

Four articles carry figures:
- Expansión Política, 28 January 2025: the first Bachetón's goal and the count attended by mid-January.
- Expansión Política, 1 July 2025: the Mega Bachetón's count on primary roads at the end of June.
- Expansión Política, 4 September 2025: the head of government's first report (5 October 2024 to
  30 August 2025), the campaigns' goals, the May 2025 progress figure and the night campaign's goal.
- Xataka México, 22 April 2026: the Cualli Ohtli resurfacing programme on primary roads.

Peso amounts (the campaigns' investment, the 2026 asphalt budget and others) are built here and held
back by extract_common because the kind_units check does not yet read Mexican pesos as a currency
(proposal 2026-12-13-001). The two INFO CDMX open data diagnostics (2023, 2024) describe the city's
open data practice and hold no pothole or road figure. The INEGI perception figures in the January
article are residents' opinions in a sample survey, which is neither a measure of the pavement nor a
count of requests, and are not extracted. See cities/mexico-city/notes.md.

Run with: python3 -I scripts/extract_mexico_city.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "mexico-city"
JAN = "expansion-inegi-baches-2025"
JUL = "expansion-bacheton-94pct-2025"
SEP = "expansion-cuarta-estrategia-2025"
APR = "xataka-repavimentacion-gasto"
JAN_DOC = "an Expansión Política article of 28 January 2025"
JUL_DOC = "an Expansión Política article of 1 July 2025 reporting Sobse's figures"
SEP_DOC = "an Expansión Política article of 4 September 2025"
APR_DOC = "a Xataka México article of 22 April 2026"
MXN = "million Mexican pesos"
PRESS = ("Reported by the press from government statements; the primary government document was not archived. ")
ATTENDED = ("'Atendidos' (attended) is the government's word; the articles do not define it or say whether a repair is "
            "temporary or permanent, and they give no independent check. ")


def es_int(s):
    """A Spanish count such as '257 mil 214' or '170,000'."""
    s = s.strip()
    if " mil " in s:
        hi, lo = s.split(" mil ")
        return int(hi) * 1000 + int(lo)
    return num(s)


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Expansión, 28 January 2025: the first Bachetón --------------------------------------------
    j = led.arc(JAN)
    j.require(r"Capitalinos aún ven los baches como un problema pese a programa", "January article title")
    goal1, colonias = (num(x) for x in j.groups(
        r"16 de octubre de 2024 la jefa de gobierno, Clara Brugada, dio el banderazo de salida al programa .{1,3}Bachetón.{1,3}, "
        r"con el cual también se delineó la meta de atender ([\d,]+) baches en (\d+) colonias", "Bachetón goal"))
    claims.append(led.base(
        JAN, id="mx-bacheton-goal-2024",
        statement=f"Mexico City's first Bachetón, launched on 16 October 2024, set a goal of attending {goal1:,} potholes in "
                  f"{colonias} neighbourhoods (colonias) and on primary roads, in 2024.",
        value=goal1, unit="potholes", period="2024", kind="policy",
        method=f"Read from {JAN_DOC} ('la meta de atender 42,000 baches en 56 colonias'); the 4 September 2025 article "
               "gives the same goal and adds 169 primary or controlled-access roads.",
        confidence="provisional",
        caveats=PRESS + "A goal announced at launch, not a result. The programme was run by Sobse with the 16 boroughs."))
    sep = led.arc(SEP)
    sep.require(r"La primera meta fue reparar 42,000 baches en 56 colonias y 169 vías primarias", "goal repeated in September")
    first = num(j.get(r"reportó la atención de más de ([\d,]+) baches desde el lanzamiento del programa", "attended by mid-January"))
    j.require(r"Hasta mediados de enero de 2024, la Secretaría de Obras y Servicios", "date as printed")
    claims.append(led.base(
        JAN, id="mx-bacheton-attended-jan-2025",
        statement=f"Mexico City's works secretariat reported attending more than {first:,} potholes between Bachetón's launch "
                  "in October 2024 and mid-January 2025.",
        value=first, unit="potholes attended", period="2024-10 to 2025-01", kind="program_output",
        method=f"Read from {JAN_DOC} ('reportó la atención de más de 42,000 baches desde el lanzamiento del programa').",
        confidence="provisional",
        caveats=PRESS + ATTENDED + "The article prints 'mediados de enero de 2024', but it was published on 28 January 2025 "
                "and the programme began in October 2024, so January 2025 is meant. A lower bound ('more than'), equal to the "
                "programme's goal."))

    # ---- Expansión, 4 September 2025: first government report and the campaigns ----------------------
    sep.require(r"CDMX pone en marcha cuarta estrategia para acabar con los baches", "September article title")
    total = es_int(sep.get(
        r"del 5 de octubre de 2024 al 30 de agosto de 2025, se atendieron (\d+ mil \d+) baches", "first report count"))
    sep.require(r"En el primer informe de la jefa de gobierno, entregado el pasado 1 de septiembre", "first report")
    claims.append(led.base(
        SEP, id="mx-potholes-attended-2024-2025",
        statement=f"Mexico City's head of government reported that {total:,} potholes were attended from 5 October 2024 to "
                  "30 August 2025, under the Bachetón and Mega Bachetón campaigns.",
        value=total, unit="potholes attended", period="2024-10-05 to 2025-08-30", kind="program_output",
        method=f"Read from {SEP_DOC} quoting the head of government's first report to the city Congress of 1 September 2025 "
               "('se atendieron 257 mil 214 baches').",
        confidence="provisional",
        caveats=PRESS + ATTENDED + "The report itself was not archived. It counts potholes on roads the city government "
                "repairs; the boroughs repair secondary streets and their counts are not included as far as the article says."))
    area = float(sep.get(r"una superficie de más de ([\d.]+) millones de metros cuadrados de asfalto", "area"))
    claims.append(led.base(
        SEP, id="mx-pothole-area-2024-2025",
        statement=f"The potholes attended in Mexico City from October 2024 to August 2025 covered more than {area} million square "
                  "metres of asphalt, according to the head of government's first report.",
        value=area, unit="million square metres", period="2024-10-05 to 2025-08-30", kind="program_output",
        method=f"Read from {SEP_DOC} ('una superficie de más de 1.02 millones de metros cuadrados de asfalto').",
        confidence="provisional", caveats=PRESS + "A lower bound ('more than')."))
    invest = num(sep.get(r"una inversión por ([\d,]+) millones de pesos dentro de los programas", "campaign investment"))
    claims.append(led.base(
        SEP, id="mx-pothole-campaigns-investment-2024-2025",
        statement=f"Mexico City reported investing {invest:,} million pesos in the Bachetón and Mega Bachetón campaigns from "
                  "October 2024 to August 2025.",
        value=invest, unit=MXN, period="2024-10-05 to 2025-08-30", kind="spending",
        method=f"Read from {SEP_DOC} ('una inversión por 1,500 millones de pesos').",
        confidence="provisional", caveats=PRESS + "Mexican pesos; no conversion is made."))
    mega_goal, mega_roads, mega_days = (num(x) for x in sep.groups(
        r"Mega Bachetón.{1,3}, con la meta de reparar (\d+) mil baches en (\d+) vías primarias en menos de (\d+) días",
        "Mega Bachetón goal"))
    mega_goal *= 1000
    claims.append(led.base(
        SEP, id="mx-mega-bacheton-goal-2025",
        statement=f"Mexico City's Mega Bachetón, launched in March 2025, aimed to repair {mega_goal:,} potholes on {mega_roads} "
                  f"primary roads in under {mega_days} days in 2025.",
        value=mega_goal, unit="potholes", period="2025", kind="policy",
        method=f"Read from {SEP_DOC} ('con la meta de reparar 183 mil baches en 217 vías primarias en menos de 120 días').",
        confidence="provisional",
        caveats=PRESS + "A goal, not a result. The 1 July 2025 article gives the goal as 186,432 potholes planned at the start "
                "of the programme."))
    may = num(sep.get(r"en mayo de 2025, casi al inicio de las lluvias, la Sobse reportó un avance de apenas (\d+)% del programa",
                      "May progress"))
    claims.append(led.base(
        SEP, id="mx-mega-bacheton-progress-may-2025",
        statement=f"Mexico City's works secretariat reported the Mega Bachetón {may} percent complete in May 2025.",
        value=may, unit="percent of the programme goal", period="2025-05", kind="program_output",
        method=f"Read from {SEP_DOC} ('la Sobse reportó un avance de apenas 46% del programa').",
        confidence="provisional", caveats=PRESS + "The article does not say what the percentage is measured against."))
    sep.require(r"El 31 de julio, la Secretaría de Obras declaró la conclusión del programa", "July 31 conclusion")
    night_km, night_days = (num(x) for x in sep.groups(
        r"La meta es alcanzar ([\d,]+) kilómetros de bacheo en (\d+) días", "night campaign goal"))
    claims.append(led.base(
        SEP, id="mx-night-bacheo-goal-2025",
        statement=f"Mexico City's night pothole campaign on primary roads, announced on 20 August 2025, aimed at {night_km:,} "
                  f"kilometres of patching in {night_days} days in 2025.",
        value=night_km, unit="kilometres of patching", period="2025", kind="policy",
        method=f"Read from {SEP_DOC} ('La meta es alcanzar 1,000 kilómetros de bacheo en 100 días').",
        confidence="provisional",
        caveats=PRESS + "A goal, not a result; crews were to work from 10 PM to 5 AM, ending in November 2025. No result was "
                "archived."))
    repave = num(sep.get(r"Dijo que entre 2025 y 2026 se repavimentarán (\d+) kilómetros", "repaving goal"))
    claims.append(led.base(
        SEP, id="mx-repaving-goal-2025-2026",
        statement=f"Mexico City's head of government said in September 2025 that {repave} kilometres of primary roads would be "
                  "resurfaced in 2025 and 2026.",
        value=repave, unit="kilometres of primary road", period="2025-2026", kind="policy",
        method=f"Read from {SEP_DOC} ('entre 2025 y 2026 se repavimentarán 250 kilómetros').",
        confidence="provisional",
        caveats=PRESS + "A goal. The head of government called patching a temporary solution and resurfacing the remedy."))

    # ---- Expansión, 1 July 2025: Mega Bachetón at the end of June -------------------------------------
    jl = led.arc(JUL)
    jl.require(r"Autoridades de CDMX reportan 94% de avance", "July article title")
    june, planned = (num(x) for x in jl.groups(
        r"al cierre de junio, fueron atendidos más de ([\d,]+) baches de los ([\d,]+) planteados en el inicio del programa",
        "June count"))
    pct = num(jl.get(r"lo que representa un avance del (\d+)% del programa", "June progress"))
    if not (0.9 < june / planned < 0.95):
        raise ExtractError(f"June count {june} against {planned} planned is outside the range the article implies")
    claims.append(led.base(
        JUL, id="mx-mega-bacheton-attended-june-2025",
        statement=f"Mexico City's works secretariat reported attending more than {june:,} potholes on primary roads by the end "
                  "of June 2025 under the Mega Bachetón.",
        value=june, unit="potholes attended", period="2025-03 to 2025-06", kind="program_output",
        method=f"Read from {JUL_DOC} ('al cierre de junio, fueron atendidos más de 170,000 baches de los 186,432 planteados').",
        confidence="provisional",
        caveats=PRESS + ATTENDED + f"A lower bound. Sobse called it {pct} percent of the programme; 170,000 of 186,432 is "
                "about 91 percent, so the stated share is not simply this ratio."))
    claims.append(led.base(
        JUL, id="mx-mega-bacheton-progress-june-2025",
        statement=f"Mexico City's works secretariat called the Mega Bachetón {pct} percent complete at the end of June 2025.",
        value=pct, unit="percent of the programme", period="2025-06", kind="program_output",
        method=f"Read from {JUL_DOC} ('lo que representa un avance del 94% del programa').",
        confidence="provisional",
        caveats=PRESS + "The article does not say what the percentage is measured against; more than 170,000 of the 186,432 "
                "planned would be about 91 percent."))
    claims.append(led.base(
        JUL, id="mx-mega-bacheton-planned-2025",
        statement=f"Mexico City's works secretariat planned {planned:,} potholes on primary roads at the start of the Mega "
                  "Bachetón in March 2025.",
        value=planned, unit="potholes", period="2025", kind="policy",
        method=f"Read from {JUL_DOC} ('de los 186,432 planteados en el inicio del programa en marzo').",
        confidence="provisional",
        caveats=PRESS + "The 4 September 2025 article gives the goal as 183,000; the two differ."))
    roads, days = (num(x) for x in jl.groups(r"en (\d+) días fueron intervenidas (\d+) vialidades primarias", "roads worked")[::-1])
    claims.append(led.base(
        JUL, id="mx-mega-bacheton-roads-2025",
        statement=f"Mexico City's works secretariat reported work on {roads} primary roads in {days} days of the Mega Bachetón "
                  "in 2025.",
        value=roads, unit="primary roads", period="2025", kind="program_output",
        method=f"Read from {JUL_DOC} ('en 120 días fueron intervenidas 217 vialidades primarias').",
        confidence="provisional",
        caveats=PRESS + "Equal to the number of roads in the programme's goal. Says nothing about how much of each road was "
                "repaired."))

    # ---- Xataka México, 22 April 2026: Cualli Ohtli resurfacing ----------------------------------------
    x = led.arc(APR)
    x.require(r"CDMX gastó 4 mil millones de pesos para pavimentar", "April article title")
    done_m2, done_pct = x.groups(
        r"Ciudad de México ya renovó ([\d.]+) millones de metros cuadrados de vialidades primarias \. Esa cifra equivale a (\d+)% "
        r"de la meta del programa Cualli Ohtli", "area renewed")
    done_m2, done_pct = float(done_m2), num(done_pct)
    goal_km, goal_m2 = x.groups(r"La meta total contempla (\d+) kilómetros lineales y ([\d.]+) millones de metros cuadrados",
                                "Cualli Ohtli goal")
    goal_km, goal_m2 = num(goal_km), float(goal_m2)
    if round(100 * done_m2 / goal_m2) != done_pct:
        raise ExtractError(f"{done_m2} of {goal_m2} is not {done_pct} percent")
    claims.append(led.base(
        APR, id="mx-cualli-ohtli-area-renewed-2026",
        statement=f"Mexico City had renewed {done_m2} million square metres of primary roads under the Cualli Ohtli resurfacing "
                  "programme by April 2026.",
        value=done_m2, unit="million square metres", period="2025-10 to 2026-04", kind="program_output",
        method=f"Read from {APR_DOC} ('ya renovó 2.8 millones de metros cuadrados de vialidades primarias'); it is {done_pct} "
               "percent of the programme's 3.5 million square metre goal, as the article says.",
        confidence="provisional",
        caveats="Reported by the press, apparently from government figures; no government document was archived. Work began "
                "in October 2025 at night and removes 7.5 centimetres of old surface before laying new asphalt."))
    claims.append(led.base(
        APR, id="mx-cualli-ohtli-goal-area",
        statement=f"Mexico City's Cualli Ohtli programme aims to resurface {goal_m2} million square metres of primary roads, "
                  f"{goal_km} linear kilometres, by the end of May 2026.",
        value=goal_m2, unit="million square metres", period="2025-10 to 2026-05", kind="policy",
        method=f"Read from {APR_DOC} ('La meta total contempla 250 kilómetros lineales y 3.5 millones de metros cuadrados').",
        confidence="provisional",
        caveats="Reported by the press. The article says the goal covers about a quarter of the primary road network, and "
                "that another phase is to begin in October 2026."))
    km_done = num(x.get(r"Los trabajos ya alcanzaron (\d+) kilómetros", "km reached"))
    claims.append(led.base(
        APR, id="mx-cualli-ohtli-km-2026",
        statement=f"Mexico City's Cualli Ohtli resurfacing had reached {km_done} kilometres of primary roads by April 2026.",
        value=km_done, unit="kilometres of primary road", period="2025-10 to 2026-04", kind="program_output",
        method=f"Read from {APR_DOC} ('Los trabajos ya alcanzaron 224 kilómetros').",
        confidence="provisional",
        caveats="Reported by the press. The article does not say whether these are linear kilometres, as the 250 kilometre "
                "goal is."))
    shifts, fronts, nights = (es_int(x.get(r"el registro suma (\d+ mil \d+) jornadas nocturnas", "night shifts")),
                              *(num(v) for v in x.groups(r"con (\d+) frentes de trabajo por noche durante (\d+) noches",
                                                         "fronts and nights")))
    if fronts * nights != shifts:
        raise ExtractError(f"{fronts} fronts times {nights} nights is not {shifts}")
    claims.append(led.base(
        APR, id="mx-cualli-ohtli-night-shifts-2026",
        statement=f"Mexico City's Cualli Ohtli resurfacing had logged {shifts:,} night work shifts by April 2026, {fronts} work "
                  f"fronts a night over {nights} nights.",
        value=shifts, unit="night work shifts", period="2025-10 to 2026-04", kind="program_output",
        method=f"Read from {APR_DOC} ('10 mil 920 jornadas nocturnas, con 52 frentes de trabajo por noche durante 210 "
               "noches'); 52 times 210 is 10,920.",
        confidence="provisional", caveats="Reported by the press. A count of crew shifts, not of road resurfaced."))
    asphalt = num(x.get(r"cuenta con (\d+) mil millones de pesos para carpeta asfáltica durante ese año", "asphalt budget")) * 1000
    claims.append(led.base(
        APR, id="mx-asphalt-budget-2026",
        statement=f"Mexico City has {asphalt:,} million pesos for asphalt surfacing in 2026 under the Cualli Ohtli programme.",
        value=asphalt, unit=MXN, period="2026", kind="spending",
        method=f"Read from {APR_DOC} ('cuenta con 4 mil millones de pesos para carpeta asfáltica durante ese año').",
        confidence="provisional", caveats="Reported by the press. A budget, not money spent. Mexican pesos; no conversion."))
    m = x.groups(r"una bolsa plurianual de (\d) mil (\d+) millones de pesos y (\d+) millones extra para bacheo permanente",
                 "multiyear fund")
    plural, bache = int(m[0]) * 1000 + int(m[1]), num(m[2])
    claims.append(led.base(
        APR, id="mx-permanent-bacheo-fund-2026",
        statement=f"Mexico City's resurfacing programme carries {bache} million pesos extra for permanent pothole patching in 2026.",
        value=bache, unit=MXN, period="2026", kind="spending",
        method=f"Read from {APR_DOC} ('500 millones extra para bacheo permanente'), beside a multiyear fund of {plural:,} "
               "million pesos.",
        confidence="provisional", caveats="Reported by the press. A budget, not money spent. Mexican pesos; no conversion."))
    x.require(r"un fondo etiquetado de mil millones de pesos para alcaldías", "borough fund")
    boroughs = 1000  # 'mil millones' (one thousand million), written in words in the source
    claims.append(led.base(
        APR, id="mx-borough-streets-fund-2026",
        statement=f"Mexico City set aside a fund of {boroughs:,} million pesos for the boroughs' secondary streets in 2026, the "
                  "first such earmarked fund.",
        value=boroughs, unit=MXN, period="2026", kind="spending",
        method=f"Read from {APR_DOC} ('un fondo etiquetado de mil millones de pesos para alcaldías'); 'mil millones' is one "
               "thousand million.",
        confidence="provisional", caveats="Reported by the press. A budget, not money spent. Mexican pesos; no conversion."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

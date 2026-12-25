#!/usr/bin/env python3
"""Extract behavior for Santiago: derive claims from archived copies in sources/.

Greater Santiago is many comunas. Street paving is shared between the municipalities and the national
Ministry of Housing and Urbanism (Minvu), which acts in the Metropolitan Region through SERVIU
Metropolitano. What is used (sources in Spanish; methods keep the original wording):
- Minvu's release of 28 October 2026 launching the "Chao Baches" plan: the paved area to be repaired in
  its first stage, the number of comunas, the execution period and the investment. Meganoticias' report
  of 29 October 2026 is used only to cross-check those figures, since it adds none of its own.
- Minvu's release of 4 October 2018 on the change to the communal paving law: the largest repair a
  municipality may make without first presenting a project to SERVIU, and the number of municipalities
  of the region the Comptroller General sanctioned in January 2017 for repairing without that approval.
- SERVIU Metropolitano's 2018 manual of urban roads, paving and storm water (Manual de Vialidad Urbana,
  Pavimentación y Aguas Lluvias): the period in which emergency mechanized patching should be finished,
  and the length of works above which roughness (IRI) is to be measured with a laser profilometer.
- El Mercurio's report of 29 April 2019, as archived by vLex (only its opening is free to read): the
  number of comunas found by the national urban indicator system SIEDU to have more than 65 percent of
  their pavement in good condition, and the number of comunas analysed. Secondhand and national, so
  provisional.

What is not used: the plan's investment of $1.000 millones is in Chilean pesos, which extract_common.run
holds back (proposal 2026-12-13-001); it is written so the hold is logged.

Run with: python3 -I scripts/extract_santiago.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num_es, run  # noqa: E402

SLUG = "santiago"
CB = "scl-chao-baches"
MEGA = "scl-mega-chao-baches"
LEY = "scl-minvu-ley-2018"
MAN = "scl-serviu-manual-2018"
VLEX = "scl-vlex-comunas"
WORDS = {"dos": 2, "tres": 3, "cuatro": 4, "cinco": 5, "seis": 6, "ocho": 8}
CB_DOC = "Minvu's release of 28 October 2026, Ministro Poduje lanza plan \"Chao Baches\""
LEY_DOC = ("Minvu's release of 4 October 2018, Minvu presenta nueva ley que permite acelerar reparación de hoyos de "
           "emergencia en calles y veredas")
MAN_DOC = "SERVIU Metropolitano's Manual de Vialidad Urbana, Pavimentación y Aguas Lluvias (2018)"
PLAN = ("An announced plan, not work done; no report of what the first stage achieved was found. The plan covers five "
        "comunas of the Metropolitan Region, not the comuna of Santiago.")
MANUAL = ("A recommendation in a technical manual for works under SERVIU's charge in the Metropolitan Region (the text "
          "says se recomienda), not a measured time or a published service standard.")


def raw_date(a, what):
    m = re.search(r'"datePublished"\s*:\s*"(\d{4}-\d{2}-\d{2})', a.path.read_text(encoding="utf-8", errors="replace"))
    if not m:
        raise ExtractError(f"publication date not found for {what}")
    return m.group(1)


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Chao Baches, October 2026 -----------------------------------------------------------------
    cb = led.arc(CB)
    cb.require(r"Ministro Poduje lanza plan \"Chao Baches\"", "Chao Baches title")
    if raw_date(cb, CB) != "2026-10-28":
        raise ExtractError("Chao Baches release is not dated 2026-10-28")
    cb.require(r"Quinta Normal, 28 de octubre de 2026", "dateline")
    area, n_word = cb.groups(r"busca reparar más de ([\d.]+) m² de calzadas con hoyos y daños mayores en (\w+) comunas "
                             r"de la región Metropolitana", "first-stage area and comunas")
    area, n = num_es(area), WORDS[n_word]
    months_word, money = cb.groups(r"con un plazo de ejecución de (\w+) meses y una inversión de \$([\d.]+) millones",
                                   "execution period and investment")
    months, money = WORDS[months_word], num_es(money) * 1_000_000
    area2 = num_es(cb.get(r"inversión de \$[\d.]+ millones para intervenir ([\d.]+) m² de pavimentos", "area in body"))
    named = cb.get(r"en las comunas de ((?:[A-ZÁÉÍÓÚ][\w ]+, )+[A-ZÁÉÍÓÚ][\w ]+, y [A-ZÁÉÍÓÚ][\w ]+?), con un plazo",
                   "named comunas")
    if area2 != area or len(re.split(r", y |, ", named)) != n:
        raise ExtractError(f"Chao Baches body disagrees with the summary: {area2}, {named}")
    mega = led.arc(MEGA)
    if raw_date(mega, MEGA) != "2026-10-29":
        raise ExtractError("Meganoticias report is not dated 2026-10-29")
    m_n, m_area, m_money, m_months = mega.groups(
        r"considera (\w+) comunas de Santiago, donde se intervendrán más de (\d+) mil metros cuadrados de pavimento\. "
        r"Para ello, se destinarán \$([\d.]+) millones y se contempla un plazo de ejecución de (\w+) meses", "report")
    if (WORDS[m_n], int(m_area) * 1000, num_es(m_money) * 1_000_000, WORDS[m_months]) != (n, area, money, months):
        raise ExtractError("Meganoticias figures differ from Minvu's release")
    cross = "Meganoticias' report of 29 October 2026 gives the same figure."
    plan = dict(period="announced 28 October 2026", kind="policy", confidence="provisional")
    claims += [
        led.base(CB, id="scl-chao-baches-area-target",
                 statement=f"Minvu's Chao Baches plan, launched in October 2026, aims in its first stage to repair more "
                           f"than {area:,} square metres of roadway with potholes and major damage.",
                 value=area, unit="square metres of roadway (first-stage aim, a lower bound)", **plan,
                 method=f"Read from {CB_DOC}: busca reparar más de 10.000 m² de calzadas, repeated in the body as "
                        f"intervenir 10.000 m² de pavimentos. {cross}",
                 caveats=PLAN + " The works are milling and resurfacing (fresado y recapado), not patching."),
        led.base(CB, id="scl-chao-baches-comunas",
                 statement=f"The first stage of the Chao Baches plan, launched in October 2026, covers {n} comunas of "
                           "the Metropolitan Region.",
                 value=n, unit="comunas", **plan,
                 method=f"Read from {CB_DOC} (en {n_word} comunas de la región Metropolitana); the body names five: "
                        f"San Miguel, Estación Central, San Joaquín, Independencia and Quinta Normal. {cross}",
                 caveats=PLAN + " The minister said the five were chosen as the oldest comunas, closest to the "
                                "historic centre, and that a second ring of comunas would follow."),
        led.base(CB, id="scl-chao-baches-duration",
                 statement=f"Minvu set an execution period of {months} months for the first stage of the Chao Baches "
                           "plan, launched in October 2026.",
                 value=months, unit="months (planned execution period)", **plan,
                 method=f"Read from {CB_DOC}: con un plazo de ejecución de {months_word} meses; the body adds de no "
                        f"mediar retrasos vinculados al clima. {cross}",
                 caveats=PLAN + " The period is subject to weather delays, by the release's own account."),
        led.base(CB, id="scl-chao-baches-investment",
                 statement=f"Minvu announced an investment of {money:,} Chilean pesos for the first stage of the Chao "
                           "Baches plan in October 2026.",
                 value=money, unit="CLP", period="announced 28 October 2026", kind="spending",
                 confidence="provisional",
                 method=f"Read from {CB_DOC}: una inversión de $1.000 millones (1.000 million pesos). {cross}",
                 caveats=PLAN + " An announced budget, not expenditure."),
    ]

    # ---- Communal paving law change, October 2018 --------------------------------------------------
    ley = led.arc(LEY)
    if raw_date(ley, LEY) != "2018-10-04":
        raise ExtractError("the 2018 release is not dated 2018-10-04")
    ley.require(r"Minvu presenta nueva ley que permite acelerar reparación de hoyos de emergencia", "2018 title")
    cap = int(ley.get(r"establece, entre otras cosas, un tope máximo de (\d+) m2 de superficie a reparar", "repair cap"))
    if int(ley.get(r"\"eventos\" que son de hasta (\d+) m2", "cap in lead")) != cap:
        raise ExtractError("repair cap differs between lead and body")
    sanc = int(ley.get(r"sanción entregada en enero de 2017 por la Contraloría General de la República a (\d+) "
                       r"municipios de la región Metropolitana", "sanctioned municipalities"))
    claims += [
        led.base(LEY, id="scl-municipal-emergency-repair-cap",
                 statement=f"Since a 2018 change to Chile's communal paving law, a municipality may repair an emergency "
                           f"hole in a street or sidewalk of up to {cap} square metres without first presenting a "
                           "project to SERVIU, according to Minvu.",
                 value=cap, unit="square metres (largest repair without a SERVIU project)", period="2018",
                 kind="policy", confidence="provisional",
                 method=f"Read from {LEY_DOC}: un tope máximo de {cap} m2 de superficie a reparar, and in the lead, "
                        f"eventos que son de hasta {cap} m2.",
                 caveats="The ministry's account of the law, not the law's text, which was not fetched. The minister "
                         "said the power is optional for each municipality."),
        led.base(LEY, id="scl-contraloria-sanctioned-municipalities-2017",
                 statement=f"In January 2017 the Comptroller General sanctioned {sanc} municipalities of the "
                           "Metropolitan Region for repairing holes in roads without the approval SERVIU required, "
                           "according to Minvu.",
                 value=sanc, unit="municipalities", period="2017", kind="policy", confidence="provisional",
                 method=f"Read from {LEY_DOC}: la sanción entregada en enero de 2017 por la Contraloría General de la "
                        f"República a {sanc} municipios de la región Metropolitana.",
                 caveats="The ministry's account in 2018; the Comptroller's own ruling was not fetched. A count of "
                         "municipalities sanctioned, not of potholes or repairs."),
    ]

    # ---- SERVIU Metropolitano manual, 2018 ---------------------------------------------------------
    man = led.arc(MAN)
    man.require(r"MANUAL DE VIALIDAD URBANA, PAVIMENTACIÓN Y AGUAS LLUVIAS", "manual title")
    man.require(r"12\.2\.1 BACHEO SUPERFICIAL EN PAVIMENTOS ASFÁLTICOS", "surface patching section")
    hrs = int(man.get(r"el trabajo se termine dentro de un plazo de (\d+) horas desde el momento que se dé la orden de "
                      r"ejecución", "mechanized patching period"))
    man.require(r"Bacheo mecanizado .{0,700}situaciones de emergencia", "mechanized patching in emergencies")
    lim = int(man.get(r"Rugosidad de los pavimentos mediante perfilometro laser .{0,200}?Este equipo podrá ser usado "
                      r"solo para las obras que tengan una longitud superior a (\d+) ?m", "laser profilometer length"))
    hilo = int(man.get(r"Lisura \(HIGH-LOW\) Este equipo podrá ser usado solo para las obras que tengan una longitud "
                       r"inferior a (\d+) ?m", "Hi-Lo length"))
    if hilo != lim:
        raise ExtractError(f"Hi-Lo ({hilo} m) and laser ({lim} m) thresholds differ")
    man.require(r"Índice de Regularidad Internacional \(IRI\) en m/km", "IRI in m/km")
    claims += [
        led.base(MAN, id="scl-serviu-mechanized-patch-period",
                 statement=f"SERVIU Metropolitano's 2018 paving manual recommends that emergency mechanized patching "
                           f"with a stockpile mix be finished within {hrs} hours of the order to carry it out.",
                 value=hrs, unit="hours (recommended period from the order to finished patching)", period="2018",
                 kind="policy", confidence="provisional",
                 method=f"Read from {MAN_DOC}, chapter 12, section 12.2.1 (bacheo superficial), under bacheo "
                        f"mecanizado: el trabajo se termine dentro de un plazo de {hrs} horas desde el momento que se "
                        "dé la orden de ejecución, for stockpile mix used in emergencies or when rain prevents other "
                        "material.",
                 caveats=MANUAL),
        led.base(MAN, id="scl-serviu-laser-profilometer-length",
                 statement=f"SERVIU Metropolitano's 2018 paving manual has roughness (IRI) measured with a laser "
                           f"profilometer on works longer than {lim} metres, and with a rolling Hi-Lo straightedge on "
                           "shorter works on local and service roads.",
                 value=lim, unit="metres (length of works above which a laser profilometer is used)", period="2018",
                 kind="policy", confidence="provisional",
                 method=f"Read from {MAN_DOC}, chapter 1, section 1.7.4: the laser profilometer (1.7.4.3) podrá ser "
                        f"usado solo para las obras que tengan una longitud superior a {lim}m, and the Hi-Lo "
                        f"(1.7.4.2) for works inferior a {lim}m; IRI is given in m/km.",
                 caveats="A method for checking works, mainly at handover (recepción); the manual publishes no IRI "
                         "survey of the network and says tolerances are set project by project."),
    ]

    # ---- SIEDU, as reported by El Mercurio in April 2019 -------------------------------------------
    vl = led.arc(VLEX)
    if raw_date(vl, VLEX) != "2019-04-29":
        raise ExtractError("vLex item is not dated 2019-04-29")
    vl.require(r"El Mercurio", "outlet")
    good_word, share = vl.groups(r"Solo (\w+) comunas cuentan con más del (\d+)% del pavimento en buen estado", "headline")
    good, share = WORDS[good_word], int(share)
    analysed = int(vl.get(r"ninguna de las (\d+) comunas analizadas por la medición cumple con el estándar", "comunas"))
    vl.require(r"Sistema de Indicadores y Estándares de Desarrollo Urbano \(Siedu\)", "SIEDU")
    claims.append(led.base(
        VLEX, id="scl-siedu-comunas-over-65pc-good",
        statement=f"El Mercurio reported in April 2019 that, in the national urban indicator system SIEDU, only {good} "
                  f"of the {analysed} comunas analysed had more than {share} percent of their pavement in good "
                  "condition.",
        value=good, unit="comunas (with more than 65 percent of pavement in good condition)",
        period="reported 29 April 2019", kind="measured_condition", confidence="provisional",
        condition_index={"name": "SIEDU indicator of the share of pavement in good condition (pavimento en buen "
                                 "estado), as reported by El Mercurio",
                         "scale": "percent of pavement in good condition; the report's threshold is 65 percent",
                         "survey_year": NOT_STATED, "network_share_surveyed": NOT_STATED,
                         "survey_method": NOT_STATED},
        method=f"Read from El Mercurio's report of 29 April 2019 as archived by vLex: the headline (Solo {good_word} "
               f"comunas cuentan con más del {share}% del pavimento en buen estado) and the opening paragraph "
               f"(ninguna de las {analysed} comunas analizadas ... cumple con el estándar), which names SIEDU, the "
               "National Council for Urban Development (CNDU), Minvu and the national statistics institute (INE).",
        caveats="Journalism, and only the opening of the article is free to read: it does not name the eight comunas, "
                "say whether any is in Greater Santiago, give the survey year or method, or define good condition. "
                f"The {analysed} comunas are urban comunas across Chile, not Santiago alone."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

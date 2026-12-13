#!/usr/bin/env python3
"""Extract behavior for Bogotá: derive claims from archived copies in sources/.

Two bodies matter. The Instituto de Desarrollo Urbano (IDU) keeps the inventory and condition of the
road network ("malla vial") and publishes it twice a year as an infographic or technical bulletin.
The Unidad Administrativa Especial de Rehabilitación y Mantenimiento Vial (UMV, also UAERMV) fills
potholes on local and intermediate roads, and its results appear as news items on bogota.gov.co.
The Comptroller's 2018 performance audit of the "Por una Bogotá sin huecos" programme gives the
2017 target. The SDQS reporting form, the open data portal's front page and the IDU geoportal hold
no figures. Spanish terms are kept in each method so a reader can check the original wording.

Run with: python3 -I scripts/extract_bogota.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num_es, run  # noqa: E402

SLUG = "bogota"
CLASSES = ("good", "satisfactory", "fair", "poor", "very poor", "serious", "failed")
INDEX_NAME = ("IDU surface condition rating: PCI (ASTM D6433 for flexible and rigid pavement, ASTM E2840 for "
              "pavers) and URCI (US Army TM 5-626, for unsurfaced roads)")
SCALE = ("0 to 100, 0 a failed pavement and 100 a pavement in good condition, in seven classes: bueno 86-100, "
         "satisfactorio 71-85, justo or aceptable 56-70, pobre 41-55, muy pobre 26-40, grave 11-25, fallado 0-10")
NUMBER = r"([\d.]+,\d)"
ROW = r"\s+".join([NUMBER + r"\s+(\d+)%"] * 7) + r"\s+" + NUMBER


def shares(km, total, printed=None):
    if abs(sum(km) - total) > 0.6:
        raise ExtractError(f"condition classes {km} do not sum to {total}")
    pct = [round(100 * k / total, 1) for k in km]
    if printed and any(abs(p - q) > 1 for p, q in zip(pct, printed)):
        raise ExtractError(f"computed shares {pct} disagree with printed {printed}")
    return pct


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- IDU infographic, network condition at 30 June 2025 (2025-I) -------------------------------
    inf = led.arc("idu-malla-vial-infografia-2025-i")
    inf.require(r"ESTADO DE LA RED VIAL DE BOGOTÁ A CORTE 2025-I", "title")
    inf.require(r"con corte a 30 de junio de 2025", "cut-off date")
    inf.require(r"ASTM-D-6433", "PCI standard")
    inf.require(r"siete \(7\) categorías cuyo valor oscila entre 0 y 100", "seven-class scale")
    total_ext = num_es(inf.get(r"Extensión total: ([\d.]+,\d) km-carril", "total extent"))
    with_state = num_es(inf.get(r"Extensión con estado : ([\d.]+,\d) km-carril", "extent with condition"))
    no_state = num_es(inf.get(r"para los ([\d.]+,\d) km-carril restantes, no se cuenta con información de estado", "extent without"))
    if abs(total_ext - with_state - no_state) > 0.2:
        raise ExtractError(f"2025-I extent {total_ext} is not {with_state} + {no_state}")
    rows = {}
    for label in ("Arterial", "Local", "Total General"):
        g = inf.groups(label + r"\s+" + ROW, f"2025-I {label} row")
        km = [num_es(g[2 * i]) for i in range(7)]
        printed = [int(g[2 * i + 1]) for i in range(7)]
        rows[label] = (km, num_es(g[14]), printed)
    km, tot, printed = rows["Total General"]
    if abs(tot - with_state) > 0.2:
        raise ExtractError(f"2025-I table total {tot} is not the extent with condition {with_state}")
    pct = shares(km, tot, printed)
    cov25 = round(100 * with_state / total_ext, 1)
    ci25 = {"name": INDEX_NAME, "scale": SCALE, "survey_year": "2025 (cut-off 30 June 2025)",
            "network_share_surveyed": NOT_STATED,
            "survey_method": ("For each carriageway, the latest field diagnosis if taken in the period; otherwise a rating "
                              "from reported maintenance works; otherwise IDU's deterioration models. The infographic does "
                              "not say how much of the network was surveyed in the field.")}
    cav25 = (f"A condition is held for {with_state:,.1f} of {total_ext:,.1f} km-carril ({cov25} percent); the other "
             f"{no_state:,.1f} km-carril are stone or concrete-strip surfaces, restricted, under works or unsafe to survey. "
             "Part of the rating comes from works reports and deterioration models, not field survey. A km-carril is a "
             "3.5 m lane over one kilometre, so the shares are by area. From 2025-I the road categories follow Decreto 555 "
             "of 2021, so per-category figures do not line up with earlier bulletins; the network total does.")
    for i, cls in enumerate(CLASSES):
        if cls not in ("good", "poor", "failed"):
            continue
        spanish = ("bueno", "satisfactorio", "aceptable", "pobre", "muy pobre", "grave", "fallado")[i]
        claims.append(led.base(
            "idu-malla-vial-infografia-2025-i", id=f"bog-idu-network-{cls}-2025-i",
            statement=f"IDU rated {pct[i]} percent of Bogotá's rated road network (by lane area) {cls} ({spanish}) at 30 June 2025.",
            value=pct[i], unit="percent of rated lane area", period="2025-I (to 30 June 2025)", kind="measured_condition",
            method=(f"Table 'Estado general de la red vial', row 'Total General': {km[i]:,.1f} km-carril {spanish} of "
                    f"{tot:,.1f} km-carril with a rating; the table prints {printed[i]}%. The seven classes sum to the total."),
            confidence="provisional", caveats=cav25, condition_index=ci25))
    poor_or_worse = round(sum(km[3:]) / tot * 100, 1)
    claims.append(led.base(
        "idu-malla-vial-infografia-2025-i", id="bog-idu-network-poor-or-worse-2025-i",
        statement=f"IDU rated {poor_or_worse} percent of Bogotá's rated road network (by lane area) poor or worse at 30 June 2025.",
        value=poor_or_worse, unit="percent of rated lane area", period="2025-I (to 30 June 2025)", kind="measured_condition",
        method=(f"Sum of the pobre, muy pobre, grave and fallado columns of the 'Total General' row "
                f"({' + '.join(f'{k:,.1f}' for k in km[3:])} km-carril) divided by {tot:,.1f} km-carril."),
        confidence="provisional", caveats=cav25 + " The grouping of four classes as 'poor or worse' is ours, not IDU's.",
        condition_index=ci25))
    for label in ("Arterial", "Local"):
        k, t, pr = rows[label]
        p = shares(k, t, pr)
        for i, cls in ((0, "good"), (6, "failed")):
            claims.append(led.base(
                "idu-malla-vial-infografia-2025-i", id=f"bog-idu-{label.lower()}-{cls}-2025-i",
                statement=f"IDU rated {p[i]} percent of Bogotá's {label.lower()} roads (by rated lane area) {cls} at 30 June 2025.",
                value=p[i], unit="percent of rated lane area", period="2025-I (to 30 June 2025)", kind="measured_condition",
                method=(f"Same table, row '{label}': {k[i]:,.1f} of {t:,.1f} km-carril with a rating; "
                        f"the table prints {pr[i]}%."),
                confidence="provisional",
                caveats=cav25 + f" '{label}' is the Decreto 555 category (malla vial {label.lower()}).",
                condition_index=ci25))

    # ---- IDU technical bulletin, network condition at 30 June 2021 (2021-I) ------------------------
    bol = led.arc("idu-boletin-malla-vial")
    bol.require(r"a corte de 30 de junio de 2021", "cut-off date")
    whole, dec = bol.groups(r"se levantó información para (\d+),(\d+) km-carril", "field-surveyed extent")
    field = float(f"{whole}.{dec}")
    g = bol.groups(r"TOTAL GENERAL\s+" + r"\s+".join([r"(\d+\.\d+)"] * 8), "2021-I total row")
    km21 = [float(x) for x in g[:7]]
    printed_total = float(g[7])
    rated = round(sum(km21), 2)
    text_total = float(bol.get(r"se tienen (\d+\.\d+,\d+) km-carril de la malla urbana y rural con caliﬁcación de estado",
                               "rated extent in text").replace(".", "").replace(",", "."))
    if abs(rated - text_total) > 0.05:
        raise ExtractError(f"2021-I classes sum to {rated}, text says {text_total}")
    pct21 = shares(km21, rated)
    surveyed21 = round(100 * field / rated, 1)
    ci21 = {"name": INDEX_NAME, "scale": SCALE, "survey_year": "2021 (cut-off 30 June 2021)",
            "network_share_surveyed": surveyed21,
            "survey_method": (f"Network-level survey by high-performance imaging vehicles under IDU contracts 1257 and 1285 "
                              f"of 2020 ({field:,.2f} km-carril: all trunk, arterial, intermediate and main rural roads, about "
                              "16 percent of local and 7 percent of non-main rural roads); the rest rated from works reports "
                              "or deterioration models.")}
    cav21 = (f"The bulletin's table prints a total of {printed_total:,.2f} km-carril, but its seven classes add to "
             f"{rated:,.2f}, the figure its text gives; shares here use {rated:,.2f}. Its chart's rounded percentages differ "
             f"slightly from these. {surveyed21} percent of the rated lane area was surveyed in the field in the period; the "
             "rest is rated from works reports or deterioration models. Road categories follow Decreto 190 of 2004.")
    for i, cls in ((0, "good"), (6, "failed")):
        claims.append(led.base(
            "idu-boletin-malla-vial", id=f"bog-idu-network-{cls}-2021-i",
            statement=f"IDU rated {pct21[i]} percent of Bogotá's rated road network (by lane area) {cls} at 30 June 2021.",
            value=pct21[i], unit="percent of rated lane area", period="2021-I (to 30 June 2021)", kind="measured_condition",
            method=(f"Tabla 2, row 'TOTAL GENERAL': {km21[i]:,.2f} km-carril of the seven classes' sum, {rated:,.2f}."),
            confidence="provisional", caveats=cav21, condition_index=ci21))
    p21 = round(sum(km21[3:]) / rated * 100, 1)
    claims.append(led.base(
        "idu-boletin-malla-vial", id="bog-idu-network-poor-or-worse-2021-i",
        statement=f"IDU rated {p21} percent of Bogotá's rated road network (by lane area) poor or worse at 30 June 2021.",
        value=p21, unit="percent of rated lane area", period="2021-I (to 30 June 2021)", kind="measured_condition",
        method=(f"Sum of the pobre, muy pobre, grave and fallado columns of Tabla 2's total row "
                f"({' + '.join(f'{k:,.2f}' for k in km21[3:])} km-carril) divided by {rated:,.2f}."),
        confidence="provisional", caveats=cav21 + " The grouping of four classes as 'poor or worse' is ours.",
        condition_index=ci21))

    # ---- UMV pothole repairs, 2024 to March 2026 ---------------------------------------------------
    umv = led.arc("umv-huecos-tapados-2024-2026")
    total = num_es(umv.get(r"ha logrado tapar ([\d.]+) huecos en la ciudad entre 2024 y el 11 de marzo de 2026", "total"))
    years = {}
    for y in ("2024", "2025", "2026"):
        years[y] = num_es(umv.get(y + r": ([\d.]+) huecos atendidos", f"{y} repairs"))
    yearsum = sum(years.values())
    gap = ("" if yearsum == total else
           f" The item's three yearly figures add to {yearsum:,}, not the {total:,} its text states for the same period;"
           f" its headline says 'more than 200,000'.")
    for y, n in years.items():
        partial = y == "2026"
        claims.append(led.base(
            "umv-huecos-tapados-2024-2026", id=f"bog-umv-potholes-filled-{y}",
            statement=(f"Bogotá's road maintenance unit (UMV) reports filling {n:,} potholes in {y}"
                       + (" up to 11 March." if partial else ".")),
            value=n, unit="potholes", period=f"{y}" + (" (1 January to 11 March)" if partial else " (calendar year)"),
            kind="program_output",
            method=f"Read from the city's news item, which lists '{y}: {n:,} huecos atendidos'.".replace(",", "."),
            confidence="provisional",
            caveats=("A city press item reporting UMV's own count. UMV covers local and intermediate roads; repairs by IDU "
                     "on arterial roads and by local mayoralties are not in it. 'Huecos atendidos' (potholes attended) does "
                     "not say whether a repair is temporary or permanent." + gap)))

    cua = led.arc("umv-cuadras-sin-huecos-2025")
    m2 = num_es(cua.get(r"con corte al 30 de noviembre de 2025, se intervinieron ([\d.]+) m² de malla vial", "area 2025"))
    blocks = num_es(cua.get(r"([\d.]+) cuadras quedaron libres de huecos", "blocks 2025"))
    claims.append(led.base(
        "umv-cuadras-sin-huecos-2025", id="bog-umv-area-intervened-2025",
        statement=f"UMV reports intervening {m2:,} square metres of road network in 2025, up to 30 November.",
        value=m2, unit="square metres", period="2025 (1 January to 30 November)", kind="program_output",
        method="Read from the city's news item: 'se intervinieron ... m² de malla vial', with cut-off 30 November 2025.",
        confidence="provisional",
        caveats=(f"A press item. The same item says {blocks:,} blocks ('cuadras') were left free of potholes, a figure "
                 "with no stated definition, and counts sidewalk and cycle-path work separately.")))

    bal = led.arc("umv-balance-huecos-tapados-113-mil")
    pet = bal.get(r"Entre 2025 y 2026, la entidad recibió cerca de (\d+) mil peticiones", "petitions")
    claims.append(led.base(
        "umv-balance-huecos-tapados-113-mil", id="bog-umv-petitions-2025-26",
        statement=f"UMV says it received about {pet},000 requests (petitions) from residents about the road network between 2025 and 2026.",
        value=int(pet) * 1000, unit="requests", period="2025 to 2026 (the director's first year; dates not stated)",
        kind="reported_demand",
        method=f"Read from the city's news item: 'Entre 2025 y 2026, la entidad recibió cerca de {pet} mil peticiones'.",
        confidence="provisional",
        caveats=("A rounded figure ('cerca de', about) for a period the item does not date precisely. Petitions measure "
                 "what residents report to UMV, not road condition, and cover all road-network matters, not only potholes.")))

    # ---- Comptroller, 2018 performance audit of "Por una Bogotá sin huecos" -------------------------
    aud = led.arc("contraloria-auditoria-92-idu-2018")
    target = num_es(aud.get(r"tenía la meta de reparar (\d+) mil huecos al finalizar el 2017, meta que se cumplió",
                            "2017 target")) * 1000
    claims.append(led.base(
        "contraloria-auditoria-92-idu-2018", id="bog-sin-huecos-target-2017",
        statement=(f"The 'Por una Bogotá sin huecos' campaign, launched in March 2017, set a target of repairing "
                   f"{target:,} potholes by the end of 2017; the Comptroller's 2018 audit says it was met."),
        value=target, unit="potholes (target)", period="2017", kind="policy",
        method="Read from section 2 of the Comptroller's audit 92 (October 2018): 'tenía la meta de reparar 90 mil huecos al finalizar el 2017, meta que se cumplió'.",
        confidence="provisional",
        caveats=("The audit restates the target and that it was met; it gives no count of its own. Its findings concern "
                 "contract execution (three administrative findings with disciplinary scope, none fiscal or criminal), "
                 "not road condition.")))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

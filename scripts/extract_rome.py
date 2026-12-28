#!/usr/bin/env python3
"""Extract behavior for Rome: derive claims from archived copies in sources/.

Two archived records carry usable numbers.

- The April 2022 study by the city's public services oversight agency (Agenzia per il controllo e la qualita dei
  servizi pubblici locali di Roma Capitale, ACoS) of damage claims for missing or inadequate road maintenance.
  Its figures count claims and requests for compensation filed by residents: requests to the infrastructure
  department for the main network (Grande Viabilita, Figure 1), claims filed with the municipi for their roads
  (Figure 2), the two together (Figure 5), claims passed to the city's insurer, and the road surface reports
  collected through the city's single reporting system. These are reported demand, not condition. The bar
  labels are read by column under each year, and the Figure 1 and Figure 2 values for each year must add up
  to a value printed in Figure 5.
- The mayor's report to the city of November 2025 (a copy on a trade press site): the split of the network
  between the department and the municipi, the main roads resurfaced under the roads plan by mid-2025, and the
  single 2026 maintenance tender in fifteen framework agreements. These are the administration's own statements.

Euro spending (claim payments, the average cost of a claim, the roads plan's spend, the 2026 tender) is built
here but held by extract_common until the publish check accepts euros (proposal 2026-12-13-001).

Not written: the agency's 2024 annual report and its mobility chapter cover public transport, waste and street
cleaning, with no road surface figures; its 2025 quality of life survey asks about street cleaning and lighting,
not road surfaces; its 2021 report on complaints it received counts too few road maintenance complaints to
show. The AGI article reports a councillor's opposition dossier and the auto.it article a tyre retailer's
index of Italian cities; both are journalism and neither is used. The Jubilee programme of works (January
2023) gives euro allocations only, and its text layer disagrees with itself on the main roads item (one reading
gives 47 million euros, matching its summary table, another 50 million, matching the item's funding box), so
nothing is read from it.

Run with: python3 -I scripts/extract_rome.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, run  # noqa: E402

SLUG = "rome"
ACOS = "rome-acos-sinistri-risarcimenti"
MAYOR = "rome-rapporto-alla-citta-2025"
EUR = "euros"
MEUR = "million euros"


def it_int(s):
    """An Italian integer: '.' groups thousands (7.312)."""
    if not re.fullmatch(r"\d{1,3}(?:\.\d{3})*", s):
        raise ExtractError(f"not an Italian integer: {s!r}")
    return int(s.replace(".", ""))


def figure_by_year(raw, start, what):
    """Bar labels of a chart in layout text, each assigned to the year label whose column is nearest."""
    m = re.search(start, raw)
    if not m:
        raise ExtractError(f"figure not found: {what}")
    lines = raw[m.start():].splitlines()[1:]
    k = next((n for n, ln in enumerate(lines) if re.fullmatch(r"\s*(?:20\d\d\s+){5}20\d\d\s*", ln)), None)
    if k is None or k > 15:
        raise ExtractError(f"year axis not found under {what}")
    years = [(m.start() + 2, m.group()) for m in re.finditer(r"20\d\d", lines[k])]
    out = {}
    for ln in lines[:k]:
        for m in re.finditer(r"\d{1,2}\.\d{3}", ln):
            centre = m.start() + len(m.group()) / 2
            year = min(years, key=lambda y: abs(y[0] - centre))[1]
            if year in out:
                raise ExtractError(f"two labels under {year} in {what}")
            out[year] = it_int(m.group())
    if sorted(out) != [y for _, y in years]:
        raise ExtractError(f"{what}: labels for {sorted(out)}, axis {[y for _, y in years]}")
    return out


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- ACoS study of damage claims (April 2022) ---------------------------------------------------------
    ac = led.arc(ACOS)
    ac.require(r"APPROFONDIMENTO SULLE DENUNCE DI SINISTRO E I RISARCIMENTI ASSICURATIVI PER DANNI DA DISSESTO "
               r"STRADALE \(aprile 2022\)", "title and date")
    gv = figure_by_year(ac.raw, r"Figura 1\s+Richieste", "Figure 1, main network requests")
    mun = figure_by_year(ac.raw, r"Figura 2\s+Denunce", "Figure 2, municipal road claims")
    fig5 = ac.match(r"Figura 5 Sinistri denunciati a Roma Capitale e a ADIR ((?:\d\.\d{3} ){11})2016 2017 2018 2019 "
                    r"2020 2021", "Figure 5 labels").group(1).split()
    fig5 = {it_int(x) for x in fig5}
    totals = {y: gv[y] + mun[y] for y in ("2016", "2017", "2018", "2019", "2020")}
    for y, t in totals.items():
        if t not in fig5:
            raise ExtractError(f"{y}: {gv[y]} + {mun[y]} = {t} is not among the Figure 5 labels")
    # The text repeats the main-network and municipal figures it discusses.
    gv20 = it_int(ac.get(r"nel 2020 il SIMU ha ricevuto un totale di circa (\d\.\d{3}) richieste", "GV 2020 text"))
    gv19 = it_int(ac.get(r"fino a raggiungere il suo massimo nel 2019 \((\d\.\d{3})\)", "GV 2019 text"))
    mun20 = it_int(ac.get(r"si attesta a (\d\.\d{3}) nel 2020", "municipal 2020 text"))
    mun15 = it_int(ac.get(r"dopo il picco di denunce raggiunto nel 2015 \((\d\.\d{3})\)", "municipal 2015 text"))
    if (gv20, gv19, mun20, mun15) != (gv["2020"], gv["2019"], mun["2020"], mun["2015"]):
        raise ExtractError("the text and the figures disagree")
    src = ("Compiled by the city's public services oversight agency (ACoS) from the city's annual accounts (rendiconto di "
           "gestione); the study was published in April 2022.")
    demand = ("Counts what residents filed, not the state of the roads; claims depend on traffic, awareness of the "
              "procedure and the chance of payment. ")
    claims.append(led.base(
        ACOS, id="rome-main-network-compensation-requests-2020",
        statement=f"Rome's infrastructure department received about {gv20:,} requests for information on compensation "
                  "for damage from missing or inadequate maintenance of the main road network (Grande Viabilita) in "
                  "2020, according to the city's public services oversight agency.",
        value=gv20, unit="requests", period=2020, kind="reported_demand",
        method="Read from the text ('circa " + f"{gv['2020']:,}".replace(",", ".") + " richieste') and the 2020 "
               "bar of Figure 1; Figure 1 plus Figure 2 for each year from 2016 to 2020 gives a value printed in "
               "Figure 5.",
        confidence="provisional",
        caveats=demand + src + " The text gives the figure as approximate. The report attributes the fall from "
                "2019 mainly to reduced travel during the pandemic."))
    claims.append(led.base(
        ACOS, id="rome-main-network-compensation-requests-2019",
        statement=f"Rome's infrastructure department received {gv19:,} requests for information on compensation "
                  "for damage from missing or inadequate maintenance of the main road network in 2019, the most in "
                  "the years 2015 to 2020, according to the city's public services oversight agency.",
        value=gv19, unit="requests", period=2019, kind="reported_demand",
        method=f"Read from the text ('massimo nel 2019 ({gv['2019']:,})') and the 2019 bar of Figure 1.",
        confidence="provisional",
        caveats=demand + src + " A rounded figure, as are the other bars of Figure 1."))
    claims.append(led.base(
        ACOS, id="rome-municipal-road-claims-2020",
        statement=f"Residents filed {mun20:,} damage claims (requests for compensation) for missing or inadequate "
                  "maintenance of roads run by Rome's municipi in 2020, according to the city's public services oversight "
                  "agency.",
        value=mun20, unit="damage claims (requests for compensation)", period=2020, kind="reported_demand",
        method=f"Read from the text ('si attesta a {mun20:,} nel 2020') and the 2020 bar of Figure 2.",
        confidence="provisional",
        caveats=demand + src + " The report says the rise from 2019 came mainly from one municipio (VI)."))
    claims.append(led.base(
        ACOS, id="rome-municipal-road-claims-2015",
        statement=f"Residents filed {mun15:,} damage claims (requests for compensation) for missing or inadequate "
                  "maintenance of roads run by Rome's municipi in 2015, the most in the years 2015 to 2020, "
                  "according to the city's public services oversight agency.",
        value=mun15, unit="damage claims (requests for compensation)", period=2015, kind="reported_demand",
        method=f"Read from the text ('picco di denunce raggiunto nel 2015 ({mun15:,})') and the 2015 bar of Figure 2.",
        confidence="provisional",
        caveats=demand + src))
    for y in ("2016", "2020"):
        t = totals[y]
        claims.append(led.base(
            ACOS, id=f"rome-road-damage-claims-total-{y}",
            statement=f"Roma Capitale received {t:,} damage claims and compensation requests for missing or "
                      f"inadequate road maintenance in {y}, on the main and municipal networks together, according "
                      "to the city's public services oversight agency.",
            value=t, unit="damage claims and compensation requests", period=int(y), kind="reported_demand",
            method=f"The {y} bar of Figure 1 ({gv[y]:,}) plus the {y} bar of Figure 2 ({mun[y]:,}); the sum is the "
                   f"value printed for Roma Capitale in Figure 5 for {y}.",
            confidence="provisional",
            caveats=demand + src + " Adds requests for information on the main network to claims filed with the "
                    "municipi, as the report's Figure 5 does; the main-network figures are rounded."))
    surf = ac.get(r"tramite il sistema unico di segnalazione di Roma Capitale sono state invece raccolte circa "
                  r"(\d+)mila segnalazioni relative a dissesti del manto stradale", "single reporting system")
    surf = int(surf) * 1000
    claims.append(led.base(
        ACOS, id="rome-road-surface-reports-2020-2021",
        statement=f"Roma Capitale's single reporting system collected about {surf:,} reports, or requests, about "
                  "defects in the road surface between 2020 and 2021, according to the city's public services oversight "
                  "agency.",
        value=surf, unit="reports", period="2020-2021", kind="reported_demand",
        method="Read from the introduction: 'circa 11mila segnalazioni relative a dissesti del manto stradale' "
               "collected through the city's single reporting system between 2020 and 2021.",
        confidence="provisional",
        caveats="Counts residents' reports, not road defects or condition; the report rounds it to thousands and "
                "does not say whether the span is one year or two. " + src))
    adir21 = it_int(ac.get(r"Nel 2021, a ADIR sono pervenute (\d\.\d{3}) denunce di sinistro", "ADIR 2021"))
    if adir21 not in fig5:
        raise ExtractError("ADIR 2021 figure is not among the Figure 5 labels")
    claims.append(led.base(
        ACOS, id="rome-insurer-claims-received-2021",
        statement=f"The city's insurer, Assicurazioni di Roma, received {adir21:,} road damage claims (requests for "
                  "compensation) passed on by the city in 2021, according to the city's public services oversight agency.",
        value=adir21, unit="damage claims (requests for compensation)", period=2021, kind="reported_demand",
        method=f"Read from the text ('Nel 2021, a ADIR sono pervenute {adir21:,} denunce di sinistro') and the 2021 "
               "ADIR bar of Figure 5.",
        confidence="provisional",
        caveats="Claims reach the insurer only after the city's own review, sometimes years after the event, so a "
                "year's count does not match that year's claims to the city. Counts claims, not road condition. "
                + src))
    paid = ac.get(r"ha corrisposto quasi (\d+) milioni di euro di rimborsi", "insurer payments 2016-2020")
    claims.append(led.base(
        ACOS, id="rome-insurer-payments-2016-2020",
        statement=f"Between 2016 and 2020 the city's insurer paid out almost {paid} million euros on road damage "
                  "claims settled in full or in part, according to the city's public services oversight agency.",
        value=int(paid), unit=MEUR, period="2016-2020", kind="spending",
        method=f"Read from the introduction: 'ha corrisposto quasi {paid} milioni di euro di rimborsi'.",
        confidence="provisional", caveats="Approximate. " + src))
    avg = ac.get(r"tale costo è stato in media di poco inferiore ai (\d+)mila euro", "average cost per claim")
    claims.append(led.base(
        ACOS, id="rome-average-cost-per-claim-2016-2021",
        statement=f"The estimated cost of settling a road damage claim with a follow-up at the city's insurer "
                  f"averaged just under {int(avg) * 1000:,} euros over 2016 to 2021, according to the city's "
                  "public services oversight agency.",
        value=int(avg) * 1000, unit=EUR, period="2016-2021", kind="spending",
        method=f"Read from the text: 'in media di poco inferiore ai {avg}mila euro'.",
        confidence="provisional", caveats="An estimate that includes reserves for unsettled claims. " + src))

    # ---- Mayor's report to the city, November 2025 ---------------------------------------------------------
    mr = led.arc(MAYOR)
    net = mr.groups(r"Con oltre ([\d.]+) km di viabilità, Roma possiede una delle reti stradali più estese e "
                    r"complesse d'Europa\. Di queste, circa (\d+) km appartengono alla grande viabilità, gestita "
                    r"direttamente dal Dipartimento infrastrutture e Lavori Pubblici \(Dilp\), mentre oltre ([\d.]+) "
                    r"km sono strade di competenza prevalentemente municipale", "network split")
    total_km, main_km, mun_km = it_int(net[0]), int(net[1]), it_int(net[2])
    mr.require(r"Sulla grande viabilità \(circa %d km\)" % main_km, "main network length repeated")
    claims.append(led.base(
        MAYOR, id="rome-main-network-length",
        statement=f"Rome's report to the city says about {main_km} km of its more than {total_km:,} km of roads form "
                  "the main network (grande viabilita) run directly by the infrastructure and public works "
                  f"department, while more than {mun_km:,} km are mostly run by the municipi.",
        value=main_km, unit="km of main roads run by the city department", period="stated November 2025",
        kind="policy",
        method="Read from the report's section on the roads plan; the same report gives the main network as "
               f"'circa {main_km} km' in its section on drains.",
        confidence="provisional",
        caveats="The administration's own report, read from a copy on a trade press site rather than the city's "
                "domain. The report says some roads in the city belong to other bodies or are private."))
    km, share = mr.groups(r"Al primo semestre 2025 sono stati riqualificati circa (\d+) km di viabilità principale, "
                          r"più del (\d+)% delle strade previste dal Piano Strade", "main roads resurfaced")
    km, share = int(km), int(share)
    mr.require(r"programma straordinario di riqualificazione, avviato nel novembre 2021", "programme start")
    claims.append(led.base(
        MAYOR, id="rome-main-roads-resurfaced-to-mid-2025",
        statement=f"Rome's report to the city says about {km} km of main roads had been resurfaced and upgraded "
                  f"under its roads plan by the first half of 2025, more than {share} percent of the roads the plan "
                  "covers.",
        value=km, unit="km of main roads", period="November 2021 to the first half of 2025", kind="program_output",
        method=f"Read from 'Al primo semestre 2025 sono stati riqualificati circa {km} km di viabilità principale, "
               f"più del {share}% delle strade previste dal Piano Strade'; the programme began in November 2021.",
        confidence="provisional",
        caveats="The administration's own account, not an audit, read from a copy on a trade press site. The report "
                "does not say what work counts as riqualificazione or how kilometres are measured (road length or "
                "lanes). A count of work done, not a measure of condition."))
    spent = mr.get(r"con una spesa complessiva di oltre (\d+) milioni di euro", "spend on the roads plan")
    claims.append(led.base(
        MAYOR, id="rome-roads-plan-spend-to-mid-2025",
        statement=f"Rome's report to the city says more than {spent} million euros had been spent on the main roads "
                  "plan by the first half of 2025.",
        value=int(spent), unit=MEUR, period="November 2021 to the first half of 2025", kind="spending",
        method=f"Read from 'con una spesa complessiva di oltre {spent} milioni di euro'.",
        confidence="provisional", caveats="The administration's own account, not audited spending."))
    tender, lots = mr.groups(r"La gara strade da (\d+) milioni di euro prevede la manutenzione triennale ordinaria e "
                             r"straordinaria di tutta la rete viaria cittadina.{0,120}?Ci saranno (\d+) accordi quadro "
                             r"triennali, una ditta per lotto e non ci sarà più distinzione tra viabilità principale e "
                             r"municipale", "2026 tender")
    claims.append(led.base(
        MAYOR, id="rome-2026-maintenance-framework-agreements",
        statement=f"From 2026 Rome plans to maintain its whole road network under {lots} three-year framework "
                  "agreements, one contractor per lot, ending the split between main and municipal roads, according "
                  "to its report to the city.",
        value=int(lots), unit="three-year framework agreements", period="from 2026", kind="policy",
        method=f"Read from 'Ci saranno {lots} accordi quadro triennali, una ditta per lotto e non ci sarà più "
               "distinzione tra viabilità principale e municipale'.",
        confidence="provisional",
        caveats="A plan described in November 2025, when the tender had been published; the report does not say "
                "whether it was awarded. The department keeps planning for main roads and the municipi for theirs."))
    claims.append(led.base(
        MAYOR, id="rome-2026-road-maintenance-tender",
        statement=f"Rome's report to the city describes a {tender} million euro tender for three years of routine "
                  "and major maintenance of the whole road network from 2026.",
        value=int(tender), unit=MEUR, period="three years from 2026", kind="spending",
        method=f"Read from 'La gara strade da {tender} milioni di euro'.",
        confidence="provisional", caveats="A tender value, not money spent."))

    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

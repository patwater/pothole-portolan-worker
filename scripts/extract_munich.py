#!/usr/bin/env python3
"""Extract behavior for Munich: derive claims from archived copies in sources/.

All ten listed sources were archived. Two carry numbers about Munich's streets.

- Council paper 14-20 / V 09512 (RIS document 5157024), "Straßenzustandsentwicklung und
  Finanzmittelausstattung im Straßenunterhalt", the Baureferat's report to the building committee of
  9 October 2018. It gives the share of carriageway area graded very poor (4.5 to 5.0) and very good
  (1.0 to 1.5) on the city's 1.0 to 5.0 substance value scale, for the side-street network
  (maintenance classes III and IV) and the main-street network (classes I and II), in the surveys of
  2005, 2011 and 2016; the inspection cycle for maintenance classes I to IV; the share of maintenance
  funds spent on main streets; and the maintenance budget in euros.
- Council paper 14-20 / V 16059 (RIS document 5783698), the Baureferat's 2019 paper on the local
  mobility allowance (Nahmobilitätspauschale). It gives the result of the 2015 survey of the whole
  cycle path network, the kilometres of cycle paths renovated since 2014, and euro figures.

Euro amounts are written as spending claims and held by extract_common.run until the publish check
accepts the currency (proposal 2026-12-13-001).

Not written: RIS document 5646831 is a 2019 council motion that names streets in Feldmoching as in
need of repair, without figures; the two 2025 annual reviews are the press office's year in review and
give no road maintenance figures; the 2025 annual accounts report gives no road maintenance line; the
damage reporting page says only that reports are handled as quickly as possible, which is written as a
policy claim; the audit office page and the 2014 press article give no current figure; the KfW municipal
panel is a national survey and is not specific to Munich.

Run with: python3 -I scripts/extract_munich.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num_es, run  # noqa: E402

SLUG = "munich"
COND = "munich-ris-5157024"
CYCLE = "munich-ris-5783698"
DAMAGE = "munich-damage-reporting"
COND_DOC = ("the Baureferat's report to the city council's building committee of 9 October 2018, "
            "Straßenzustandsentwicklung und Finanzmittelausstattung im Straßenunterhalt (council paper 14-20 / V 09512)")
CYCLE_DOC = ("the Baureferat's paper to the building committee of 3 December 2019 on the local mobility allowance "
             "(council paper 14-20 / V 16059)")

SCALE = ("substance value (Substanzwert) from 1.0 (very good) to 5.0 (urgent need for action), on criteria the "
         "report calls uniform across Germany; it rates cracks, surface damage and patches")
METHOD = ("Condition survey (Zustandserfassung) of the street database built to the FGSV recommendations for "
          "maintenance management of urban streets (E EMI). The network is divided into about 28,500 street sections. "
          "The 2016 survey covered the main and side networks city-wide and was evaluated in 2017 by an external "
          "expert, as the earlier surveys were.")
NETWORKS = {
    "side": ("Nebenstraßennetz (Unterhaltsklassen III und IV)", "side-street network (maintenance classes III and IV)"),
    "main": ("Hauptstraßennetz (Unterhaltsklassen I und II)", "main-street network (maintenance classes I and II)"),
}
BANDS = {
    "very-poor": (r"Note von 4,5 . 5,0 \(sehr schlecht\)", "4.5 to 5.0 (very poor)"),
    "very-good": (r"Note 1,0 . 1,5 \(sehr gut\)", "1.0 to 1.5 (very good)"),
}
YEARS = ("2005", "2011", "2016")


def names_munich(arc, what):
    """Stop if an archive no longer names Munich, so another place's figures are never filed here."""
    if "München" not in arc.flat and "Münchner" not in arc.flat:
        raise ExtractError(f"{what} does not name Munich")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- 2018 road condition report --------------------------------------------------------------
    c = led.arc(COND)
    names_munich(c, "condition report")
    c.require(r"Straßenzustandsentwicklung und Finanzmittelausstattung im Straßenunterhalt", "title")
    c.require(r"Sitzungsvorlage Nr\. 14-20 / V 09512", "paper number")
    c.require(r"Bekanntgabe in der Sitzung des Bauausschusses vom 09\.10\.2018", "committee date")
    c.require(r"mit einem Substanzwert zwischen 1,0 und 5,0 bewertet", "scale")
    c.require(r"Die Note 1,0 steht für einen sehr guten Zustand, die Note 5,0 zeigt einen dringenden Handlungsbedarf an",
              "scale direction")
    c.require(r"Die im Jahr 2016 durchgeführte Zustandserfassung erfolgte stadtweit sowohl für das Hauptstraßennetz "
              r"als auch für das Nebenstraßennetz", "2016 survey coverage")
    c.require(r"ca\. 28\.500 Straßenabschnitte", "section count")
    shares = {}
    for net, (de, _) in NETWORKS.items():
        anchor = r"Situation im " + de.split(" (")[0] + r" \(Unterhaltsklassen " + ("III und IV" if net == "side" else "I und II") + r"\)"
        for band, (pat, _) in BANDS.items():
            g = c.groups(anchor + r".*?Entwicklung des Flächenanteils mit einer " + pat
                         + r": 2005 2011 2016 ([\d,]+) % ([\d,]+) % ([\d,]+) %", f"{net} {band} table")
            shares[(net, band)] = dict(zip(YEARS, (num_es(x) for x in g)))
    # Cross-checks against the report's own words: the side network improved (very poor fell, very good rose)
    # and the main network "remained stable overall" (no band moved by more than four points).
    side_poor, side_good = shares[("side", "very-poor")], shares[("side", "very-good")]
    if not (side_poor["2005"] > side_poor["2011"] > side_poor["2016"] and side_good["2005"] < side_good["2016"]):
        raise ExtractError(f"side network trend does not match the report's 'weitere Verbesserung': {shares}")
    c.require(r"Der Zustand der Hauptverkehrsstraßen ist insgesamt stabil geblieben", "main network verdict")
    for band in BANDS:
        vals = shares[("main", band)].values()
        if max(vals) - min(vals) > 4:
            raise ExtractError(f"main network {band} moved more than the report's 'stable' allows: {vals}")
    for (net, band), by_year in shares.items():
        de, en = NETWORKS[net]
        bdesc = BANDS[band][1]
        for year, v in by_year.items():
            claims.append(led.base(
                COND, id=f"munich-{net}-streets-{band}-share-{year}",
                statement=f"{v} per cent of the carriageway area of Munich's {en} was graded {bdesc} in the {year} "
                          f"condition survey, according to {COND_DOC}.",
                value=v, unit=f"per cent of {net}-street area graded {bdesc}", period=year, kind="measured_condition",
                condition_index=dict(name=f"Substance value (Substanzwert), {en}, share of area by grade band",
                                     scale=SCALE, survey_year=int(year), network_share_surveyed="not stated",
                                     survey_method=METHOD),
                method=f"Read from the table 'Entwicklung des Flächenanteils mit einer Note' for the {de} in section 3 "
                       "(Straßenzustand) of the report; the side network's trend was checked against the report's "
                       "statement that it improved, and the main network's against its statement that it stayed stable.",
                confidence="provisional",
                caveats="A share of area (Flächenanteil) in one grade band, not a network average. The report says the "
                        "2016 survey was city-wide for both networks but gives no percentage of the network surveyed, "
                        "and does not say whether the 2005 and 2011 surveys were city-wide. The 2016 figures were the "
                        "latest in a paper of October 2018; the report promised a new one in five years, which was not "
                        "among the fetched sources. The grade is a German substance value, not a PCI, and is not "
                        "converted."))

    inspect = c.groups(r"Unterhaltsklasse I - IV\) eingeteilt und werden daraufhin im Turnus von (einer), (drei), "
                       r"(sechs) oder (zwölf) Wochen kontrolliert", "inspection cycle")
    words = {"einer": 1, "drei": 3, "sechs": 6, "zwölf": 12}
    cycle = ", ".join(str(words[w]) for w in inspect[:3]) + f" or {words[inspect[3]]} weeks"
    claims.append(led.base(
        COND, id="munich-street-inspection-cycle",
        statement=f"Munich's Baureferat inspects its streets for traffic safety on a cycle of {cycle}, by maintenance "
                  f"class I to IV, according to {COND_DOC}.",
        value=cycle, unit="by maintenance class I to IV", period="stated October 2018", kind="policy",
        method="Read from section 2 (Verfahren) of the report, which gives the four maintenance classes and their "
               "inspection cycles in the same order.",
        confidence="provisional",
        caveats="The report does not say which class has which share of the network. A stated practice in a 2018 paper, "
                "not a measured inspection record."))

    main_share = num_es(c.get(r"primär für das Hauptstraßennetz verwendet werden\. Dies war in den vergangenen Jahren "
                              r"ein Anteil von knapp (\d+) %", "main network share of funds"))
    side_share = num_es(c.get(r"Für das Nebenstraßennetz wurden (\d+) % der Unterhaltsmittel", "side network share of funds"))
    if main_share + side_share != 100:
        raise ExtractError(f"main and side shares of funds do not sum to 100: {main_share} + {side_share}")
    claims.append(led.base(
        COND, id="munich-main-streets-share-of-maintenance-funds",
        statement=f"Just under {main_share} per cent of Munich's road maintenance funds went to the main-street network "
                  f"in the years before 2018, and {side_share} per cent to the side streets, according to {COND_DOC}.",
        value=main_share, unit="per cent of road maintenance funds (just under)", period="years before 2018",
        kind="policy",
        method="Read from section 2 of the report; the side-street share stated in the next sentence makes up the "
               "rest.",
        confidence="provisional",
        caveats="The report gives the split as 'knapp 80 %' and 20 per cent of maintenance funds, plus special funds "
                "for side streets; it does not name the years. An allocation, not an amount of money."))

    # Euro amounts: held until the check accepts euros.
    base_budget = num_es(c.get(r"bis zum Haushaltsjahr 2017 knapp (\d+) Mio\. Euro für den Straßenunterhalt veranschlagt",
                               "maintenance budget to 2017"))
    special = num_es(c.get(r"Sondermittel für die Sanierung der Nebenstraßen in Höhe von jährlich ([\d,]+) Mio\. Euro im "
                           r"Zeitraum 2013 . 2017", "special funds"))
    old, new = (num_es(x) for x in c.groups(r"die Unterhaltsmittel ab 2019 von ([\d,]+) auf ([\d,]+) Mio\. Euro dauerhaft "
                                            r"angehoben werden", "proposed rise"))
    rise = num_es(c.get(r"dauerhafte Erhöhung der Mittel um zusätzlich ([\d,]+) Mio\. Euro notwendig", "rise needed"))
    if abs(old + rise - new) > 0.01:
        raise ExtractError(f"{old} + {rise} does not give {new}")
    claims.append(led.base(
        COND, id="munich-road-maintenance-budget-to-2017",
        statement=f"Munich's Baureferat budgeted just under EUR {base_budget} million a year for road maintenance up to "
                  f"the 2017 budget year, plus EUR {special} million a year of special funds for side streets in 2013 "
                  f"to 2017, according to {COND_DOC}.",
        value=base_budget * 1_000_000, unit="EUR a year (just under)", period="to 2017", kind="spending",
        method="Read from section 4 (Haushaltsmittel) of the report.",
        confidence="provisional",
        caveats="A budgeted amount (veranschlagt), not spending, and given as 'knapp' (just under)."))
    claims.append(led.base(
        COND, id="munich-road-maintenance-budget-proposed-2019",
        statement=f"Munich's Baureferat proposed raising its road maintenance funds from EUR {old} million to EUR {new} "
                  f"million a year from 2019, according to {COND_DOC}.",
        value=new * 1_000_000, unit="EUR a year (proposed)", period="from 2019", kind="spending",
        method="Read from section 4 of the report; the stated rise added to the current amount gives the proposed one.",
        confidence="provisional",
        caveats="A proposal to the committee, filed in a separate paper (14-20 / V 12839) that was not fetched; whether "
                "the council adopted it is not known from the sources."))

    # ---- 2019 cycle path paper -----------------------------------------------------------------
    b = led.arc(CYCLE)
    names_munich(b, "cycle path paper")
    b.require(r"Sitzungsvorlage Nr\. 14-20 / V 16059", "paper number")
    b.require(r"Beschluss des Bauausschusses vom 03\.12\.2019", "committee date")
    b.require(r"im Jahr 2015 den Zustand des gesamten Radwegnetzes vollständig und systematisch erfasst und bewertet",
              "2015 survey covers the whole network")
    good, sat, suff = (num_es(x) for x in b.groups(
        r"der Zustand bei ca\. (\d+) % aller Radwege gut bis sehr gut, bei (\d+) % aller Radwege zufriedenstellend und "
        r"bei ca\. (\d+) % aller Radwege ausreichend ist", "cycle path condition shares"))
    if good + sat + suff != 100:
        raise ExtractError(f"cycle path shares do not sum to 100: {good}, {sat}, {suff}")
    cycle_index = dict(
        name="Condition class of built cycle paths (Baureferat survey based on E EMI)",
        scale="named classes from very good to sufficient; the paper does not give their thresholds",
        survey_year=2015, network_share_surveyed=100,
        survey_method="Survey of the whole built cycle path network by an external firm in 2015, on condition criteria "
                      "and an evaluation model developed for the project and based on the FGSV E EMI recommendations; "
                      "the paper calls it the first such survey of a German municipality's whole cycle path network.")
    for cid, v, cls, approx in (("good", good, "good to very good", "about "), ("satisfactory", sat, "satisfactory", ""),
                                ("sufficient", suff, "sufficient", "about ")):
        claims.append(led.base(
            CYCLE, id=f"munich-cycle-paths-{cid}-share-2015",
            statement=f"The condition of {approx}{v} per cent of Munich's built cycle paths was {cls} in the Baureferat's "
                      f"2015 survey of the whole cycle path network, according to {CYCLE_DOC}.",
            value=v, unit=f"per cent of built cycle paths rated {cls}", period=2015, kind="measured_condition",
            condition_index=cycle_index,
            method="Read from section 2 of the paper (answer to motion 14-20 / A 05273); the three shares sum to 100.",
            confidence="provisional",
            caveats=("The paper gives the share as approximate ('ca.'). " if approx else "")
                    + "Cycle paths only, not carriageways. The paper does not say whether shares are of length or area. "
                      "It said a new survey was being prepared for 2020; none was among the fetched sources."))

    since_km = num_es(b.get(r"Sanierung von rund (\d+) km Radwegen", "km renovated since 2014"))
    green_km = num_es(b.get(r"Sanierung von rund (\d+) km Geh-/Radwegen in Grünanlagen", "km in green spaces"))
    if since_km != num_es(b.get(r"sanierte das Baureferat seit der Erhöhung der Nahmobilitätspauschale ca\. (\d+) km\s*Radwege",
                                "km renovated, second statement")):
        raise ExtractError("the two statements of kilometres renovated differ")
    claims.append(led.base(
        CYCLE, id="munich-cycle-paths-renovated-km-2014-2019",
        statement=f"Munich renovated about {since_km} km of cycle paths in the street space, and about {green_km} km of "
                  f"footpaths and cycle paths in green spaces, between 2014 and the end of 2019, according to {CYCLE_DOC}.",
        value=since_km, unit="km of cycle paths in the street space (about)", period="2014 to 2019",
        kind="program_output",
        method="Read from the summary list in section 1.3 of the paper ('seit 2014'); a second statement in section 2 "
               "gives the same distance.",
        confidence="provisional",
        caveats="The summary dates the work from 2014, the later statement from the 2015 increase in the local mobility "
                "allowance. Rounded ('rund'). Cycle paths, not carriageways."))
    cyc_eur = num_es(b.get(r"für die Sanierung und Verbesserung der Radwege im öffentlichen Straßenraum jährlich\s*ca\. (\d+) "
                           r"Mio\. €", "cycle path renovation per year"))
    claims.append(led.base(
        CYCLE, id="munich-cycle-path-renovation-spend-a-year",
        statement=f"Munich spent about EUR {cyc_eur} million a year on renovating and improving cycle paths in the street "
                  f"space, according to {CYCLE_DOC}.",
        value=cyc_eur * 1_000_000, unit="EUR a year (about)", period="2015 to 2019", kind="spending",
        method="Read from section 2 of the paper.",
        confidence="provisional", caveats="Approximate, and the paper does not give the years exactly."))

    # ---- Damage reporting page ------------------------------------------------------------------
    d = led.arc(DAMAGE)
    names_munich(d, "damage reporting page")
    d.require(r"können Sie diese per E-Mail oder telefonisch melden", "reporting channels")
    t = d.get(r"Bearbeitungszeit Wir bearbeiten Ihre Meldung (schnellstmöglich)", "processing time")
    if t != "schnellstmöglich":
        raise ExtractError("processing time wording changed")
    claims.append(led.base(
        DAMAGE, id="munich-damage-report-processing-time",
        statement="Munich's Baureferat says it handles reports of damage to carriageways, footways and cycle paths "
                  "as soon as possible, on its damage reporting page, which takes reports by email or telephone.",
        value="as soon as possible", unit="(the stated processing time for damage reports)", period="stated December 2026",
        kind="policy",
        method="Read from the 'Dauer und Kosten' section (Bearbeitungszeit: 'schnellstmöglich') of the service page.",
        confidence="provisional",
        caveats="No number of days and no measured repair time is given."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

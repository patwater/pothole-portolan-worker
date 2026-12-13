#!/usr/bin/env python3
"""Extract behavior for Berlin: derive claims from archived copies in sources/.

Berlin publishes no pothole statistics. Its district road offices (Straßen- und Grünflächenämter) do the
repairs, and most told the Abgeordnetenhaus (the state parliament) that they keep no digital record of
potholes. What is archived is:

- The Rechnungshof von Berlin's annual report 2026, chapter 7, an audit of the road maintenance management
  system (Erhaltungsmanagementsystem, EMS). It gives the condition of the main road network (StEP I to
  III) from the state's 2020-2025 measurement survey, on the German ZEB scale of 1 (very good) to 5 (very
  poor), and describes how much of the network the system covers.
- Written answers to parliamentary questions (Schriftliche Anfragen). S19-25239 (March 2026, potholes)
  quotes the inspection intervals of the AV Straßenüberwachung. S19-22501 (May 2025, footpaths) carries
  three districts' counts of defects repaired per year from the cost accounting product 78783
  (Mängelbeseitigung).

Euro amounts (the audit court's EUR 233 million shortfall, district budgets) are not written here: the
currency check accepts only dollar units (proposal 2026-12-13-001). The remaining answers concern single
streets or permits and the district page has no figures; they yield no claim.

Run with: python3 -I scripts/extract_berlin.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num_es as num, run  # noqa: E402

SLUG = "berlin"

ZEB_SCALE = ("ZEB condition value (Zustandswert) from 1.0 (very good) to 5.0 (very poor); 3.5 is the warning "
             "value (intensive observation) and 4.5 the threshold value (action needed)")
ZEB_METHOD = ("Measurement survey (messtechnische Befahrung) by special vehicles on a 3 m width, commissioned by "
              "the Senate department between 2020 and 2025, in 20 m sections, rated in the EMS for usage value, "
              "substance value and an overall value. Not all lanes were driven and footpaths and cycle paths "
              "were not surveyed.")
MAIN_SCOPE = ("Covers the main road network (StEP I to III, about 1,200 km of the roughly 5,400 km of roads in "
              "Berlin's care), not the side roads, whose condition data were not yet loaded into the EMS in "
              "December 2025. The survey did not cover every lane, so the shares describe the surveyed "
              "carriageway, not the full road surface.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Rechnungshof von Berlin, Jahresbericht 2026, chapter 7 ------------------------------------
    rh = led.arc("berlin-rechnungshof-2026")
    rh.require(r"7 Erhaltungsmanagementsystem für öffentliche Straßen Berlins – aufwendig vorbereitet, aber "
               r"bisher nicht genutzt", "chapter title")
    rh.require(r"Das öffentliche Straßennetz von Berlin umfasst rd\. 5\.400 km Straßen in der Baulast Berlins\.\d* "
               r"Auf die Hauptverkehrsstraßen \(Klassen StEP I bis III\) entfallen rd\. 1\.200 km\. Die "
               r"Nebenverkehrsstraßen \(Klasse StEP IV und sonstige Straßen\) haben eine Gesamtlänge von "
               r"rd\. 4\.200 km\.", "network length")
    rh.require(r"Im Zeitraum 2020 bis 2025 sind die Hauptverkehrsstraßen und die Nebenverkehrsstraßen im Auftrag "
               r"der Senatsverwaltung mit Spezialfahrzeugen auf einer Breite von 3 m messtechnisch befahren "
               r"worden\. Dabei wurden nicht alle Straßenflächen erfasst", "survey description")
    rh.require(r"Zustandswerte mit einer Skala von 1 \(sehr gut\) bis 5 \(sehr schlecht\) überführt", "scale")
    rh.require(r"Das Erreichen eines Zustandswerts von 3,5 \(Warnwert\)", "warning value")
    rh.require(r"Ab Erreichen eines Zustandswerts von 4,5 \(Schwellenwert\) besteht Handlungsbedarf", "threshold")

    bands = r"(\d+) ?% (\d+) ?% (\d+) ?% (\d+) ?% (\d+) ?%"
    hom = [int(x) for x in rh.groups(
        r"Ansicht 44: Zustandswerte Hauptverkehrsstraßennetz \(homogene Abschnitte\) Gebrauch .{0,160}?"
        r"Gesamt " + bands + r" StEP I - III", "homogeneous sections overall-value row")]
    m20 = [int(x) for x in rh.groups(
        r"Ansicht 43: Zustandswerte Hauptverkehrsstraßennetz \(20-m-Abschnitte\) Gebrauch .{0,160}?"
        r"Gesamt " + bands + r" StEP I - III", "20 m sections overall-value row")]
    hom_text = int(rh.get(r"mehr als die Hälfte \((\d+) %\) aller homogenen Straßenabschnitte der "
                          r"Hauptverkehrsstraßen wegen starker bis sehr starker Schäden", "homogeneous share"))
    m20_text = int(rh.get(r"Mehr als ein Drittel \((\d+) %\) aller im EMS erfassten Verkehrsflächen von "
                          r"Hauptverkehrsstraßen weist starke bis sehr starke Schäden auf", "20 m share"))
    if hom[3] + hom[4] != hom_text or m20[3] + m20[4] != m20_text:
        raise ExtractError(f"chart bands {hom}, {m20} do not sum to the stated {hom_text} and {m20_text} per cent")

    def zeb(name):
        return dict(name=name, scale=ZEB_SCALE, survey_year="2020 to 2025", network_share_surveyed="not stated",
                    survey_method=ZEB_METHOD)

    chart_note = ("The audit court's chart gives the five value bands; the two worst ({a} and {b} per cent) sum to "
                  "the figure its text states.")
    claims.append(led.base(
        "berlin-rechnungshof-2026", id="berlin-main-roads-poor-share-homogeneous-2025",
        statement=f"{hom_text} per cent of the homogeneous sections of Berlin's main road network had an overall "
                  "condition value of 3.5 or worse (severe to very severe damage) in the state's 2020-2025 survey, "
                  "according to the Rechnungshof von Berlin.",
        value=hom_text, unit="per cent of homogeneous sections", period="2020 to 2025",
        kind="measured_condition",
        condition_index=zeb("ZEB overall value (Gesamtwert), main road network, homogeneous sections"),
        method="Read from chapter 7, T 264 and Ansicht 44 of the 2026 annual report (\"Darstellung Rechnungshof "
               "auf Basis der Zahlenangaben der Senatsverwaltung\"). " + chart_note.format(a=hom[3], b=hom[4]),
        confidence="provisional",
        caveats=MAIN_SCOPE + " Homogeneous sections are longer stretches of similar condition built from the 20 m "
                "survey sections; the share is of sections, not of length or area."))
    claims.append(led.base(
        "berlin-rechnungshof-2026", id="berlin-main-roads-action-share-homogeneous-2025",
        statement=f"{hom[4]} per cent of the homogeneous sections of Berlin's main road network reached the "
                  "threshold value of 4.5 or worse, at which action is needed, in the state's 2020-2025 survey, "
                  "according to the Rechnungshof von Berlin.",
        value=hom[4], unit="per cent of homogeneous sections", period="2020 to 2025", kind="measured_condition",
        condition_index=zeb("ZEB overall value (Gesamtwert), main road network, homogeneous sections"),
        method="Read from the last band (4.50 to 5.00) of the overall-value row of Ansicht 44 in chapter 7 of the "
               "2026 annual report.",
        confidence="provisional",
        caveats=MAIN_SCOPE + " Read from a chart's printed labels; the share is of sections, not of length."))
    claims.append(led.base(
        "berlin-rechnungshof-2026", id="berlin-main-roads-poor-share-20m-2025",
        statement=f"{m20_text} per cent of the surveyed traffic surface of Berlin's main road network, counted in "
                  "20 m sections, had an overall condition value of 3.5 or worse in the state's 2020-2025 survey, "
                  "according to the Rechnungshof von Berlin.",
        value=m20_text, unit="per cent of 20 m sections", period="2020 to 2025", kind="measured_condition",
        condition_index=zeb("ZEB overall value (Gesamtwert), main road network, 20 m sections"),
        method="Read from chapter 7, T 263 and Ansicht 43 of the 2026 annual report. "
               + chart_note.format(a=m20[3], b=m20[4]),
        confidence="provisional",
        caveats=MAIN_SCOPE + " The press release rounds this to \"almost 40 per cent\"."))

    rh.require(r"im Dezember 2025 etwa drei Viertel der Straßen Berlins noch nicht bewertet waren", "unassessed")
    calc = rh.groups(r"4\.200 km - 230 km Bezirk Lichtenberg \(erfasst\) = 3\.970 km \(nicht erfasst\); "
                     r"3\.970 km : 5\.400 km = 0,735 – entspricht (\d+),(\d) %", "unassessed calculation")
    unassessed = float(f"{calc[0]}.{calc[1]}")
    claims.append(led.base(
        "berlin-rechnungshof-2026", id="berlin-roads-not-condition-rated-2025",
        statement=f"In December 2025 about {unassessed} per cent of Berlin's public road network (the side roads "
                  "other than Lichtenberg's) had no condition rating in the maintenance management system, because "
                  "the surveyed side-road data had not been loaded, according to the Rechnungshof von Berlin.",
        value=unassessed, unit="per cent of network length", period="December 2025", kind="policy",
        method="Read from chapter 7, T 254 and T 262, and the audit court's own calculation in footnote 339 "
               "(4,200 km of side roads less 230 km recorded in Lichtenberg, divided by 5,400 km).",
        confidence="provisional",
        caveats="Describes the state of the management system's data, not the condition of the roads. The text "
                "rounds it to about three quarters."))

    built = int(rh.get(r"Nur für (\d+) % der öffentlichen Straßen sind dort die Aufbaudaten hinterlegt",
                       "construction data share"))
    claims.append(led.base(
        "berlin-rechnungshof-2026", id="berlin-roads-construction-data-share-2025",
        statement=f"Construction (pavement layer) data were recorded for only {built} per cent of Berlin's public "
                  "roads in the system the maintenance management system draws on, according to the "
                  "Rechnungshof von Berlin.",
        value=built, unit="per cent of public roads", period="December 2024 to 2025", kind="policy",
        method="Read from chapter 7, T 247 of the 2026 annual report.",
        confidence="provisional",
        caveats="Where layer data are missing the system generates fictitious ones, which the audit says tends to "
                "improve the condition values of districts with low data coverage."))

    seven = rh.get(r"(Sieben) der zwölf Bezirksämter \(Stand: 31\. Dezember 2025\)\d* gaben gegenüber dem "
                   r"Rechnungshof an, die im EMS hinterlegten Zustandswerte für das Erhaltungsmanagement nicht "
                   r"einzusehen", "districts not consulting")
    if seven != "Sieben":
        raise ExtractError("district count wording changed")
    claims.append(led.base(
        "berlin-rechnungshof-2026", id="berlin-districts-not-using-condition-data-2025",
        statement="Of Berlin's 12 district offices, 7 told the Rechnungshof that they do not consult the "
                  "condition values held in the maintenance management system when planning maintenance.",
        value=7, unit="district offices of 12", period="31 December 2025", kind="policy",
        method="Read from chapter 7, T 266 of the 2026 annual report.",
        confidence="provisional",
        caveats="Self-reported by the districts to the audit court."))

    # ---- S19-25239: Schlaglöcher in Berlin (answer of 2 March 2026) -----------------------------------
    sa = led.arc("berlin-s19-25239")
    sa.require(r"Hauptverkehrsstraßen zweimal in einem Monat und Nebennetzstraßen einmal in zwei Monaten "
               r"begangen werden", "inspection intervals")
    sa.require(r"AV Straßenüberwachung", "regulation name")
    claims.append(led.base(
        "berlin-s19-25239", id="berlin-street-inspection-intervals",
        statement="Under Berlin's road inspection regulation (AV Straßenüberwachung), main roads are walked twice a "
                  "month and side roads once every two months, as the Pankow district office told the "
                  "Abgeordnetenhaus.",
        value="twice a month", unit="inspection frequency on main roads",
        period="in force March 2026", kind="policy",
        method="Read from the Senate department's answer to written question S19-25239, quoting Pankow.",
        confidence="provisional",
        caveats="Side roads are walked once every two months. Quoted by one district; the audit court says the districts record these inspections on paper."))

    # ---- S19-22501: footpaths (answer of 19 May 2025), defects repaired per district ----------------
    fp = led.arc("berlin-s19-22501")
    note = ("Product 78783 (Mängelbeseitigung) of the districts' cost accounting counts all defects in the street "
            "space, including footpath damage, potholes in the carriageway and damaged signs, so the count is not "
            "of potholes alone. Districts' figures are not comparable with one another.")
    mitte = num(fp.get(r"Für alle Schad- \(kein Eilt\) und Gefahrenstellen \(Eilt\) auf allen Straßenflächen "
                       r"2024: Produkt 78783 Mängelbeseitigung < 5m² ca\. ([\d.]+) Stellen", "Mitte 2024"))
    claims.append(led.base(
        "berlin-s19-22501", id="berlin-mitte-small-defects-repaired-2024",
        statement=f"The Mitte district office repaired about {mitte:,} small defects (under 5 square metres) on "
                  "its street surfaces in 2024, as it told the Abgeordnetenhaus.",
        value=mitte, unit="defect sites", period=2024, kind="program_output",
        method="Read from Mitte's answer to question 3 of written question S19-22501 (\"Produkt 78783 "
               "Mängelbeseitigung < 5m² ca. ... Stellen\").",
        confidence="provisional",
        caveats=note + " Mitte gives rounded figures from about 39,200 to 48,900 a year for 2020 to 2024."))
    sz = fp.groups(r"Jahr Menge in Produkt 78783 2020 ([\d.]+) 2021 ([\d.]+) 2022 ([\d.]+) 2023 ([\d.]+) "
                   r"2024 ([\d.]+) 2025", "Steglitz-Zehlendorf table")
    fp.require(r"Das Bezirksamt Steglitz-Zehlendorf teilt hierzu mit: „Darüber führt das SGA keine Statistik\. "
               r"Aus den KLR-Zahlen des Produkts 78783", "Steglitz-Zehlendorf attribution")
    sz24 = num(sz[4])
    claims.append(led.base(
        "berlin-s19-22501", id="berlin-steglitz-zehlendorf-defects-repaired-2024",
        statement=f"The Steglitz-Zehlendorf district office recorded and repaired {sz24:,} defects in the street "
                  "space in 2024, as it told the Abgeordnetenhaus.",
        value=sz24, unit="defects", period=2024, kind="program_output",
        method="Read from Steglitz-Zehlendorf's table (\"Jahr Menge in Produkt 78783\") in the answer to question "
               "3 of written question S19-22501.",
        confidence="provisional",
        caveats=note + f" The district's figures for 2020 to 2023 are {', '.join(f'{num(x):,}' for x in sz[:4])}."))
    cw = fp.groups(r"Das Bezirksamt Charlottenburg-Wilmersdorf teilt hierzu mit: „Aufstellung der Mengen gemäß "
                   r"Vergleichsbericht der Bezirke \(KLR\) zu den Produkten 78783 \(bearbeitete Mängel in Stück\) "
                   r".{0,120}?2021 2022 2023 2024 78783 ([\d.]+) St\. ([\d.]+) St\. ([\d.]+) St\. ([\d.]+) St\.",
                   "Charlottenburg-Wilmersdorf table")
    cw24 = num(cw[3])
    claims.append(led.base(
        "berlin-s19-22501", id="berlin-charlottenburg-wilmersdorf-defects-repaired-2024",
        statement=f"The Charlottenburg-Wilmersdorf district office dealt with {cw24:,} defects in 2024 under its "
                  "defect repair product, as it told the Abgeordnetenhaus.",
        value=cw24, unit="defects", period=2024, kind="program_output",
        method="Read from Charlottenburg-Wilmersdorf's answer to question 7 of written question S19-22501, which "
               "gives the districts' comparison report (KLR) quantities for product 78783 in pieces.",
        confidence="provisional",
        caveats=note + f" The district's figures for 2021 to 2023 are {', '.join(f'{num(x):,}' for x in cw[:3])}."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

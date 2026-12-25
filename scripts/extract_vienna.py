#!/usr/bin/env python3
"""Extract behavior for Vienna: derive claims from archived copies in sources/.

Seven sources are archived, all in German but the EU portal's case study. Three carry figures.

The performance report of Magistratsabteilung 28 (Strassenverwaltung und Strassenbau, the city's roads
department) for 2025 gives the size of the street network it manages, the number of street works it
ran and of utility excavations it coordinated, and three amounts in euros. The city's page on keeping
streets in repair gives the number of depots and repair crews ("Reparaturzuege"). The department's
pothole leaflet (printed 2021, per its imprint and PDF dates) gives a monthly pothole count for January,
February, March, November and December of 2017 to 2021, the goal of closing potholes provisionally within
24 hours, the crews deployed in the January to March pothole season, and an annual amount in euros for
all repair work in the street space. An ORF Wien story of April 2013 gives the number of potholes
registered in the winter of 2012-13, quoting the department.

Numbers are written the Austrian way ('.' groups thousands, ',' is the decimal mark) and are read with
num_es. Euro amounts are spending in a currency the kind_units check does not yet accept, so run()
holds them (proposal 2026-12-13-001); they are built here so that they are written once it does.

The pothole counts are the department's own tallies of potholes; the leaflet does not say whether they
count potholes found by its inspectors, reported by residents or repaired. They are kept as
program_output: they are neither resident requests nor a condition survey. The March 2020 cell reads
".426" in the archived text, with a leading digit lost, so the 2020 January to March total is not
written.

Not written: the Sag's Wien app page and the data.europa.eu case study describe the reporting app and
give no counts; the district council inquiry of June 2025 asks how many Sag's Wien reports were made but
the archived file holds only the questions, not the answer.

Run with: python3 -I scripts/extract_vienna.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num_es, run  # noqa: E402

SLUG = "vienna"
LB = "vie-ma28-leistungsbericht"
ER = "vie-strassen-erhalten"
FOLDER = "vie-schlagloch-folder"
ORF = "vie-orf-strassenschaeden"
EUR = "million euros"
YEARS = ("2017", "2018", "2019", "2020", "2021")
COUNT_CAVEAT = ("The leaflet calls the table the Vienna pothole statistics and says it shows that new potholes "
                "form in the right weather; it does not say whether a pothole is counted when an inspector finds "
                "it, when a resident reports it or when it is repaired. It is a count of potholes, not a "
                "condition survey of the network, and not a count of resident requests. The table gives only "
                "January, February, March, November and December.")


def month_row(arc, month):
    """The five cells for one month, as strings, from the leaflet's statistics table."""
    g = arc.groups(month + r" ([\d.]+|-) ([\d.]+|-) ([\d.]+|-) ([\d.]+|-) ([\d.]+|-)", f"{month} row")
    return list(g)


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- MA 28 performance report, 2025 --------------------------------------------------------
    lb = led.arc(LB)
    lb.require(r"Magistratsabteilung 28 - Straßenverwaltung und Straßenbau", "department name")
    lb.require(r"ausgenommen Autobahnen und Schnellstraßen", "scope excludes motorways")
    streets, km = lb.groups(r"([\d.]+) Straßen, die insgesamt eine Länge von rund ([\d.]+) Kilometern ergeben",
                            "network size")
    streets, km = num_es(streets), num_es(km)
    claims.append(led.base(
        LB, id="vie-street-network-km",
        statement=f"Vienna's roads department, Magistratsabteilung 28, manages {streets:,} streets with a total "
                  f"length of about {km:,} kilometres, excluding motorways and expressways, according to its 2025 "
                  "performance report.",
        value=km, unit="kilometres of street", period="2025", kind="policy",
        method="Read from the opening paragraph of the department's 2025 performance report "
               "(\"6.950 Straßen, die insgesamt eine Länge von rund 2.800 Kilometern ergeben\").",
        confidence="provisional",
        caveats="A rounded figure. Motorways and expressways are run by ASFINAG, the national motorway company, "
                "and are not included."))
    sites, digs = lb.groups(r"Im Jahr 2025 hat die Stadt Wien – Straßenverwaltung und Straßenbau ([\d.]+) "
                            r"Straßenbaustellen abgewickelt und ([\d.]+) Aufgrabungen", "works and excavations")
    sites, digs = num_es(sites), num_es(digs)
    claims.append(led.base(
        LB, id="vie-street-works-2025",
        statement=f"Vienna's roads department ran {sites:,} street works sites in 2025, according to its "
                  "performance report.",
        value=sites, unit="street works sites", period="2025", kind="program_output",
        method="Read from the 2025 performance report (\"726 Straßenbaustellen abgewickelt\").",
        confidence="provisional",
        caveats="Counts every street works site the department handled, redesigns and cycle paths as well as "
                "repairs; it is not a count of pothole repairs."))
    claims.append(led.base(
        LB, id="vie-utility-excavations-2025",
        statement=f"Vienna's roads department coordinated {digs:,} excavations in the street by utility and "
                  "other operators in 2025, according to its performance report.",
        value=digs, unit="excavations coordinated", period="2025", kind="program_output",
        method="Read from the 2025 performance report (\"8.872 Aufgrabungen diverser Einbautenträger*innen im "
               "öffentlichen Straßenraum koordiniert\").",
        confidence="provisional",
        caveats="Excavations by utilities and other operators that the department coordinated, not work it "
                "did itself. The street upkeep page lists reinstatement after excavations among the damage "
                "that causes the most repair work."))
    build_amt = num_es(lb.get(r"2025 wurden für den Neu-, Um- und Ausbau des Wiener Straßennetzes rund ([\d,]+) "
                              r"Millionen Euro bereitgestellt", "construction budget"))
    claims.append(led.base(
        LB, id="vie-street-construction-budget-2025",
        statement=f"Vienna provided about {build_amt} million euros for new construction, reconstruction and "
                  "extension of its street network in 2025, according to the roads department's performance "
                  "report.",
        value=build_amt, unit=EUR, period="2025", kind="spending",
        method="Read from the 2025 performance report (\"rund 134 Millionen Euro bereitgestellt\").",
        confidence="provisional",
        caveats="An amount provided, not audited expenditure, and mostly for redesigns, greening and cycle paths "
                "rather than repair."))
    local = num_es(lb.get(r"2025 wurden etwa ([\d,]+) Millionen Euro für örtliche Sanierungsmaßnahmen auf Wiens "
                          r"Straßen aufgewendet", "local repair spending"))
    claims.append(led.base(
        LB, id="vie-local-repair-spending-2025",
        statement=f"Vienna spent about {local} million euros on local repair work on its streets in 2025, "
                  "including concrete slab repairs on the Guertel, according to the roads department's "
                  "performance report.",
        value=local, unit=EUR, period="2025", kind="spending",
        method="Read from the 2025 performance report (\"etwa 62 Millionen Euro für örtliche "
               "Sanierungsmaßnahmen auf Wiens Straßen aufgewendet\").",
        confidence="provisional",
        caveats="A rounded figure covering all local repair work, not pothole patching alone."))

    # ---- Street upkeep page --------------------------------------------------------------------
    er = led.arc(ER)
    er.require(r"Folgende Schäden verursachen die meisten Sanierungsarbeiten: Schlaglöcher", "potholes listed first")
    depots, trains = er.groups(r"insgesamt (\d+) Stützpunkte mit (\d+) Reparaturzügen betrieben", "depots and crews")
    depots, trains = int(depots), int(trains)
    claims.append(led.base(
        ER, id="vie-repair-crews-depots",
        statement=f"Vienna's roads department runs {trains} repair crews from {depots} depots to fix damage in the "
                  "street network, according to the city's page on keeping streets in repair.",
        value=trains, unit="repair crews", period="stated October 2026", kind="program_output",
        method="Read from the page's section on depots (\"insgesamt 7 Stützpunkte mit 13 Reparaturzügen "
               "betrieben\"); the page was last updated 20 October 2026.",
        confidence="provisional",
        caveats="The page says the crews make provisional repairs of frost damage and of damage that cannot wait "
                "for traffic reasons, alongside the 24-hour standby service of the waste and street cleaning "
                "department. The 2021 pothole leaflet gives ten crews for the pothole season."))

    # ---- Pothole leaflet, 2021 -----------------------------------------------------------------
    f = led.arc(FOLDER)
    f.require(r"Die Wiener Schlagloch-Statistik", "statistics table title")
    f.require(r"2017 2018 2019 2020 2021", "table years")
    f.require(r"Druck: xxx, xxx 2021", "printing year")
    rows = {m: month_row(f, m) for m in ("Jänner", "Februar", "März", "November", "Dezember")}
    for season, months, label in (("jan-mar", ("Jänner", "Februar", "März"), "January to March"),
                                  ("nov-dec", ("November", "Dezember"), "November and December")):
        for i, year in enumerate(YEARS):
            cells = [rows[m][i] for m in months]
            if any(c == "-" or c.startswith(".") for c in cells):
                continue  # 2020 March is garbled in the archive; 2021 November and December are blank
            total = sum(num_es(c) for c in cells)
            parts = " + ".join(cells)
            claims.append(led.base(
                FOLDER, id=f"vie-potholes-counted-{season}-{year}",
                statement=f"Vienna's roads department counted {total:,} potholes in {label} {year}, according to "
                          "the pothole statistics in its leaflet on potholes.",
                value=total, unit="potholes", period=f"{label} {year}", kind="program_output",
                method=f"Sum of the {label} cells for {year} in the leaflet's table \"Die Wiener "
                       f"Schlagloch-Statistik\" ({parts}).",
                confidence="provisional",
                caveats=COUNT_CAVEAT))
    if len([c for c in claims if c["id"].startswith("vie-potholes-counted-jan-mar")]) != 4:
        raise ExtractError("expected four readable January to March totals (2017, 2018, 2019, 2021)")

    f.require(r"SCHLAGLÖCHER WERDEN BINNEN 24 STUNDEN REPARIERT", "24-hour heading")
    hours = int(f.get(r"Die Stadt Wien hat es sich zum Ziel gesetzt, Schlaglöcher binnen (\d+) Stunden "
                      r"provisorisch zu schließen", "24-hour goal"))
    orf = led.arc(ORF)
    orf_hours = int(orf.get(r"Das Ziel ist, jedes Schlagloch, das gemeldet wird, innerhalb von (\d+) Stunden zu "
                            r"schließen", "ORF 24-hour goal"))
    if orf_hours != hours:
        raise ExtractError(f"leaflet goal {hours} h differs from the 2013 report's {orf_hours} h")
    claims.append(led.base(
        FOLDER, id="vie-pothole-provisional-repair-goal",
        statement=f"Vienna's roads department aims to close potholes provisionally within {hours} hours, "
                  "according to its 2021 leaflet on potholes.",
        value=hours, unit="hours (goal for provisional closure)", period="2021", kind="policy",
        method="Read from the leaflet's section \"Schlaglöcher werden binnen 24 Stunden repariert\"; an ORF Wien "
               "story of April 2013 gives the same 24-hour goal, quoting the department.",
        confidence="provisional",
        caveats="A goal for a provisional repair, usually with cold mix, not a measured repair time. No figure "
                "on how often the goal is met was found."))
    foremen, staff, crews = f.groups(r"organisieren (\d+) WerkmeisterInnen der Stadt Wien – Straßen-? ?verwaltung "
                                     r"und Straßenbau die Beseitigung der Schlaglöcher\. Dazu sind insgesamt (\d+) "
                                     r"MitarbeiterInnen in (zehn|\d+) Reparatur-? ?zügen im Einsatz", "season crews")
    crews = 10 if crews == "zehn" else int(crews)
    claims.append(led.base(
        FOLDER, id="vie-pothole-season-crews-2021",
        statement=f"In the pothole season from January to March, {foremen} foremen of Vienna's roads department "
                  f"organise pothole repair, with {staff} staff working in {crews} repair crews, according to its "
                  "2021 leaflet.",
        value=crews, unit="repair crews", period="2021", kind="program_output",
        method="Read from the leaflet (\"organisieren 40 WerkmeisterInnen ... Dazu sind insgesamt 35 "
               "MitarbeiterInnen in zehn Reparaturzügen im Einsatz\"); the leaflet writes ten as a word.",
        confidence="provisional",
        caveats="Describes the department's arrangement as of the 2021 leaflet. The city's street upkeep page, "
                "updated in 2026, gives 13 repair crews at 7 depots for all urgent repairs."))
    cost = num_es(f.get(r"Die Kosten für alle Sanierungsmaßnahmen im Straßenraum – darunter fallen auch die "
                        r"Schlaglöcher – belaufen sich jährlich insgesamt auf rund (\d+) Millionen Euro",
                        "annual repair cost"))
    claims.append(led.base(
        FOLDER, id="vie-repair-cost-annual-2021",
        statement=f"Vienna's roads department put the cost of all repair work in the street space, potholes "
                  f"included, at about {cost} million euros a year, in its 2021 leaflet on potholes.",
        value=cost, unit=EUR, period="2021", kind="spending",
        method="Read from the leaflet's section \"Schlaglöcher von der Stange gibt es nicht\".",
        confidence="provisional",
        caveats="A rounded annual figure with no year of account. The 2025 performance report gives about 62 "
                "million euros for local repair work in 2025, so the two figures may not cover the same work."))

    # ---- ORF Wien, April 2013 ------------------------------------------------------------------
    orf.require(r"Publiziert am 11\.04\.2013", "publication date")
    winter = num_es(orf.get(r"auf Wiens Straßen registriert worden\. Mehr als ([\d.]+) waren es", "winter count"))
    feb = num_es(orf.get(r"Allein im Februar wurden rund ([\d.]+) Fahrbahnschäden registriert", "February count"))
    claims.append(led.base(
        ORF, id="vie-potholes-registered-winter-2012-13",
        statement=f"More than {winter:,} potholes were registered on Vienna's streets in the winter of 2012-13, "
                  f"about {feb:,} of them in February alone, according to ORF Wien.",
        value=winter, unit="potholes", period="winter 2012-13", kind="program_output",
        method="Read from the ORF Wien story published 11 April 2013 (\"Mehr als 130.000 waren es\"; \"Allein im "
               "Februar wurden rund 40.000 Fahrbahnschäden registriert\").",
        confidence="provisional",
        caveats="Journalism, not a city publication. The story does not say who registered the potholes or how, "
                "and calls the February figure road damage rather than potholes. It says the winter had half as "
                "many again as the previous record two winters earlier."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

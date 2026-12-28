#!/usr/bin/env python3
"""Extract behavior for Warsaw: derive claims from archived copies in sources/.

All eleven listed sources were fetched, but the budget execution report came back as an empty body
(HTTP 202, zero bytes). The core sources are the annual reports of the Zarząd Dróg Miejskich (ZDM,
the municipal roads authority) for 2022 to 2025, in Polish, and the English edition of the 2025
report, used to check terms and figures.

What is used:
- ZDM annual report 2025 (Polish): the number of reports that reached ZDM through the Warsaw 19115
  contact centre each year from 2017 to 2025, and in 2025 the number about damage to footways, cycle
  paths and carriageways; the cases registered by ZDM's road emergency service (Pogotowie Drogowe),
  among them damaged carriageway; the cold mix used to make spalling safe; the length of carriageway
  given a new surface; and the length of road photographed and scanned for ZDM View. Each figure is
  checked against the English edition where it carries one.
- ZDM annual reports 2022, 2023 and 2024 (Polish): the emergency service's registered cases and the
  cold mix used, for the trend. The cold mix is cross-checked against the number of 25 kg bags each
  report gives.

Spending in złoty is not extracted in this round; any złoty figure would be held by extract_common.run
until the publish check accepts the currency (proposal 2026-12-13-001).

Not written: the 19115 roads page is a menu; the 19115 brochure gives city-wide report totals across
all subjects; the two Supreme Audit Office (NIK) documents concern road lane management (K/24/002, at
ZDM) and road signage (P/24/018, at the city office), not pavement; the Super Express article is a 2020
press summary of the 2019 report; the budget execution report is empty.

Run with: python3 -I scripts/extract_warsaw.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, run  # noqa: E402

SLUG = "warsaw"
R = {y: f"warsaw-zdm-annual-report-{y}" for y in ("2022", "2023", "2024", "2025")}
EN = "warsaw-zdm-annual-report-2025-en"
DOC = "the annual report of Warsaw's municipal roads authority (Zarząd Dróg Miejskich, ZDM) for {y}"
EMERGENCY_CAVEAT = ("Cases registered by ZDM's road emergency service come from its own daily patrols as well as from "
                    "residents and other city units, so they are neither a count of residents' requests nor a survey "
                    "of the roads. The service also handles cases on roads ZDM does not manage, which it passes on.")


def pl(s):
    """A Polish number: a space groups thousands (52 224)."""
    return int(s.replace(" ", "").replace("\u00a0", ""))


def en(s):
    return int(s.replace(",", ""))


def names_zdm(arc, what):
    """Stop if an archive no longer names ZDM, so another body's figures are never filed here."""
    if "ZDM" not in arc.flat or not re.search(r"Raport roczny ZDM|Annual Report ZDM|ZARZĄDU DRÓG MIEJSKICH", arc.flat):
        raise ExtractError(f"{what} does not name ZDM")


def build(root):
    led = Ledger(root, SLUG)
    claims = []
    a = led.arc(R["2025"])
    e = led.arc(EN)
    names_zdm(a, "2025 report")
    names_zdm(e, "2025 English report")

    # ---- 19115 reports to ZDM, 2017 to 2025 ---------------------------------------------------------
    a.require(r"Liczba zgłoszeń poprzez MCK 19115", "19115 chart title")
    series = {}
    for y in range(2017, 2026):
        series[str(y)] = pl(a.get(rf"\b{y} ?- ?(\d{{2}} ?\d{{3}})\b", f"19115 legend {y}"))
        if en(e.get(rf"\b{y} ?- ?(\d{{2}},\d{{3}})\b", f"English 19115 legend {y}")) != series[str(y)]:
            raise ExtractError(f"19115 count for {y} differs between the Polish and English editions")
    a.require(r"60 000 56 424", "top bar of the chart")
    for y, v in series.items():
        claims.append(led.base(
            R["2025"], id=f"warsaw-19115-reports-to-zdm-{y}",
            statement=f"ZDM received {v:,} reports (requests) from residents through the Warsaw 19115 contact centre in "
                      f"{y}, on every subject it handles, according to {DOC.format(y='2025')}.",
            value=v, unit="reports through the 19115 contact centre, all subjects", period=y, kind="reported_demand",
            method="Read from the legend of the chart 'Liczba zgłoszeń poprzez MCK 19115' in the section on serving "
                   "residents; each year's figure was checked against the English edition's legend.",
            confidence="provisional",
            caveats="Counts reports on every subject ZDM handles (streetlights, traffic lights, footways and more), not "
                    "potholes alone. The count reflects how much residents use the 19115 channels, which grew over the "
                    "period, and does not measure the roads."))

    surface = pl(a.get(r"uszkodzeń chodników, dróg dla rowerów i jezdni \((\d \d{3}|\d{4})\)", "surface damage reports"))
    if en(e.get(r"damage to sidewalks, bike paths and roadways\s*(?:\S+\s+){0,40}?\((\d,\d{3})\)", "English surface reports")) != surface:
        raise ExtractError("surface damage report count differs between the editions")
    a.require(r"dotyczyło uszkodzeń latarni \(8621\), problemów", "ranked subjects")
    claims.append(led.base(
        R["2025"], id="warsaw-19115-surface-damage-reports-2025",
        statement=f"ZDM received {surface:,} reports (requests) through the 19115 contact centre about damage to "
                  f"footways, cycle paths and carriageways in 2025, the third most common subject after streetlights "
                  f"and traffic lights, according to {DOC.format(y='2025')}.",
        value=surface, unit="reports about damage to footways, cycle paths and carriageways", period="2025",
        kind="reported_demand",
        method="Read from the text of the section on serving residents; the English edition gives the same figure.",
        confidence="provisional",
        caveats="Footways, cycle paths and carriageways together; the report does not separate potholes. A count of "
                "what residents reported, not a measure of the roads."))

    # ---- Road emergency service, 2022 to 2025 -------------------------------------------------------
    total_pat = (r"\b(\d{2} \d{3})(?: \S+){0,25}? (?:ZG ?ŁOSZ ?E ?N ?IA|zgłoszenia)(?: \S+){0,40}? "
                 r"(?:Z ARE ?J ?E ?STROWAN ?E|zarejestrowane)(?: \S+){0,25}? [Ww] (20 ?2 ?\d) [Rr]")
    kg_pat = r"zużyliśmy(?: \S+){0,12}? (\d{1,2} \d{3}) kg masy na zimno"
    bag_pat = r"(\d{3}) work(?:i|ów) (?:o wadze|po) 25 kg"
    for y, sid in R.items():
        arc = a if y == "2025" else led.arc(sid)
        names_zdm(arc, f"{y} report")
        arc.require(r"Pogotowie drogowe", f"{y} emergency section")
        total, yr = arc.groups(total_pat, f"{y} registered cases")
        if yr.replace(" ", "") != y:
            raise ExtractError(f"{y} registered-cases figure is labelled {yr}")
        total = pl(total)
        kg = pl(arc.get(kg_pat, f"{y} cold mix"))
        bags = int(arc.get(bag_pat, f"{y} bags"))
        if abs(bags * 25 - kg) > 25:
            raise ExtractError(f"{y}: {bags} bags of 25 kg do not give {kg} kg")
        if y == "2022" and pl(arc.get(r"otrzymaliśmy (\d{2} \d{3}) zgłoszenia", "2022 total in text")) != total:
            raise ExtractError("2022 registered cases differ between infographic and text")
        if y == "2025" and en(e.get(r"(\d{2} ?, ?\d{3}) RE ?PORTS RE ?GISTE ?RE ?D IN 2025", "English 2025 total")
                              .replace(" ", "")) != total:
            raise ExtractError("2025 registered cases differ between the editions")
        doc = DOC.format(y=y)
        claims.append(led.base(
            sid, id=f"warsaw-emergency-cases-registered-{y}",
            statement=f"ZDM's road emergency service registered {total:,} cases in {y}, from its patrols and from "
                      f"residents and other city units, according to {doc}.",
            value=total, unit="cases registered by the road emergency service", period=y, kind="program_output",
            method="Read from the infographic of the road emergency service (Pogotowie drogowe) section"
                   + (" and checked against the same figure in the text." if y == "2022" else
                      "; the English edition gives the same figure." if y == "2025" else "."),
            confidence="provisional",
            caveats=EMERGENCY_CAVEAT + " All kinds of fault are counted: streetlights are the largest group."))
        claims.append(led.base(
            sid, id=f"warsaw-cold-mix-kg-{y}",
            statement=f"ZDM's road emergency service used {kg:,} kg of cold mix to make spalling in carriageways safe in "
                      f"{y}, as a temporary repair until permanent repair with mastic asphalt, according to {doc}.",
            value=kg, unit="kg of cold mix", period=y, kind="program_output",
            method=f"Read from the text of the road emergency service section; the report's count of {bags} bags of "
                   f"25 kg gives {bags * 25:,} kg, within one bag.",
            confidence="provisional",
            caveats="Cold mix is a stopgap; the report says permanent repairs use mastic asphalt, which is not counted "
                    "here. A quantity of material, not a count of potholes or of area repaired, and it depends on "
                    "winter weather as well as on the roads."))

    # ---- 2025 only --------------------------------------------------------------------------------
    # The infographic's label is split across lines that the text column interleaves.
    road = pl(a.get(r"\b(\d{4})(?: \S+){0,12}? USZKO DZO N A(?: \S+){0,25}? J E ZD N I A", "2025 damaged carriageway"))
    if en(e.get(r"\b(\d,\d{3})(?: \S+){0,12}? DA M AG E D(?: \S+){0,25}? ROA DWAY", "English damaged roadway")) != road:
        raise ExtractError("damaged carriageway count differs between the editions")
    claims.append(led.base(
        R["2025"], id="warsaw-emergency-damaged-carriageway-2025",
        statement=f"ZDM's road emergency service registered {road:,} cases of damaged carriageway in 2025, according "
                  f"to {DOC.format(y='2025')}.",
        value=road, unit="cases of damaged carriageway registered by the road emergency service", period="2025",
        kind="program_output",
        method="Read from the infographic of the road emergency service section ('uszkodzona jezdnia'); the English "
               "edition gives the same figure.",
        confidence="provisional",
        caveats=EMERGENCY_CAVEAT + " Damaged carriageway is one category among many; the report does not say how "
                                   "many were potholes or how quickly each was repaired."))

    km = int(a.get(r"nowa nawierzchnia pojawiła się na jezdniach o łącznej długości ok\. (\d+) km", "resurfaced km"))
    if int(a.get(r"Nowa nawierzchnia pojawiła się na jezdniach ok\. (\d+) km podlegających nam dróg", "resurfaced km, 2")) != km:
        raise ExtractError("the two statements of resurfaced length differ")
    a.require(r"Podlega nam ponad 800 km warszawskich dróg", "network managed")
    claims.append(led.base(
        R["2025"], id="warsaw-resurfaced-km-2025",
        statement=f"ZDM laid a new surface on about {km} km of carriageway on the roads it manages in 2025, which it "
                  f"calls a record year for renovations, according to {DOC.format(y='2025')}.",
        value=km, unit="km of carriageway given a new surface (about)", period="2025", kind="program_output",
        method="Read from the renovation programme and carriageway renovation sections of the Polish report, which "
               "give the same length twice.",
        confidence="provisional",
        caveats="Approximate ('ok.'). The English edition's text says about 45 km beside a figure of 46 km and gives "
                "nearly 60 streets where the Polish says nearly 70; the Polish edition is used. Covers ZDM's roads "
                "only; district-managed streets are not included."))

    scanned = int(a.get(r"W zeszłym roku sfotografowaliśmy (\d+) km", "km scanned"))
    a.require(rf"{scanned} km S F OTOG R A F OWA N YC H(?: \S+){{0,40}}? W 202 5 R \. D RÓG", "scanned km infographic")
    claims.append(led.base(
        R["2025"], id="warsaw-zdm-view-scanned-km-2025",
        statement=f"ZDM photographed and scanned {scanned} km of the roads it manages in 2025 for ZDM View, a street-level "
                  f"image map and 3D model of the roads, according to {DOC.format(y='2025')}.",
        value=scanned, unit="km of road photographed and scanned", period="2025", kind="program_output",
        method="Read from the mobile road scanning section (the report, published early in 2026, says 'w zeszłym "
               "roku'); its infographic gives the same length for 2025.",
        confidence="provisional",
        caveats="An inventory of the road and its furniture, not a condition survey; the report says the models show "
                "unevenness in the surface but publishes no condition measure from them."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

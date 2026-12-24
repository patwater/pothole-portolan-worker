#!/usr/bin/env python3
"""Extract behavior for London: derive claims from archived copies in sources/.

London has no single highway authority: the 32 boroughs and the City of London Corporation
maintain local roads, and Transport for London maintains the TLRN, its red routes. This version
draws on the two borough transparency reports that were archived (City of London, Lambeth) and on
TfL's July 2026 letter to the London Assembly. The DfT index pages, the ratings and methodology
pages, and the FixMyStreet pages hold no London figures. The London-wide condition of borough roads comes
from three of DfT's regional road condition tables (RDC0121, RDC0123, RDC0131), which are ODS
spreadsheets; they are read here with the standard library (zipfile and ElementTree on content.xml),
with no spreadsheet program involved.

Run with: python3 -I scripts/extract_london.py [--root DIR]
"""
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num, run  # noqa: E402

SLUG = "london"
RAG_NAME = "Road Condition Indicator (RCI) red, amber and green categories, as reported to DfT"
RAG_SCALE = ("three categories: green, good with no treatment needed; amber, may need maintenance soon; "
             "red, poor and should be considered for maintenance")


_ODS = {"table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
        "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
        "office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0"}


def ods_sheets(path):
    """Each sheet of an ODS file as a list of rows, each row a list of cell strings (the stored value,
    else the cell's text). Repeated empty columns and rows are capped, since only filled cells matter."""
    t = "{%s}" % _ODS["table"]
    root = ET.fromstring(zipfile.ZipFile(path).read("content.xml"))
    sheets = {}
    for table in root.iter(t + "table"):
        rows = []
        for r in table.iter(t + "table-row"):
            cells = []
            for c in r:
                if c.tag not in (t + "table-cell", t + "covered-table-cell"):
                    continue
                v = c.get("{%s}value" % _ODS["office"])
                txt = " ".join("".join(p.itertext()) for p in c.findall("{%s}p" % _ODS["text"]))
                cells += [v if v is not None else txt] * min(int(c.get(t + "number-columns-repeated", "1")), 64)
            while cells and cells[-1] == "":
                cells.pop()
            if cells:
                rows.append(cells)
        sheets[table.get(t + "name")] = rows
    return sheets


class Sheet:
    """One DfT regional table: the header row (starting 'ONS Area Code'), the London row, and the notes."""

    def __init__(self, rows, notes, what):
        head = next((i for i, r in enumerate(rows) if r and r[0] == "ONS Area Code"), None)
        if head is None:
            raise ExtractError(f"anchor not found for {what}: header row")
        self.title = rows[0][0]
        self.head = rows[head]
        self.london = next((r for r in rows[head + 1:] if r[0] == "E12000007" and r[1].startswith("London")), None)
        if self.london is None:
            raise ExtractError(f"anchor not found for {what}: London row (E12000007)")
        self.notes = {r[0]: r[1] for r in notes if len(r) > 1 and r[0].startswith("note ")}
        self.what = what

    def cell(self, column):
        if column not in self.head:
            raise ExtractError(f"anchor not found for {self.what}: column {column!r}")
        v = self.london[self.head.index(column)]
        if not re.fullmatch(r"\d+", v):
            raise ExtractError(f"{self.what}: London {column} is {v!r}, not a figure")
        return int(v)

    def note(self, n, pattern):
        text = self.notes.get(f"note {n}", "")
        if not re.search(pattern, text):
            raise ExtractError(f"anchor not found for {self.what}: note {n} /{pattern}/")
        return text


def fy_label(fye):
    """DfT's 'FYE 2026' (financial year ending March 2026) as the UK financial year 2025-26."""
    return f"{fye - 1}-{str(fye)[2:]}"


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- City of London Corporation, 2026 transparency report ------------------------------------
    col = led.arc("col-transparency-report-2026")
    col.require(r"Local Highways Maintenance Transparency Report 2026", "report title")
    col.require(r"Carriageways: approximately 56 km", "network size")
    col.require(r"The B- ?road network comprises only 3\.56km across 36 surveyed sections and the City has no C- ?roads",
                "B road network note")
    tables = {
        "a": ("A roads", r"A2\.1\. A roads Year .*?2023 (\d+)% (\d+)% (\d+)% 2024 (\d+)% (\d+)% (\d+)% 2025 (\d+)% (\d+)% (\d+)%"),
        "bc": ("B and C roads", r"A2\.2\. B and C roads Year .*?2023 (\d+)% (\d+)% (\d+)% 2024 (\d+)% (\d+)% (\d+)% 2025 (\d+)% (\d+)% (\d+)%"),
    }
    for key, (label, pattern) in tables.items():
        vals = [int(x) for x in col.groups(pattern, f"{label} table")]
        for i, year in enumerate(("2023", "2024", "2025")):
            red, amber, green = vals[3 * i:3 * i + 3]
            if abs(red + amber + green - 100) > 1:
                raise ExtractError(f"City of London {label} {year} shares do not sum to 100: {red}, {amber}, {green}")
            caveat = ("Covers the Square Mile only, a 56 km carriageway network. "
                      + ("The City has 3.56 km of B road in 36 surveyed sections and no C roads, so a few sections move the share a lot. "
                         if key == "bc" else "")
                      + f"In {year} the table puts {amber} percent amber and {green} percent green. The report defines the categories "
                        "but not the survey behind them; DfT's notes say classified roads are surveyed by SCANNER vehicles.")
            claims.append(led.base(
                "col-transparency-report-2026", id=f"lon-col-{key}-road-red-{year}",
                statement=f"The City of London Corporation reports {red} percent of its {label} in the red category, "
                          f"poor and to be considered for maintenance, in {year}.",
                value=red, unit="percent of road length", period=year, kind="measured_condition",
                method=f"Read from table A2.{1 if key == 'a' else 2} ({label}) of the City of London's 2026 transparency report: "
                       f"the {year} row reads {red}% red, {amber}% amber, {green}% green.",
                confidence="provisional", caveats=caveat,
                condition_index={"name": RAG_NAME, "scale": RAG_SCALE, "survey_year": int(year),
                                 "network_share_surveyed": NOT_STATED, "survey_method": NOT_STATED}))
    u = [int(x) for x in col.groups(r"A2\.3\. U roads Year .*?2023 (\d+)% 2024 (\d+)% 2025 (\d+)%", "U roads table")]
    for year, red in zip(("2023", "2024", "2025"), u):
        claims.append(led.base(
            "col-transparency-report-2026", id=f"lon-col-u-road-red-{year}",
            statement=f"The City of London Corporation reports {red} percent of its unclassified (U) roads in the red category in {year}.",
            value=red, unit="percent of road length", period=year, kind="measured_condition",
            method=f"Read from table A2.3 (U roads) of the City of London's 2026 transparency report: the {year} row reads {red}%.",
            confidence="provisional",
            caveats="Covers the Square Mile only. The table gives the red share alone for unclassified roads. The report does not "
                    "say how unclassified roads were surveyed.",
            condition_index={"name": RAG_NAME, "scale": RAG_SCALE, "survey_year": int(year),
                             "network_share_surveyed": NOT_STATED, "survey_method": NOT_STATED}))

    repaired, permanent = col.groups(r"During 2025-26, the City repaired an estimated ([\d,]+) potholes and similar carriageway "
                                     r"defects\. Of these, around ([\d,]+) were repaired using permanent methods", "potholes repaired")
    repaired, permanent = num(repaired), num(permanent)
    claims.append(led.base(
        "col-transparency-report-2026", id="lon-col-potholes-repaired-2025-26",
        statement=f"The City of London Corporation estimates it repaired {repaired:,} potholes and similar carriageway defects in "
                  f"2025-26, around {permanent} of them by permanent methods.",
        value=repaired, unit="potholes and similar defects", period="2025-26 (financial year)", kind="program_output",
        method=f"Read from section A3.2: 'During 2025-26, the City repaired an estimated {repaired:,} potholes and similar carriageway "
               f"defects. Of these, around {permanent} were repaired using permanent methods'.",
        confidence="provisional",
        caveats="An estimate, and it counts similar carriageway defects with potholes. Authorities define and count potholes "
                "differently; the City investigates defects deeper than 20 mm.",
    ))
    depth = int(col.get(r"exceed the City's intervention level of (\d+)mm in depth", "intervention level"))
    claims.append(led.base(
        "col-transparency-report-2026", id="lon-col-intervention-depth",
        statement=f"The City of London Corporation investigates carriageway defects deeper than {depth} mm, or where location, "
                  "extent or traffic indicate action may be needed.",
        value=depth, unit="mm", period="2026 report", kind="policy",
        method=f"Read from section A3.1: 'Carriageway defects are investigated where they exceed the City's intervention level of {depth}mm in depth'.",
        confidence="provisional", caveats="An investigation threshold, not a repair deadline.",
    ))
    km = num(col.get(r"Throughout 2025-26, approximately (\d+(?:\.\d+)?)km of carriageway received planned structural maintenance",
                     "planned structural maintenance"))
    claims.append(led.base(
        "col-transparency-report-2026", id="lon-col-structural-maintenance-2025-26",
        statement=f"The City of London Corporation reports about {km} km of carriageway received planned structural maintenance in 2025-26.",
        value=km, unit="km of carriageway", period="2025-26 (financial year)", kind="program_output",
        method=f"Read from section A3.2: 'Throughout 2025-26, approximately {km}km of carriageway received planned structural maintenance'.",
        confidence="provisional", caveats="Approximate, as the report states it.",
    ))
    money = r"£([\d,]+\.\d\d)"
    total = [num(x) for x in col.groups(rf"Total spend on {money} {money} {money} highways maintenance", "total spend")]
    rows = {}
    for name, pat in (("carriageways", r"Carriageways"), ("footways", r"Footways"),
                      ("structures", r"Structures \(for"), ("drainage", r"Drainage"),
                      ("lighting", r"Street lighting"), ("other", r"Other assets")):
        rows[name] = [num(x) for x in col.groups(rf"{pat} {money} {money} {money}", f"{name} spend")]
    for i in range(3):
        if abs(sum(r[i] for r in rows.values()) - total[i]) > 0.05:
            raise ExtractError(f"City of London spend rows do not sum to the total in column {i}")
    for i, fy in ((0, "2024-25"), (1, "2025-26")):
        claims.append(led.base(
            "col-transparency-report-2026", id=f"lon-col-highway-spend-{fy}",
            statement=f"The City of London Corporation spent £{total[i]:,.2f} on highways maintenance in {fy}, "
                      f"£{rows['carriageways'][i]:,.2f} of it on carriageways.",
            value=total[i], unit="GBP", period=f"{fy} (financial year)", kind="spending",
            method=f"Read from table A4.1: 'Total spend on highways maintenance' for {fy} reads £{total[i]:,.2f} and 'Carriageways' "
                   f"£{rows['carriageways'][i]:,.2f}; the six asset rows sum to the total.",
            confidence="provisional",
            caveats="All highway assets, not carriageways alone; footways are the largest share. Most of it is funded from "
                    "development contributions (S106, S278, CIL, OSPR), per table A4.2.",
        ))

    # ---- London Borough of Lambeth, 2026-27 transparency report annex ---------------------------------
    lam = led.arc("lambeth-transparency-report-2026-27-annex")
    lam.require(r"Transparency report . Technical Annex", "annex title")
    lam.require(r"London Borough of Lambeth", "authority name")
    filled = int(lam.get(r"Number of potholes filled in 2025-26 \(estimate\) (\d+)", "potholes filled"))
    if int(lam.get(r"Lambeth completed (\d+) pothole repairs", "pothole repairs text")) != filled:
        raise ExtractError("Lambeth pothole count differs between table B3.2.1 and the note")
    other_cw, footway, all_rep = (num(x) for x in lam.groups(
        r"([\d,]+) other carriageway surface repairs, and ([\d,]+) footway surface repairs, giving a total of ([\d,]+) reactive",
        "other repairs"))
    parts = filled + other_cw + footway  # the note's three counts sum to more than its stated total
    claims.append(led.base(
        "lambeth-transparency-report-2026-27-annex", id="lon-lambeth-potholes-filled-2025-26",
        statement=f"Lambeth estimates it filled {filled} potholes in 2025-26, among {all_rep:,} reactive highway surface repairs.",
        value=filled, unit="potholes", period="2025-26 (financial year)", kind="program_output",
        method=f"Read from table B3.2.1, 'Number of potholes filled in 2025-26 (estimate)': {filled}. Note B3.2.3 gives the same count "
               f"and adds {other_cw:,} other carriageway and {footway:,} footway surface repairs, {all_rep:,} in all.",
        confidence="provisional",
        caveats="Lambeth does not record temporary and permanent repairs separately. The report itself warns that authorities "
                "count potholes differently, so counts should not be summed or compared across authorities. The note's own three "
                f"counts add to {parts:,}, not the {all_rep:,} it states, so one of them is likely misprinted.",
    ))
    col2 = r"£[\d,]+ £([\d,]+) £ ?[\d,]+"
    cap, rev, tot = (num(x) for x in lam.groups(
        rf"Total highways maintenance {col2} capital spend Total highways maintenance {col2} revenue spend Total spend {col2}",
        "Lambeth 2025-26 spend"))
    if cap + rev != tot:
        raise ExtractError(f"Lambeth 2025-26 capital {cap} + revenue {rev} differ from total {tot}")
    claims.append(led.base(
        "lambeth-transparency-report-2026-27-annex", id="lon-lambeth-highway-spend-2025-26",
        statement=f"Lambeth spent £{tot:,} on highways maintenance in 2025-26: £{cap:,} capital and £{rev:,} revenue.",
        value=tot, unit="GBP", period="2025-26 (financial year)", kind="spending",
        method=f"Read from table B1.2.1: in the 2025-26 column, total capital spend £{cap:,}, total revenue spend £{rev:,}, "
               f"total spend £{tot:,}; capital and revenue sum to the total.",
        confidence="provisional",
        caveats="All highway maintenance, not carriageways alone. The same table gives £6,601,330 for 2024-25, when a one-off "
                "£4,881,621 of other government capital was spent, so the two years are not like for like.",
    ))
    reactive = num(lam.get(r"Reactive carriageway repairs £0 £([\d,]+) £0 £([\d,]+) / patching \(permanent repairs\)",
                           "reactive permanent repairs spend"))
    claims.append(led.base(
        "lambeth-transparency-report-2026-27-annex", id="lon-lambeth-reactive-repair-spend-2025-26",
        statement=f"Lambeth spent £{reactive:,} of revenue on reactive permanent carriageway repairs and patching in 2025-26.",
        value=reactive, unit="GBP", period="2025-26 (financial year)", kind="spending",
        method=f"Read from table B1.2.3, row 'Reactive carriageway repairs / patching (permanent repairs)', 2025-26 revenue column: £{reactive:,}.",
        confidence="provisional",
        caveats="Lambeth records all reactive repairs as permanent, so this is all reactive carriageway repair spend as reported.",
    ))
    hours = int(lam.get(r"Carriageway 70mm \+ Crossing Point/ (\d+) hours (\d+) hours Defect Bend", "fastest response", 1))
    claims.append(led.base(
        "lambeth-transparency-report-2026-27-annex", id="lon-lambeth-fastest-response-target",
        statement=f"Lambeth's target for its most urgent carriageway defects, 70 mm deep or more at a crossing point or bend, "
                  f"is to make safe and repair within {hours} hours.",
        value=hours, unit="hours", period="2026-27 report", kind="policy",
        method=f"Read from table B3.1, row 'Carriageway Defect, 70mm +, Crossing Point/Bend': target make-safe and permanent "
               f"repair times both {hours} hours.",
        confidence="provisional",
        caveats="A target, not a measured response time. Shallower or shielded defects have targets of 24 hours to 25 days, "
                "and defects of 40 to 54 mm that are shielded have none.",
    ))

    # ---- TfL letter to the London Assembly, 29 July 2026 ---------------------------------------
    tfl = led.arc("gla-tfl-capital-renewals-letter-2026")
    tfl.require(r"29 July 2026", "letter date")
    tfl.require(r"Transport for London Road Network \(TLRN\) represents just 5 per cent", "TLRN share")
    tfl.require(r"Green \(0 to <40\) means good condition; no work or further investigation needed", "green definition")
    sect = tfl.get(r"3 . Percentage of the Transport for London Road Network \(TLRN\) carriageway where structural maintenance is not "
                   r"required \(condition score of 70\+\)(.*?)\*Carriageway performance scores", "TLRN carriageway table")
    series = re.findall(r"Pe13 - (\d{4}-\d{2}) (\d+\.\d)", sect)
    if len(series) != 11 or series[0][0] != "2025-26":
        raise ExtractError(f"TLRN carriageway series changed: {series}")
    for fy, v in series:
        claims.append(led.base(
            "gla-tfl-capital-renewals-letter-2026", id=f"lon-tlrn-carriageway-green-{fy}",
            statement=f"TfL reports {v} percent of the TLRN carriageway, its red-route network, in the green category "
                      f"(no structural maintenance needed) at the end of {fy}.",
            value=num(v), unit="percent of network", period=f"{fy} (financial year, period 13)", kind="measured_condition",
            method=f"Read from table 3 of TfL's Chief Finance Officer's letter of 29 July 2026 to the Assembly's Budget and Performance "
                   f"Committee: 'Pe13 - {fy}' reads {v}.",
            confidence="provisional",
            caveats="TfL roads only, which the letter puts at 5 percent of London's roads. The table heading says 'condition score of 70+' "
                    "while its footnote defines green as RCI 0 to under 40; the footnote matches DfT's RCI bands. Higher is better here, "
                    "unlike a red share.",
            condition_index={"name": "Road Condition Index (RCI), DfT-recognised, share of network in green",
                             "scale": "RCI; green 0 to under 40 means good condition, no work or further investigation needed",
                             "survey_year": fy, "network_share_surveyed": NOT_STATED, "survey_method": NOT_STATED}))
    tfl.require(r"Steady state funding is the consistent level of investment required annually to renew assets at a rate that maintains "
                r"their condition", "steady state definition")
    prop, steady = (num(x) for x in tfl.groups(r"Carriageways \(Surface\) £(\d+(?:\.\d+)?)m £(\d+(?:\.\d+)?)m", "carriageway renewals"))
    claims.append(led.base(
        "gla-tfl-capital-renewals-letter-2026", id="lon-tlrn-carriageway-renewals-proposed",
        statement=f"TfL proposes an average of £{prop:g} million a year for carriageway renewals in its business plan, against an "
                  f"estimated steady-state need of £{steady:g} million a year.",
        value=prop, unit="million GBP per year", period="TfL business plan, average per year", kind="spending",
        method=f"Read from the table under question 9 of the letter: 'Carriageways (Surface)' proposed allocation average £{prop:g}m, "
               f"steady state average £{steady:g}m.",
        confidence="provisional",
        caveats="A planned average, not money spent. The letter does not state the business plan's years in this table.",
    ))
    claims.append(led.base(
        "gla-tfl-capital-renewals-letter-2026", id="lon-tlrn-carriageway-steady-state-need",
        statement=f"TfL estimates its carriageways need £{steady:g} million a year of renewals to hold their condition steady.",
        value=steady, unit="million GBP per year", period="2026 estimate", kind="backlog",
        method=f"Read from the same table: 'Carriageways (Surface)' steady state average £{steady:g}m; the letter defines steady state "
               "as the annual investment that maintains condition without creating a backlog.",
        confidence="provisional",
        caveats="An annual need, not a backlog total. TfL roads only.",
    ))

    # ---- ALARM 2026, an industry survey of highway authorities ----------------------------------
    al = led.arc("alarm-survey-2026")
    rate = int(al.get(r"ALARM 2026 is the 31st annual survey and (\d+)% of authorities responsible for local roads in England and Wales "
                      r"responded", "response rate"))
    al.require(r"115 local authorities in England without a PFI, 22 in Wales and 32", "extrapolation note")
    m = re.search(r"Road Condition\s+Index 2025/26.*?RED\s+London\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)", al.raw, re.S)
    g = re.search(r"GREEN\s+London\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)", al.raw)
    a = re.search(r"AMBER\s+London\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)", al.raw)
    if not (m and g and a):
        raise ExtractError("anchor not found for ALARM London road condition rows")
    red, green, amber = (int(x.group(2)) for x in (m, g, a))
    if red + green + amber != 100:
        raise ExtractError(f"ALARM London all-class shares do not sum to 100: {green}, {amber}, {red}")
    target = int(m.group(1))
    claims.append(led.base(
        "alarm-survey-2026", id="lon-alarm-red-share-2025-26",
        statement=f"London boroughs responding to the 2026 ALARM industry survey reported {red} percent of their roads in red "
                  f"(poor) condition in 2025-26, against a target of {target} percent.",
        value=red, unit="percent of network", period="2025-26 (financial year)", kind="measured_condition",
        method=f"Read from the 'Road Condition Index 2025/26' table of the ALARM 2026 report, London row of the RED band: target {target}, "
               f"actual all classes {red}. The GREEN and AMBER London rows read {green} and {amber}; the three sum to 100.",
        confidence="provisional",
        caveats=f"What authorities reported to a survey commissioned by the Asphalt Industry Alliance, an asphalt trade body, not a "
                f"published measurement. {rate} percent of authorities in England and Wales responded, and results were extrapolated to "
                "all 32 London boroughs. Borough roads only; TfL roads are not in it.",
        condition_index={"name": "Road Condition Index bands as reported by authorities to the ALARM survey",
                         "scale": "green, amber and red shares of the network",
                         "survey_year": "2025-26", "network_share_surveyed": NOT_STATED,
                         "survey_method": "survey of highway authorities; underlying surveys not stated"}))
    backlog = num(al.get(r"England; £(\d+(?:\.\d+)?) million in London", "London catch-up cost"))
    chart = re.search(r"LONDON\s+£(\d+\.\d)m\s+\(£(\d+\.\d)m\)", al.raw)
    if not chart or num(chart.group(1)) != backlog:
        raise ExtractError("ALARM London catch-up cost differs between the text and the chart")
    prior = num(chart.group(2))
    claims.append(led.base(
        "alarm-survey-2026", id="lon-alarm-catch-up-cost-per-borough",
        statement=f"The 2026 ALARM survey estimates the one-time cost to clear the carriageway maintenance backlog at an average of "
                  f"£{backlog:g} million per London borough.",
        value=backlog, unit="million GBP per authority", period="2025-26 (financial year)", kind="backlog",
        method=f"Read from the ALARM 2026 report's text, '£{backlog:g} million in London', and its chart of one-time catch-up costs, "
               f"'LONDON £{backlog:g}m (£{prior:g}m)', the bracket being 2024-25.",
        confidence="provisional",
        caveats=f"An estimate reported by authorities to a trade-body survey ({rate} percent response across England and Wales, "
                "extrapolated). An average per borough, not a London total; multiplying it by the number of boroughs is not "
                "a figure the report gives.",
    ))

    # ---- DfT regional road condition tables, London region (borough and City roads) -------------------
    dft_method = ("Read with the standard library from the London row (ONS code E12000007) of DfT's table {t}, "
                  "column '{col}', in the archived ODS workbook (last updated 14 October 2026).")
    regional = ("A regional figure for the local authorities that supplied valid data that year, not for every London "
                "authority, and DfT advises caution on year-on-year trends. Borough and City of London roads only; TfL's own "
                "network (the TLRN) is not a local authority road and is reported separately. ")
    pas = ("DfT says FYE 2026 is the last year this table will be updated, because the new PAS 2161 standard from April 2026 "
           "has five condition categories that are not backward compatible with red, amber and green.")
    scanner_method = "SCANNER machine survey of 10-metre sections, as the authorities' returns require"

    path = lambda sid: Path(root) / led.sources[sid]["archive"]  # noqa: E731
    led.arc("dft-rdc0121-red-classified-by-region")  # status check only; the archive is a spreadsheet
    w121 = ods_sheets(path("dft-rdc0121-red-classified-by-region"))
    a121 = Sheet(w121["RDC0121_A_Road_and_Motorway"], w121["Notes"], "RDC0121 A roads")
    bc121 = Sheet(w121["RDC0121_B_and_C_Road"], w121["Notes"], "RDC0121 B and C roads")
    if not a121.title.startswith("Percentage of local A road and motorway length where maintenance should have been considered"):
        raise ExtractError("RDC0121 A road sheet title changed")
    a121.note(11, r"surveys were restarted for 'A' roads only in 2023")
    a121.note(6, r"This is the last year that this table will be updated")
    a121.note(5, r"10 metre subsections")
    bcnote = a121.note(3, r"in 2026 this is based on 26 out of 33")
    a121.note(8, r"Where figures have been provided by a local authority using alternative methods, they are flagged")
    if not re.search(r"\[8\] applies to T12 and U12", bc121.london[-1]):
        raise ExtractError("RDC0121 B and C London flag for alternative survey methods changed")
    rci = lambda fye: {  # noqa: E731
        "name": "Road Condition Indicator (RCI) from SCANNER surveys, share of road length in the red category",
        "scale": RAG_SCALE + "; the red share is DfT's main indicator",
        "survey_year": fy_label(fye), "network_share_surveyed": NOT_STATED, "survey_method": scanner_method}
    for fye in (2019, 2023, 2024, 2025, 2026):
        red = a121.cell(f"FYE {fye}")
        claims.append(led.base(
            "dft-rdc0121-red-classified-by-region", id=f"lon-dft-a-road-red-{fy_label(fye)}",
            statement=f"DfT's road condition statistics put {red} percent of London's local authority A road and motorway length in "
                      f"the red category, where maintenance should have been considered, in {fy_label(fye)}.",
            value=red, unit="percent of road length", period=f"{fy_label(fye)} (financial year)", kind="measured_condition",
            method=dft_method.format(t="RDC0121 (A roads and motorways)", col=f"FYE {fye}"),
            confidence="provisional",
            caveats=regional + ("Until 2020 TfL funded SCANNER surveys for all London boroughs; after a gap from 2020 to 2022, when "
                                "London figures are suppressed, the surveys restarted for A roads only in 2023, so this year and the "
                                "years from 2022-23 on may not cover the same roads. " if fye == 2019 else
                                "Surveys restarted for A roads in 2023 after a gap from 2020 to 2022, when London figures are suppressed. ")
                    + (pas if fye == 2026 else ""),
            condition_index=rci(fye)))
    for fye in (2025, 2026):
        red = bc121.cell(f"FYE {fye}")
        claims.append(led.base(
            "dft-rdc0121-red-classified-by-region", id=f"lon-dft-bc-road-red-{fy_label(fye)}",
            statement=f"DfT's road condition statistics put {red} percent of London's local authority B and C road length in the "
                      f"red category, where maintenance should have been considered, in {fy_label(fye)}.",
            value=red, unit="percent of road length", period=f"{fy_label(fye)} (financial year)", kind="measured_condition",
            method=dft_method.format(t="RDC0121 (B and C roads)", col=f"FYE {fye}"),
            confidence="provisional",
            caveats=regional + ("DfT bases the London B and C figure on 22 of 33 London authorities in 2024 and 2025 and on 26 of 33 in "
                                "2026. The London cell is flagged as including figures from authorities that used methods other than "
                                "SCANNER, which DfT says are not directly comparable. ") + (pas if fye == 2026 else ""),
            condition_index=rci(fye)))
    if "22 out of 33" not in bcnote:
        raise ExtractError("RDC0121 note 3 no longer gives 22 of 33 for 2024 and 2025")

    led.arc("dft-rdc0123-rag-classified-by-region")
    w123 = ods_sheets(path("dft-rdc0123-rag-classified-by-region"))
    for sheet, key, label, red121 in (("RDC0123_A_Road_and_Motorway", "a", "A road and motorway", a121.cell("FYE 2026")),
                                      ("RDC0123_B_and_C_Road", "bc", "B and C road", bc121.cell("FYE 2026"))):
        sh = Sheet(w123[sheet], w123["Notes"], f"RDC0123 {label}")
        sh.note(2, r"collected on a voluntary basis")
        green, amber, red = (sh.cell(f"FYE 2026 {c}") for c in ("Green", "Amber", "Red"))
        if abs(green + amber + red - 100) > 1:
            raise ExtractError(f"RDC0123 London {label} FYE 2026 shares do not sum to 100")
        claims.append(led.base(
            "dft-rdc0123-rag-classified-by-region", id=f"lon-dft-{key}-road-green-2025-26",
            statement=f"DfT's road condition statistics put {green} percent of London's local authority {label} length in the green "
                      f"category, needing no further investigation or work, in 2025-26, with {amber} percent amber and {red} percent red.",
            value=green, unit="percent of road length", period="2025-26 (financial year)", kind="measured_condition",
            method=dft_method.format(t=f"RDC0123 ({label}s)", col="FYE 2026 Green") + f" The Amber and Red columns read {amber} and {red}.",
            confidence="provisional",
            caveats=regional + "Amber and green are reported voluntarily, so this table covers only the authorities that reported all "
                    f"three categories, and its red share can differ from RDC0121's ({red121} percent for the same roads and year). "
                    + pas,
            condition_index={"name": "Road Condition Indicator (RCI) from SCANNER surveys, red, amber and green shares of road length",
                             "scale": RAG_SCALE, "survey_year": "2025-26",
                             "network_share_surveyed": NOT_STATED,
                             "survey_method": scanner_method}))

    led.arc("dft-rdc0131-red-unclassified-by-region")
    w131 = ods_sheets(path("dft-rdc0131-red-unclassified-by-region"))
    u131 = Sheet(w131["RDC0131"], w131["Notes"], "RDC0131 unclassified roads")
    u131.note(2, r"There is no mandated method for the collection of condition data on unclassified roads")
    u131.note(8, r"in 2024, 27 out of the 33 provided data, this figure has since increased further")
    u131.note(4, r"not directly comparable with those for other road classifications")
    for fye in (2023, 2024, 2025, 2026):
        red = u131.cell(f"FYE {fye}")
        claims.append(led.base(
            "dft-rdc0131-red-unclassified-by-region", id=f"lon-dft-u-road-red-{fy_label(fye)}",
            statement=f"DfT's road condition statistics put {red} percent of London's unclassified local road length in the red "
                      f"category, where maintenance should have been considered, in {fy_label(fye)}.",
            value=red, unit="percent of road length", period=f"{fy_label(fye)} (financial year)", kind="measured_condition",
            method=dft_method.format(t="RDC0131 (unclassified roads)", col=f"FYE {fye}"),
            confidence="provisional",
            caveats=regional + "There is no mandated survey method for unclassified roads, and DfT says this table is not directly "
                    "comparable with the classified road tables. DfT says 27 of 33 London authorities supplied data in 2024 and more "
                    "since; from 2020 to 2022 only 12 to 15 did.",
            condition_index={"name": "Share of unclassified road length where maintenance should have been considered (red)",
                             "scale": "share of 10-metre sections whose condition data indicated poor condition",
                             "survey_year": fy_label(fye),
                             "network_share_surveyed": NOT_STATED,
                             "survey_method": "no mandated method; DfT says CVI and DVI visual surveys have been the most common"}))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

#!/usr/bin/env python3
"""Assess behavior for London: re-derive every claim from its archive by a second path.

Extract read the PDFs in layout mode with regular expressions over whitespace-collapsed text, and the
DfT workbooks with ElementTree. This script reads the PDFs as `pdftotext -raw` lines, where each
table row prints on a line of its own, and reads the workbooks' content.xml with plain regular
expressions over the XML text, splitting rows and cells by their tags, with no XML parser.

The City of London report prints its B and C road table after the unclassified road table in raw
reading order (the table sits beside its heading on the page); the three-column table is the B and C
one, since the unclassified table gives a red share only.

Usage: python3 -I scripts/assess_london.py [--root DIR] [--dry-run]
"""
import html
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "london"
ROOT = Path(__file__).resolve().parent.parent
COL = "col-transparency-report-2026"
LAM = "lambeth-transparency-report-2026-27-annex"
TFL = "gla-tfl-capital-renewals-letter-2026"
ALARM = "alarm-survey-2026"

JUDGMENT = {
    "lon-col-bc-road-red-2023": "3.56 km of B road in 36 sections, so a few sections move the share a lot",
    "lon-col-bc-road-red-2024": "3.56 km of B road in 36 sections, so a few sections move the share a lot",
    "lon-col-bc-road-red-2025": "3.56 km of B road in 36 sections, so a few sections move the share a lot",
    "lon-col-potholes-repaired-2025-26": "an estimate that counts similar defects with potholes",
    "lon-col-structural-maintenance-2025-26": "an approximate figure",
    "lon-lambeth-potholes-filled-2025-26": "an estimate, and the note's own repair counts do not add to its total",
    "lon-tlrn-carriageway-steady-state-need": "TfL's own estimate of need, not a measurement",
    "lon-alarm-red-share-2025-26": "a trade-body survey of authorities, extrapolated, not a measurement",
    "lon-alarm-catch-up-cost-per-borough": "a trade-body survey estimate, extrapolated",
    "lon-dft-bc-road-red-2024-25": "22 of 33 London authorities, some by non-SCANNER methods DfT calls not comparable",
    "lon-dft-bc-road-red-2025-26": "26 of 33 London authorities, some by non-SCANNER methods DfT calls not comparable",
    "lon-dft-a-road-green-2025-26": "amber and green are voluntary returns from a subset of authorities",
    "lon-dft-bc-road-green-2025-26": "amber and green are voluntary returns from a subset of authorities",
    "lon-dft-a-road-red-2018-19": "the last year before the 2020-2022 gap; coverage may differ from the later years",
}
for _fy in ("2025-26", "2024-25", "2023-24", "2022-23", "2021-22", "2020-21", "2019-20", "2018-19", "2017-18",
            "2016-17", "2015-16"):
    JUDGMENT[f"lon-tlrn-carriageway-green-{_fy}"] = ("the table heading says condition score of 70+ while its footnote "
                                                     "defines green as RCI under 40")

SOURCES = {
    "121": "sources/18d7cf00fe2c808c1bf7bed1a20aaa54d4d1650c2594582c04fb371561303cb8.ods",
    "123": "sources/0c87726363a8d412cecce59c477900e2351df326121d83f0b0ee1a68029965c8.ods",
    "131": "sources/fffd2a6afee1b4912a399bc59f7c49f5df90366eb59a2fa0295f2221ced08274.ods",
}
_XML = {}


def ods_row(key, sheet, first):
    """Cells of the first row of `sheet` whose first cell is `first`, read from content.xml by regex."""
    if key not in _XML:
        _XML[key] = zipfile.ZipFile(ROOT / SOURCES[key]).read("content.xml").decode("utf-8")
    xml = _XML[key]
    start = xml.index(f'<table:table table:name="{sheet}"')
    body = xml[start:xml.index("</table:table>", start)]
    for row in re.findall(r"<table:table-row[^>]*>(.*?)</table:table-row>", body, re.S):
        cells = []
        for attrs, inner in re.findall(r"<table:(?:covered-)?table-cell([^>]*?)(?:/>|>(.*?)</table:(?:covered-)?table-cell>)",
                                       row, re.S):
            v = re.search(r'office:value="([^"]*)"', attrs)
            text = html.unescape(re.sub(r"<[^>]+>", "", inner or ""))
            rep = re.search(r'table:number-columns-repeated="(\d+)"', attrs)
            cells += [v.group(1) if v else text] * min(int(rep.group(1)) if rep else 1, 64)
        if cells and cells[0] == first:
            return cells
    raise ValueError(f"no row {first} in {sheet}")


def ods_cell(key, sheet, column):
    head = ods_row(key, sheet, "ONS Area Code")
    return int(ods_row(key, sheet, "E12000007")[head.index(column)])


def fye(fy):
    """'2025-26' as DfT's column year, FYE 2026."""
    return int(fy[:4]) + 1


def derive(t, cid):
    if cid.startswith("lon-col-") and "-road-red-" in cid:
        ls = t.lines(COL)
        key, year = re.match(r"lon-col-(a|bc|u)-road-red-(\d{4})", cid).groups()
        if key == "u":
            i = ls.index("A2.3. U roads")
            row = next(ln for ln in ls[i:i + 10] if ln.startswith(year + " "))
            return int(row.split()[1].rstrip("%")), "raw line under A2.3: year and one percentage"
        three = [n for n, ln in enumerate(ls) if re.fullmatch(rf"{year} \d+% \d+% \d+%", ln)]
        if len(three) != 2:
            return None, f"expected two three-column rows for {year}, found {len(three)}"
        a_row, bc_row = (ls[n].split() for n in three)
        if three[0] > ls.index("A2.2. B and C roads"):
            return None, "first three-column table is not the A road table"
        row = a_row if key == "a" else bc_row
        if sum(int(x.rstrip("%")) for x in row[1:]) not in (99, 100, 101):
            return None, "row does not sum to 100"
        return int(row[1].rstrip("%")), "raw lines: year, red, amber, green; A table first, B and C table second"
    if cid == "lon-col-potholes-repaired-2025-26":
        ln = t.line_with(COL, "the City repaired an estimated")
        return int(re.search(r"estimated ([\d,]+) potholes", ln).group(1).replace(",", "")), "raw line"
    if cid == "lon-col-intervention-depth":
        ln = t.line_with(COL, "intervention level of")
        return int(re.search(r"intervention level of (\d+)mm", ln).group(1)), "raw line"
    if cid == "lon-col-structural-maintenance-2025-26":
        ln = t.line_with(COL, "Throughout 2025-26, approximately")
        return int(re.search(r"approximately (\d+)km of", ln).group(1)), "raw line"
    if cid == "lon-lambeth-potholes-filled-2025-26":
        ln = t.line_with(LAM, "B3.2.1 - Number of potholes filled in 2025-26 (estimate)")
        return int(ln.split()[-1]), "raw line B3.2.1"
    if cid == "lon-lambeth-fastest-response-target":
        ls = t.lines(LAM)
        i = ls.index("70mm + Crossing Point/")
        if ls[i + 1] != "Bend":
            return None, "row label does not continue with Bend"
        a, b = re.fullmatch(r"(\d+) hours (\d+) hours", ls[i + 2]).groups()
        return (int(a) if a == b else None), "raw lines: 70mm + Crossing Point/ Bend, then make-safe and repair hours"
    if cid.startswith("lon-tlrn-carriageway-green-"):
        fy = cid.rsplit("green-", 1)[1]
        ls = t.lines(TFL)
        start = next(i for i, ln in enumerate(ls) if ln.startswith("Pe13 - "))
        block = ls[start:start + 11]
        if not all(re.fullmatch(r"Pe13 - \d{4}-\d{2} \d+\.\d", ln) for ln in block):
            return None, "first Pe13 series is not eleven rows with one decimal"
        row = next(ln for ln in block if ln.startswith(f"Pe13 - {fy} "))
        return float(row.split()[-1]), "raw lines: the first series of Pe13 rows (table 3, carriageway)"
    if cid == "lon-tlrn-carriageway-steady-state-need":
        ln = t.line_with(TFL, "Carriageways (Surface)")
        return int(re.search(r"£\d+m £(\d+)m", ln).group(1)), "raw line: Carriageways (Surface) proposed and steady state"
    if cid == "lon-alarm-red-share-2025-26":
        ls = t.lines(ALARM)
        london = [ln for ln in ls if re.match(r"London \d+ ", ln)]
        red = re.sub(r"[^\d ]", " ", london[2]).split()
        green = re.sub(r"[^\d ]", " ", london[0]).split()
        amber = re.sub(r"[^\d ]", " ", london[1]).split()
        if int(red[1]) + int(green[1]) + int(amber[1]) != 100:
            return None, "green, amber and red London rows do not sum to 100"
        return int(red[1]), "raw lines: the three London rows of the condition table (green, amber, red); second figure"
    if cid == "lon-alarm-catch-up-cost-per-borough":
        ln = t.line_with(ALARM, "million in London and")
        return float(re.search(r"£([\d.]+) million in London", ln).group(1)), "raw line"
    m = re.fullmatch(r"lon-dft-(a|bc|u)-road-(red|green)-(\d{4}-\d{2})", cid)
    if m:
        key, band, fy = m.groups()
        if key == "u":
            return ods_cell("131", "RDC0131", f"FYE {fye(fy)}"), "content.xml by regex: RDC0131, London row"
        sheet = {"a": "A_Road_and_Motorway", "bc": "B_and_C_Road"}[key]
        if band == "red":
            return ods_cell("121", f"RDC0121_{sheet}", f"FYE {fye(fy)}"), f"content.xml by regex: RDC0121_{sheet}, London row"
        green, amber, red = (ods_cell("123", f"RDC0123_{sheet}", f"FYE {fye(fy)} {c}") for c in ("Green", "Amber", "Red"))
        if abs(green + amber + red - 100) > 1:
            return None, "RDC0123 London shares do not sum to 100"
        return green, f"content.xml by regex: RDC0123_{sheet}, London row; green, amber and red sum to 100"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

#!/usr/bin/env python3
"""Assess behavior for Vienna: re-derive every claim from its archive by a second path.

Extract read the roads department's pages as regex-stripped, whitespace-collapsed text and the pothole
leaflet as layout or reading-order text matched with one pattern per row. This script reads the pages
through html.parser, one text part per line, and the leaflet as `pdftotext -raw` lines, where each month
of the statistics table is one line of five cells; it finds the line, splits it and sums the cells
itself, parsing the Austrian thousands separator without num_es.

The pothole counts stay provisional because the leaflet does not say what is counted (found by
inspectors, reported by residents or repaired). The 2013 winter figure stays provisional because it is
journalism.

Usage: python3 -I scripts/assess_vienna.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "vienna"
LB = "vie-ma28-leistungsbericht"
ER = "vie-strassen-erhalten"
FOLDER = "vie-schlagloch-folder"
ORF = "vie-orf-strassenschaeden"
YEARS = ["2017", "2018", "2019", "2020", "2021"]
MONTHS = {"jan-mar": ["Jänner", "Februar", "März"], "nov-dec": ["November", "Dezember"]}
UNCLEAR = ("the leaflet does not say whether a pothole is counted when an inspector finds it, when a resident "
           "reports it or when it is repaired")
JUDGMENT = {f"vie-potholes-counted-{s}-{y}": UNCLEAR for s in MONTHS for y in YEARS}
JUDGMENT["vie-potholes-registered-winter-2012-13"] = ("a 2013 news story quoting the department, not a city "
                                                       "publication, and it does not say how potholes were "
                                                       "registered")


def at(s):
    """An Austrian integer: '.' groups thousands."""
    if not re.fullmatch(r"\d{1,3}(?:\.\d{3})*", s):
        raise ValueError(f"not an Austrian integer: {s!r}")
    return int(s.replace(".", ""))


def table(t):
    rows = {}
    for ln in t.lines(FOLDER):
        parts = ln.split(" ")
        if parts[0] in ("Jänner", "Februar", "März", "November", "Dezember") and len(parts) == 6:
            rows[parts[0]] = parts[1:]
    return rows


def derive(t, cid):
    if cid == "vie-street-network-km":
        ln = t.line_with(LB, "Straßen, die insgesamt eine Länge von rund")
        return at(re.search(r"eine Länge von rund ([\d.]+) Kilometern", ln).group(1)), \
            "html.parser line: eine Länge von rund N Kilometern"
    if cid in ("vie-street-works-2025", "vie-utility-excavations-2025"):
        ln = t.line_with(LB, "Straßenbaustellen abgewickelt")
        sites, digs = re.search(r"([\d.]+) Straßenbaustellen abgewickelt und ([\d.]+) Aufgrabungen", ln).groups()
        return at(sites if cid == "vie-street-works-2025" else digs), \
            "html.parser line: N Straßenbaustellen abgewickelt und M Aufgrabungen"
    if cid == "vie-repair-crews-depots":
        ln = t.line_with(ER, "Reparaturzügen betrieben")
        depots, crews = re.search(r"insgesamt (\d+) Stützpunkte mit (\d+) Reparaturzügen", ln).groups()
        if depots != "7":
            return None, f"depots read as {depots}"
        return int(crews), "html.parser line: insgesamt 7 Stützpunkte mit N Reparaturzügen"
    if cid.startswith("vie-potholes-counted-"):
        season, year = cid.rsplit("-", 1)[0].replace("vie-potholes-counted-", ""), cid.rsplit("-", 1)[1]
        rows = table(t)
        i = YEARS.index(year)
        cells = [rows[m][i] for m in MONTHS[season]]
        return sum(at(c) for c in cells), f"pdftotext -raw table lines, column {year}: {' + '.join(cells)}"
    if cid == "vie-pothole-provisional-repair-goal":
        ln = t.line_with(FOLDER, "provisorisch zu schließen")
        orf = t.line_with(ORF, "Das Ziel ist, jedes Schlagloch")
        a = int(re.search(r"binnen (\d+) Stunden provisorisch", ln).group(1))
        b = int(re.search(r"innerhalb von (\d+) Stunden", orf).group(1))
        if a != b:
            return None, f"leaflet {a} h, ORF {b} h"
        return a, "pdftotext -raw line: binnen N Stunden provisorisch; ORF line gives the same hours"
    if cid == "vie-pothole-season-crews-2021":
        ln = t.line_with(FOLDER, "MitarbeiterInnen in")
        word = re.search(r"MitarbeiterInnen in (\w+) Reparatur", ln).group(1)
        return {"zehn": 10}.get(word, None if not word.isdigit() else int(word)), \
            f"pdftotext -raw line: MitarbeiterInnen in {word} Reparatur-"
    if cid == "vie-potholes-registered-winter-2012-13":
        ln = t.line_with(ORF, "Mehr als")
        return at(re.search(r"Mehr als ([\d.]+) waren es", ln).group(1)), "html.parser line: Mehr als N waren es"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

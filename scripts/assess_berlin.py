#!/usr/bin/env python3
"""Assess behavior for Berlin: re-derive every claim from its archive by a second path.

Extract read each PDF as `pdftotext -layout` text collapsed to one line. This script reads the
`pdftotext -raw` lines (reading order, not layout) through assess_common, joins them, and matches
patterns written for that text. The audit court's condition charts lose their labels in raw order, so
the chart band is read from the `-layout` lines of the one page that holds Ansicht 44, as the line
after "Gesamt", and checked against the share the report's text states.

Usage: python3 -I scripts/assess_berlin.py [--root DIR] [--dry-run]
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "berlin"
RH = "berlin-rechnungshof-2026"
FP = "berlin-s19-22501"
JUDGMENT = {
    "berlin-mitte-small-defects-repaired-2024": "the district gives a rounded figure (\"ca.\")",
}


def de(s):
    return int(s.replace(".", ""))


def chart_row(t, view, stated):
    """The five bands of the Gesamt row of one chart, from the layout lines of the page that holds it."""
    path = Path(t.root) / t.sources[RH]["archive"]
    pages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(path)], capture_output=True,
                                                                text=True, check=True).stdout).group(1))
    for page in range(170, min(pages, 200) + 1):
        out = subprocess.run(["pdftotext", "-layout", "-f", str(page), "-l", str(page), str(path), "-"],
                             capture_output=True, text=True, check=True).stdout
        if f"Ansicht {view}: Zustandswerte" not in out:
            continue
        ls = [ln for ln in out.splitlines() if ln.strip()]
        start = next(i for i, ln in enumerate(ls) if f"Ansicht {view}: Zustandswerte" in ln)
        g = next(i for i in range(start, len(ls)) if ls[i].strip() == "Gesamt")
        bands = [int(x) for x in re.findall(r"(\d+)\s*%", ls[g + 1])]
        if len(bands) != 5 or sum(bands) not in (99, 100, 101) or bands[3] + bands[4] != stated:
            return None, f"page {page}: band row {bands} does not fit the stated {stated} per cent"
        return bands, f"page {page} layout line after Gesamt ({bands}), worst two bands sum to the text's {stated}"
    return None, f"Ansicht {view} not found"


def derive(t, cid):
    rh = t.joined(RH)
    if cid == "berlin-main-roads-poor-share-homogeneous-2025":
        v = int(re.search(r"Hälfte \((\d+) %\) aller homogenen Straßenabschnitte", rh).group(1))
        bands, how = chart_row(t, 44, v)
        return (v if bands else None), "raw text 'mehr als die Hälfte (N %)'; " + how
    if cid == "berlin-main-roads-action-share-homogeneous-2025":
        v = int(re.search(r"Hälfte \((\d+) %\) aller homogenen Straßenabschnitte", rh).group(1))
        bands, how = chart_row(t, 44, v)
        return (bands[4] if bands else None), how
    if cid == "berlin-main-roads-poor-share-20m-2025":
        v = int(re.search(r"Drittel \((\d+) %\) aller im EMS erfassten Verkehrsflächen", rh).group(1))
        bands, how = chart_row(t, 43, v)
        return (v if bands else None), "raw text 'mehr als ein Drittel (N %)'; " + how
    if cid == "berlin-roads-not-condition-rated-2025":
        m = re.search(r"4\.200 km - 230 km .{0,40}?= 3\.970 km .{0,40}?3\.970 km : 5\.400 km = 0,735", rh)
        if not m:
            return None, "footnote 339 calculation not found"
        return round(3970 / 5400 * 100, 1), "recomputed 3,970 / 5,400 from footnote 339"
    if cid == "berlin-roads-construction-data-share-2025":
        return int(re.search(r"Nur für (\d+) % der öffentlichen Straßen", rh).group(1)), "raw text, T 247"
    if cid == "berlin-districts-not-using-condition-data-2025":
        w = re.search(r"(\w+) der zwölf Bezirksämter \(Stand: 31\. Dezember 2025\)", rh).group(1)
        return {"Sieben": 7}.get(w), f"raw text '{w} der zwölf Bezirksämter'"
    if cid == "berlin-street-inspection-intervals":
        sa = t.joined("berlin-s19-25239")
        ok = re.search(r"Hauptverkehrsstraßen zweimal in einem Monat und Nebennetzstraßen einmal in zwei Monaten", sa)
        return ("twice a month" if ok else None), "raw text of the Pankow quotation"
    fp = t.joined(FP)
    if cid == "berlin-mitte-small-defects-repaired-2024":
        v = re.search(r"Straßenflächen 2024: Produkt 78783 Mängelbeseitigung < 5m² ca\. ([\d.]+) Stellen", fp)
        return de(v.group(1)), "raw text, Mitte's 2024 line"
    if cid == "berlin-steglitz-zehlendorf-defects-repaired-2024":
        i = fp.index("Das Bezirksamt Steglitz-Zehlendorf")
        v = re.search(r"Menge in Produkt 78783.{0,80}?2024 ([\d.]+)", fp[i:])
        return de(v.group(1)), "raw text, first table after Steglitz-Zehlendorf's answer"
    if cid == "berlin-charlottenburg-wilmersdorf-defects-repaired-2024":
        i = fp.index("Aufstellung der Mengen gemäß Vergleichsbericht")
        vals = re.findall(r"([\d.]+) St\.", fp[i:i + 600])
        return (de(vals[3]) if len(vals) >= 4 else None), "raw text, fourth 'St.' figure after the KLR heading"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

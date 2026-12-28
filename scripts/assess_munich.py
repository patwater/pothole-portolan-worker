#!/usr/bin/env python3
"""Assess behavior for Munich: re-derive every claim from its archive by a second path.

Extract read the two council papers as `pdftotext -layout` text collapsed to one line and matched
whole sentences. This script reads them as `pdftotext -raw` lines through assess_common: each condition
table is found by walking from the network's heading line to the band's heading line and reading the
line after "2005 2011 2016"; the other figures are read from the one raw line that holds them. The damage
reporting page is read through the HTML parser, where the processing time is the line after
"Bearbeitungszeit".

Approximate figures ("ca.", "rund", "knapp") stay provisional, and so do the cycle path shares, whose
classes the paper names but does not define.

Usage: python3 -I scripts/assess_munich.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "munich"
COND = "munich-ris-5157024"
CYCLE = "munich-ris-5783698"
DAMAGE = "munich-damage-reporting"
UNDEFINED = "the paper names the cycle path condition classes but does not define them or say whether shares are of length or area"
JUDGMENT = {
    "munich-main-streets-share-of-maintenance-funds": "the paper gives the share as 'knapp' (just under) and names no years",
    "munich-cycle-paths-good-share-2015": "approximate ('ca.'); " + UNDEFINED,
    "munich-cycle-paths-satisfactory-share-2015": UNDEFINED,
    "munich-cycle-paths-sufficient-share-2015": "approximate ('ca.'); " + UNDEFINED,
    "munich-cycle-paths-renovated-km-2014-2019": "rounded ('rund'), and the paper dates the work both from 2014 and from 2015",
}
NET_HEAD = {"side": "Situation im Nebenstraßennetz", "main": "Situation im Hauptstraßennetz"}
BAND_HEAD = {"very-poor": "(sehr schlecht):", "very-good": "(sehr gut):"}
YEARS = ("2005", "2011", "2016")


def de(s):
    return float(s.replace(",", "."))


def table(t, net, band):
    ls = t.lines(COND)
    i = next(k for k, ln in enumerate(ls) if ln.endswith(NET_HEAD[net]))
    j = next(k for k in range(i, len(ls)) if ls[k].startswith("Entwicklung des Flächenanteils") and ls[k].endswith(BAND_HEAD[band]))
    if ls[j + 1] != "2005 2011 2016":
        return None
    vals = re.fullmatch(r"([\d,]+) % ([\d,]+) % ([\d,]+) %", ls[j + 2])
    return dict(zip(YEARS, (de(v) for v in vals.groups()))) if vals else None


def derive(t, cid):
    m = re.fullmatch(r"munich-(side|main)-streets-(very-poor|very-good)-share-(\d{4})", cid)
    if m:
        net, band, year = m.groups()
        row = table(t, net, band)
        if not row:
            return None, f"{net} {band} table not found in raw lines"
        return row[year], f"raw lines: {NET_HEAD[net]} > band {BAND_HEAD[band]} > line after the year header {row}"
    if cid == "munich-street-inspection-cycle":
        ln = t.line_with(COND, "im Turnus von")
        if "im Turnus von einer, drei, sechs oder zwölf Wochen kontrolliert" not in ln:
            return None, f"inspection line not as expected: {ln}"
        return "1, 3, 6 or 12 weeks", "raw line 'im Turnus von einer, drei, sechs oder zwölf Wochen', words read as numbers"
    if cid == "munich-main-streets-share-of-maintenance-funds":
        a = int(re.search(r"Anteil von knapp (\d+) %", t.line_with(COND, "Anteil von knapp")).group(1))
        b = int(re.match(r"(\d+) % der Unterhaltsmittel", t.line_with(COND, "% der Unterhaltsmittel")).group(1))
        return (a if a + b == 100 else None), f"raw lines: knapp {a} % and {b} % of funds sum to 100"
    if cid.startswith("munich-cycle-paths-") and cid.endswith("-share-2015"):
        j = " ".join(ln for ln in t.lines(CYCLE) if ln)
        g = re.search(r"Zustand bei ca\. (\d+) % aller Radwege gut bis sehr gut, bei (\d+) % aller Radwege zufriedenstellend "
                      r"und bei ca\. (\d+) % aller Radwege ausreichend ist", j)
        vals = [int(x) for x in g.groups()]
        if sum(vals) != 100:
            return None, f"shares {vals} do not sum to 100"
        pick = {"good": 0, "satisfactory": 1, "sufficient": 2}[cid.split("-")[3]]
        return vals[pick], f"joined raw lines, the three classes {vals} sum to 100"
    if cid == "munich-cycle-paths-renovated-km-2014-2019":
        a = int(re.search(r"rund (\d+) km Radwegen", t.line_with(CYCLE, "km Radwegen")).group(1))
        b = int(re.search(r"ca\. (\d+) km$", t.line_with(CYCLE, "seit der Erhöhung der Nahmobilitätspauschale ca.")).group(1))
        return (a if a == b else None), f"raw bullet line 'rund {a} km Radwegen' and the later line 'ca. {b} km' agree"
    if cid == "munich-damage-report-processing-time":
        nxt = t.line_after(DAMAGE, "Bearbeitungszeit")
        return ("as soon as possible" if nxt == "Wir bearbeiten Ihre Meldung schnellstmöglich." else None), \
            f"parsed page: line after 'Bearbeitungszeit' is '{nxt}'"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

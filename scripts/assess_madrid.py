#!/usr/bin/env python3
"""Assess behavior for Madrid: re-derive every claim from its archive by a second path.

Extract read the 2016-2017 summary PDF in layout mode and matched rows by regex on the flattened
text. This script reads the `pdftotext -raw` lines, where each table row prints as one line that
starts with its label, and re-adds the figures itself. The two portal pages are read through
html.parser, one text node per line; the yearly-file count is checked against the year headings on
Madrid's own portal page, a second archive.

Usage: python3 -I scripts/assess_madrid.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "madrid"
P = "mad-avisos-2016-2017"
C = "mad-avisa-catalog"
R = "mad-avisa-2023"
UNDEFINED = "the pavements section (PAVIMENTOS) is not defined in any archived source and may cover footways"
JUDGMENT = {
    "mad-reports-pavements-2017": UNDEFINED + "; the figure is a sum the source does not print",
    "mad-reports-pavements-share-2017": UNDEFINED,
    "mad-reports-pavements-peak-month-2017": UNDEFINED,
}


def es(s):
    return int(s.replace(".", ""))


def row(t, label, n):
    """Figures of the one raw line that is `label` followed by exactly n figures."""
    hits = [ln for ln in t.lines(P) if re.fullmatch(rf"{re.escape(label)}( [\d.]+){{{n}}}", ln)]
    if len(hits) != 1:
        raise ValueError(f"{len(hits)} rows for {label}")
    return [es(x) for x in hits[0].split()[len(label.split()):]]


def derive(t, cid):
    if not any("MADRID" in ln for ln in t.lines(P)):
        return None, "the summary no longer names Madrid"
    if cid.startswith("mad-reports-received-all-"):
        year = cid.rsplit("-", 1)[1]
        figs = row(t, year, 13)
        if len(figs) != 13 or sum(figs[:12]) != figs[12]:
            return None, f"raw {year} row does not read as twelve months and a total"
        return figs[12], f"raw line '{year} …': twelve months re-added to the printed total"
    if cid.startswith("mad-reports-pavements-"):
        pave = row(t, "PAVIMENTOS", 12)
        if len(pave) != 12:
            return None, "raw PAVIMENTOS line is not twelve months"
        grand = row(t, "TOTAL GENERAL", 1)
        if grand != [row(t, "2017", 13)[12]]:
            return None, "the section table's grand total differs from the 2017 total"
        grand = grand[0]
        if cid.endswith("pavements-2017"):
            return sum(pave), "raw PAVIMENTOS line, twelve months added"
        if cid.endswith("share-2017"):
            return round(100 * sum(pave) / grand, 1), "raw PAVIMENTOS sum over the raw TOTAL GENERAL figure"
        if cid.endswith("peak-month-2017"):
            if pave.index(max(pave)) != 1:
                return None, "the largest month is not February"
            return max(pave), "raw PAVIMENTOS line, largest month (second column, February)"
    if cid == "mad-avisos-yearly-files":
        ls = t.lines(C)
        if "Ayuntamiento de Madrid" not in ls:
            return None, "catalog record no longer names Madrid City Council"
        years = sorted({int(m.group(1)) for ln in ls
                        if (m := re.fullmatch(r"Avisos ciudadanos (?:recibidos|tramitados) \((?:AVISA|SIC)\)\. (20\d\d)", ln))})
        portal = sorted({int(ln) for ln in t.lines(R) if re.fullmatch(r"20\d\d", ln)})
        if years != portal:
            return None, f"catalog years {years} differ from the Madrid portal's year headings {portal}"
        if t.line_after(C, "Distribuciones") != "(47)":
            return None, "distribution count changed"
        return len(years), "html.parser lines of the catalog record, matched by the year headings on Madrid's portal page"
    if cid == "mad-avisos-2023-fields":
        ls = t.lines(R)
        i = ls.index("Column")
        if ls[i + 1:i + 4] != ["Tipo", "Label", "Descripción"]:
            return None, "data dictionary head changed"
        j = next(k for k in range(i, len(ls)) if ls[k].startswith("Portal dedicado"))
        body = ls[i + 4:j]
        names, types = body[0::2], body[1::2]
        if set(types) != {"text"} or len(names) != len(types):
            return None, "data dictionary does not alternate field and type"
        return len(names), "html.parser lines of the data dictionary, field and type alternating"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

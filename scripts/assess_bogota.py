#!/usr/bin/env python3
"""Assess behavior for Bogotá: re-derive every claim from its archive by a second path.

Extract read PDFs in layout or reading order and matched flattened sentences; this script reads the
`pdftotext -raw` lines, where each table row is one line, and splits them itself. Shares are
recomputed from the km-carril parts, and Spanish number formats are parsed here independently.

Usage: python3 -I scripts/assess_bogota.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "bogota"
JUDGMENT = {
    "bog-umv-potholes-filled-2024": "a press item whose yearly figures add to 200,471 while its text says 211,471",
    "bog-umv-potholes-filled-2025": "a press item whose yearly figures add to 200,471 while its text says 211,471",
    "bog-umv-potholes-filled-2026": "a press item whose yearly figures add to 200,471 while its text says 211,471",
    "bog-umv-area-intervened-2025": "a press item that does not define what 'intervened' covers",
    "bog-umv-petitions-2025-26": "a rounded figure for a period the press item does not date",
}
CLASS_INDEX = {"good": 0, "poor": 3, "failed": 6}


def es(s):
    """15.138,6 -> 15138.6; 4034,7 -> 4034.7."""
    return float(s.replace(".", "").replace(",", "."))


def row(texts, source, label):
    """The first -raw line that is a seven-class table row for `label`: (km list, total)."""
    for ln in texts.lines(source):
        parts = ln.split()
        if ln.startswith(label + " ") and len(parts) - len(label.split()) == 15:
            cells = parts[len(label.split()):]
            km = [es(cells[i]) for i in range(0, 14, 2)]
            return km, es(cells[14])
    raise ValueError(f"no row for {label}")


def derive(t, cid):
    I = "idu-malla-vial-infografia-2025-i"
    m = re.fullmatch(r"bog-idu-(network|arterial|local)-(good|poor|failed|poor-or-worse)-2025-i", cid)
    if m:
        label = {"network": "Total General", "arterial": "Arterial", "local": "Local"}[m.group(1)]
        km, tot = row(t, I, label)
        if abs(sum(km) - tot) > 0.6:
            return None, f"classes sum to {sum(km)}, row total {tot}"
        part = sum(km[3:]) if m.group(2) == "poor-or-worse" else km[CLASS_INDEX[m.group(2)]]
        return round(100 * part / tot, 1), f"the '{label}' row of the -raw text, share recomputed from km-carril"
    B = "idu-boletin-malla-vial"
    m = re.fullmatch(r"bog-idu-network-(good|failed|poor-or-worse)-2021-i", cid)
    if m:
        cells = [float(x) for x in t.line_with(B, "TOTAL GENERAL ").split()[2:]]
        km = cells[:7]
        stated = re.search(r"se tienen ([\d.]+,\d+) km-carril de la malla urbana y rural", t.joined(B))
        if not stated or abs(sum(km) - es(stated.group(1))) > 0.05:
            return None, "the seven classes do not add to the rated extent in the bulletin's text"
        part = sum(km[3:]) if m.group(1) == "poor-or-worse" else km[CLASS_INDEX[m.group(1)]]
        return round(100 * part / sum(km), 1), "Tabla 2's total line in the -raw text, checked against the text's rated extent"
    U = "umv-huecos-tapados-2024-2026"
    m = re.fullmatch(r"bog-umv-potholes-filled-(\d{4})", cid)
    if m:
        hit = re.search(m.group(1) + r": ([\d.]+) huecos atendidos", t.joined(U))
        return (int(hit.group(1).replace(".", "")) if hit else None), "the yearly list in the news item, html.parser text"
    if cid == "bog-umv-area-intervened-2025":
        hit = re.search(r"se intervinieron ([\d.]+) m² de malla vial", t.joined("umv-cuadras-sin-huecos-2025"))
        return (int(hit.group(1).replace(".", "")) if hit else None), "the 30 November sentence, html.parser text"
    if cid == "bog-umv-petitions-2025-26":
        hit = re.search(r"recibió cerca de (\d+) mil peticiones", t.joined("umv-balance-huecos-tapados-113-mil"))
        return (int(hit.group(1)) * 1000 if hit else None), "the petitions sentence, html.parser text"
    if cid == "bog-sin-huecos-target-2017":
        hit = re.search(r"meta de reparar (\d+) mil huecos al finalizar el 2017, meta que se cumplió",
                        t.joined("contraloria-auditoria-92-idu-2018"))
        return (int(hit.group(1)) * 1000 if hit else None), "section 2 of the audit, -raw text"
    return "PENDING", "no derivation defined"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

#!/usr/bin/env python3
"""Assess behavior for Mexico City: re-derive every claim from its archive by a second path.

Extract read the four press articles through a regex-stripped text with whitespace collapsed. This
script reads them through html.parser, one text node per line, and finds each figure on the line or
in the joined text where it is printed, with simpler patterns and its own reading of Spanish numbers
('257 mil 214', 'mil millones').

Every claim reaches us through the press quoting the city government, and no primary government
document was archived, so every claim that re-derives is kept provisional.

Usage: python3 -I scripts/assess_mexico_city.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "mexico-city"
JAN = "expansion-inegi-baches-2025"
JUL = "expansion-bacheton-94pct-2025"
SEP = "expansion-cuarta-estrategia-2025"
APR = "xataka-repavimentacion-gasto"
PRESS = "a figure reported by the press from government statements, with no primary government document archived"
IDS = ["mx-bacheton-goal-2024", "mx-bacheton-attended-jan-2025", "mx-potholes-attended-2024-2025",
       "mx-pothole-area-2024-2025", "mx-mega-bacheton-goal-2025", "mx-mega-bacheton-progress-may-2025",
       "mx-night-bacheo-goal-2025", "mx-repaving-goal-2025-2026", "mx-mega-bacheton-attended-june-2025",
       "mx-mega-bacheton-planned-2025", "mx-mega-bacheton-progress-june-2025", "mx-mega-bacheton-roads-2025", "mx-cualli-ohtli-area-renewed-2026",
       "mx-cualli-ohtli-goal-area", "mx-cualli-ohtli-km-2026", "mx-cualli-ohtli-night-shifts-2026"]
JUDGMENT = {cid: PRESS for cid in IDS}
JUDGMENT["mx-bacheton-attended-jan-2025"] = PRESS + ", and the article misprints the year as 2024"
JUDGMENT["mx-mega-bacheton-goal-2025"] = PRESS + ", and the July 2025 article gives a different goal (186,432)"
JUDGMENT["mx-mega-bacheton-planned-2025"] = PRESS + ", and the September 2025 article gives a different goal (183,000)"


def n(s):
    """Read a Spanish count: '170,000', '257 mil 214', '183 mil', 'mil'."""
    s = s.strip()
    m = re.fullmatch(r"(\d+)? ?mil ?(\d+)?", s)
    if m:
        return int(m.group(1) or 1) * 1000 + int(m.group(2) or 0)
    return float(s) if "." in s else int(s.replace(",", ""))


def find(t, sid, pattern, group=1):
    m = re.search(pattern, t.joined(sid))
    return m.group(group)


def derive(t, cid):
    if cid == "mx-bacheton-goal-2024":
        ln = t.line_with(JAN, "dio el banderazo de salida")
        return n(re.search(r"meta de atender ([\d,]+) baches", ln).group(1)), "html.parser line: meta de atender N baches"
    if cid == "mx-bacheton-attended-jan-2025":
        ln = t.line_with(JAN, "Hasta mediados de enero")
        return n(re.search(r"más de ([\d,]+) baches", ln).group(1)), "html.parser line: Hasta mediados de enero ... más de N baches"
    if cid == "mx-potholes-attended-2024-2025":
        return n(find(t, SEP, r"30 de agosto de 2025, se atendieron ([\d ]+mil[\d ]+) baches")), \
            "joined text: al 30 de agosto de 2025, se atendieron N baches"
    if cid == "mx-pothole-area-2024-2025":
        ln = t.line_with(SEP, "Los baches atendidos representaron")
        return n(re.search(r"más de ([\d.]+) millones de metros", ln).group(1)), "html.parser line: más de N millones de metros"
    if cid == "mx-mega-bacheton-goal-2025":
        ln = t.line_with(SEP, "con la meta de reparar")
        return n(re.search(r"reparar (\d+ mil) baches", ln).group(1)), "html.parser line: meta de reparar N mil baches"
    if cid == "mx-mega-bacheton-progress-may-2025":
        ln = t.line_with(SEP, "avance de apenas")
        return n(re.search(r"apenas (\d+)%", ln).group(1)), "html.parser line: avance de apenas N%"
    if cid == "mx-night-bacheo-goal-2025":
        return n(find(t, SEP, r"alcanzar ([\d,]+) kilómetros de bacheo")), "joined text: alcanzar N kilómetros de bacheo"
    if cid == "mx-repaving-goal-2025-2026":
        ln = t.line_with(SEP, "Dijo que entre 2025 y 2026")
        return n(re.search(r"repavimentarán (\d+) kilómetros", ln).group(1)), "html.parser line: se repavimentarán N kilómetros"
    if cid in ("mx-mega-bacheton-attended-june-2025", "mx-mega-bacheton-planned-2025"):
        ln = t.line_with(JUL, "al cierre de junio")
        m = re.search(r"más de ([\d,]+) baches de los ([\d,]+) planteados", ln)
        return n(m.group(1 if cid.endswith("june-2025") else 2)), "html.parser line: más de N baches de los M planteados"
    if cid == "mx-mega-bacheton-progress-june-2025":
        ln = t.line_with(JUL, "lo que representa un avance")
        return n(re.search(r"avance del (\d+)%", ln).group(1)), "html.parser line: lo que representa un avance del N%"
    if cid == "mx-mega-bacheton-roads-2025":
        ln = t.line_with(JUL, "fueron intervenidas")
        return n(re.search(r"intervenidas (\d+) vialidades", ln).group(1)), "html.parser line: intervenidas N vialidades"
    if cid == "mx-cualli-ohtli-area-renewed-2026":
        ln = t.line_with(APR, "ya renovó")
        return n(re.search(r"renovó ([\d.]+) millones", ln).group(1)), "html.parser line: ya renovó N millones de metros cuadrados"
    if cid == "mx-cualli-ohtli-goal-area":
        ln = t.line_with(APR, "La meta total contempla")
        return n(re.search(r"y ([\d.]+) millones de metros", ln).group(1)), "html.parser line: La meta total contempla ... y N millones"
    if cid == "mx-cualli-ohtli-km-2026":
        ln = t.line_with(APR, "Los trabajos ya alcanzaron")
        return n(re.search(r"alcanzaron (\d+) kilómetros", ln).group(1)), "html.parser line: ya alcanzaron N kilómetros"
    if cid == "mx-cualli-ohtli-night-shifts-2026":
        ln = t.line_with(APR, "jornadas nocturnas")
        m = re.search(r"suma (\d+ mil \d+) jornadas nocturnas, con (\d+) frentes de trabajo por noche durante (\d+) noches", ln)
        shifts = n(m.group(1))
        if int(m.group(2)) * int(m.group(3)) != shifts:
            return None, "fronts times nights does not equal the shifts"
        return shifts, "html.parser line: N jornadas nocturnas, checked as fronts times nights"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

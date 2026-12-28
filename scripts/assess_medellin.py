#!/usr/bin/env python3
"""Assess behavior for Medellín: re-derive every claim from its archive by a second path.

Extract read the plan follow-ups as flattened layout text, where each indicator's row is one run of
numbers. This script reads them as `pdftotext -raw` lines, where the row breaks into three pieces: the
four-year target on the line before the indicator's code, the baseline, the year's target and the two
percentages on the code's line, and the results (2024, 2025 and the latest) three lines after it. Each
value is taken from those pieces and checked against the row's own percentages (result over target),
so a misread column fails. Press items are read through html.parser lines with patterns unlike
Extract's.

Kept provisional: the road state score (the city's own index, which the follow-ups say rises as works
are recorded, with no stated field survey date), every press-room figure, the resident request count,
the registry of reported potholes and the 2020 share in fair or bad state.

Usage: python3 -I scripts/assess_medellin.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "medellin"
DIC25 = "medellin-plan-indicativo-sgto-2025-12"
OCT26 = "medellin-plan-indicativo-sgto-2026-10"
FORM = "medellin-plan-indicativo-formulacion"
SCORE = ("the city's own roughness-based score, which the follow-ups say is updated as works are recorded; "
         "no field survey date is given")
PRESS = "a city press item, not a plan follow-up or audit"
JUDGMENT = {
    "med-road-state-score-2023": SCORE, "med-road-state-score-2024": SCORE,
    "med-road-state-score-2025": SCORE, "med-road-state-score-oct-2026": SCORE,
    "med-potholes-admin-to-oct-2026": PRESS + ", and a rounded lower bound",
    "med-potholes-admin-to-sep-2025": PRESS + ", a lower bound with no stated start date",
    "med-potholes-2024-to-jul": PRESS + ", a partial-year lower bound",
    "med-potholes-2020-2022": PRESS, "med-potholes-2020": PRESS,
    "med-reportesmed-requests-2020-2022": PRESS + ", rounded, and the city says many reports are duplicates",
    "med-pothole-registry-feb-2021": PRESS + "; a registry of reports, quoted without a date of record",
    "med-fair-or-bad-share-2020": PRESS + ", with no index, survey date or method",
}


def es(s):
    s = s.replace(".", "").replace(",", ".")
    return int(s) if s.isdigit() else float(s)


def pieces(t, sid, code):
    ls = t.lines(sid)
    i = next(k for k, ln in enumerate(ls) if ln.startswith(code + " "))
    row = ls[i].split()
    target4 = es(ls[i - 1])
    lb, year_target = es(row[-4]), es(row[-3])
    pct_year, pct_four = es(row[-2].rstrip("%")), es(row[-1].rstrip("%"))
    results = [es(x) for x in ls[i + 3].split()]
    latest = results[-1]
    if abs(100 * latest / year_target - pct_year) > 0.1 or abs(100 * latest / target4 - pct_four) > 0.1:
        raise ValueError(f"{code} in {sid}: percentages do not reproduce from {results}")
    return dict(target4=target4, lb=lb, year_target=year_target, results=results)


def html_count(t, sid, pattern):
    m = re.search(pattern, t.joined(sid))
    return es(m.group(1)) if m else None


def derive(t, cid):
    if cid.startswith("med-road-state-score"):
        d = pieces(t, DIC25, "4.1.3")
        o = pieces(t, OCT26, "4.1.3")
        if d["results"][:2] != o["results"][:2] or d["lb"] != o["lb"]:
            return None, "follow-ups disagree on 4.1.3"
        if cid == "med-road-state-score-2023":
            return d["lb"], "raw lines: baseline on the 4.1.3 code line, same in both follow-ups"
        if cid == "med-road-state-score-2024":
            return d["results"][0], "raw lines: first result three lines below 4.1.3, same in both follow-ups"
        if cid == "med-road-state-score-2025":
            return d["results"][1], "raw lines: second result, which over the 2025 target gives the printed 99,5%"
        if cid == "med-road-state-score-oct-2026":
            if not any("valor de 7,74 en una escala de 0 a 10".replace("7,74", str(o["results"][-1]).replace(".", ","))
                       in ln for ln in t.lines(OCT26)):
                return None, "the observation's 0 to 10 value differs"
            return o["results"][-1], "raw lines: last result in the October 2026 follow-up, repeated in its observation"
        if cid == "med-road-state-score-target-2027":
            f = t.line_with(FORM, "4.1.3 Estado de la malla vial").split()
            if es(f[-1]) != d["target4"]:
                return None, "formulation's 2027 target differs from the follow-ups' four-year target"
            return es(f[-1]), "raw lines: last column of the formulation row, equal to the line above 4.1.3 in the follow-ups"
    for code, stem in (("4.1.1.2", "med-urban-road-maintained"), ("4.1.1.3", "med-rural-road-intervened")):
        if cid.startswith(stem):
            d = pieces(t, DIC25, code)
            if cid.endswith("-2024"):
                return d["results"][0], f"raw lines: first result below {code}"
            if cid.endswith("-2025"):
                v = round(d["results"][1] - d["results"][0], 2)
                return v, f"raw lines: running totals {d['results'][1]} less {d['results'][0]}"
            o = pieces(t, OCT26, code)
            return o["results"][-1], f"raw lines: last result below {code} in October 2026, {o['results'][-1]} of {o['target4']}"
    pats = {
        "med-potholes-admin-to-oct-2026": ("medellin-23000-huecos", r"ya suman m\S+ de (\S+) baches"),
        "med-potholes-admin-to-sep-2025": ("medellin-14970-huecos-30km", r"tapado m\S+ de (\S+) huecos"),
        "med-potholes-2024-to-jul": ("medellin-2180-huecos-2024", r"intervenido m\S+ de (\S+) huecos en 2024"),
        "med-potholes-2020-2022": ("medellin-20000-huecos-tres-anos", r"reportes y (\S+) huecos intervenidos"),
        "med-reportesmed-requests-2020-2022": ("medellin-20000-huecos-tres-anos", r"Tenemos (\S+) reportes"),
        "med-fair-or-bad-share-2020": ("medellin-inversion-2021-98422", r"el (\d+) % del total de la malla vial"),
        "med-potholes-2020": ("medellin-inversion-2021-98422", r"intervenir (\S+) huecos y recuperar"),
        "med-pothole-registry-feb-2021": ("medellin-inversion-2021-98422", r"el reporte de (\S+) huecos\."),
    }
    if cid in pats:
        sid, pat = pats[cid]
        return html_count(t, sid, pat), f"html.parser text /{pat}/"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

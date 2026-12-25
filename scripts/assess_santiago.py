#!/usr/bin/env python3
"""Assess behavior for Santiago: re-derive every claim from its archive by a second path.

Extract read the pages as flattened text with regular expressions and the manual with pdftotext's
layout and reading-order modes. This script reads the pages through html.parser, line by line, and the
manual as `pdftotext -raw` lines, and takes each figure from a different sentence where the source
repeats it: the Chao Baches area and comunas from the body rather than the summary bullets, the
comunas by counting the five numbered intervention zones, and the 2018 repair cap from the lead.

Kept provisional: the 2018 repair cap is the ministry's account of a law whose text was not fetched;
the 2017 sanctions are the ministry's account of a Comptroller ruling that was not fetched; the SIEDU
figure is a newspaper's report, archived only in part, of a national indicator.

Usage: python3 -I scripts/assess_santiago.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "santiago"
CB = "scl-chao-baches"
LEY = "scl-minvu-ley-2018"
MAN = "scl-serviu-manual-2018"
VLEX = "scl-vlex-comunas"
WORDS = {"dos": 2, "cinco": 5, "ocho": 8}
JUDGMENT = {
    "scl-municipal-emergency-repair-cap": "the ministry's account of the 2018 amendment; the law's own text was not fetched",
    "scl-contraloria-sanctioned-municipalities-2017": "the ministry's account of a Comptroller ruling that was not fetched",
    "scl-siedu-comunas-over-65pc-good": ("a newspaper's report, archived only in its free opening, of a national "
                                         "indicator whose survey year and method are not given"),
}


def es_int(s):
    return int(s.replace(".", ""))


def derive(t, cid):
    if cid.startswith("scl-chao-baches"):
        body = t.line_with(CB, "encabezaron hoy el lanzamiento")
        if cid == "scl-chao-baches-area-target":
            m = re.search(r"para intervenir ([\d.]+) m²", body)
            return es_int(m.group(1)), f"html.parser line of the body: para intervenir {m.group(1)} m²"
        if cid == "scl-chao-baches-comunas":
            zones = [ln for ln in t.lines(CB) if re.match(r"[1-9] -[A-ZÁÉÍÓÚ]", ln)]
            names = {ln.split("-", 1)[1].split(":")[0] for ln in zones}
            if not all(n in body for n in names):
                return None, f"zone list {sorted(names)} does not match the body"
            return len(names), f"counted the numbered intervention zones, one per comuna: {', '.join(sorted(names))}"
        if cid == "scl-chao-baches-duration":
            m = re.search(r"plazo de ejecución de (\w+) meses de no mediar retrasos", body)
            return WORDS[m.group(1)], f"html.parser line of the body: plazo de ejecución de {m.group(1)} meses"
    if cid == "scl-municipal-emergency-repair-cap":
        lead = t.line_with(LEY, "facilitará la tarea a municipios")
        m = re.search(r"son de hasta (\d+) m2", lead)
        return int(m.group(1)), "html.parser line of the lead: eventos que son de hasta N m2"
    if cid == "scl-contraloria-sanctioned-municipalities-2017":
        ln = t.line_with(LEY, "Contraloría General de la República")
        m = re.search(r"enero de 2017 .*? a (\d+) municipios", ln)
        return int(m.group(1)), "html.parser line naming the Contraloría and January 2017"
    if cid == "scl-serviu-mechanized-patch-period":
        j = t.joined(MAN)
        i = j.index("Bacheo mecanizado Se refiere")
        m = re.search(r"plazo de (\d+) horas desde el momento", j[i:i + 1500])
        return int(m.group(1)), "pdftotext -raw text of section 12.2.1, under bacheo mecanizado"
    if cid == "scl-serviu-laser-profilometer-length":
        ln = t.line_after(MAN, "1.7.4.3 Rugosidad de los pavimentos mediante perfilometro laser")
        m = re.fullmatch(r"Este equipo podrá ser usado solo para las obras que tengan una longitud superior a (\d+)m\.", ln)
        return int(m.group(1)), "pdftotext -raw line after the section 1.7.4.3 heading (laser profilometer)"
    if cid == "scl-siedu-comunas-over-65pc-good":
        title = t.line_with(VLEX, "comunas cuentan con más del")
        m = re.match(r"Solo (\w+) comunas cuentan con más del 65% del pavimento en buen estado", title)
        if "117 comunas analizadas" not in t.joined(VLEX):
            return None, "117 comunas analysed not found"
        return WORDS[m.group(1)], f"html.parser title line: {title[:80]}"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

#!/usr/bin/env python3
"""Assess behavior for Montreal: re-derive every claim from its archive by a second path.

Extract read the pages with extract_common's regex text and anchored regular expressions. This
script reads them through html.parser, finds the line holding each figure by a short needle, and
parses the French numbers there; the survey campaigns are recounted from the html.parser line that
lists them, by splitting on semicolons rather than matching each entry.

Usage: python3 -I scripts/assess_montreal.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "montreal"
JUDGMENT = {
    "mtl-potholes-repaired-arterial-yearly": "a range stated by the city with no year attached; the value is its low end",
    "mtl-pavement-survey-campaigns-2010-2024": "the page lists the campaigns of recent years and may omit earlier ones",
    "mtl-311-requests-created-yearly-all-types": "an undated average covering every 311 request type",
}


def frnum(s):
    s = "".join(s.split()).replace(",", ".")
    return int(s) if s.isdigit() else float(s)


def derive(t, cid):
    if cid == "mtl-potholes-repaired-arterial-yearly":
        ln = t.line_with("mtl-road-maintenance", "nids-de-poule uniquement sur le réseau artériel")
        m = re.search(r"entre ([\d\s]+?) et ([\d\s]+?) nids-de-poule", ln)
        return frnum(m.group(1)), f"html.parser line: entre {m.group(1)} et {m.group(2)}, low end"
    if cid == "mtl-crack-seal-width-threshold":
        ln = t.line_with("mtl-road-maintenance", "Les petites fissures")
        return frnum(re.search(r"inférieure à ([\d,]+) centimètre", ln).group(1)), "html.parser line: inférieure à N centimètre"
    if cid == "mtl-pavement-survey-campaigns-2010-2024":
        j = t.joined("mtl-pavement-condition-indicators")
        if "Ville de Montréal" not in j:
            return None, "page no longer names Montreal"
        listing = j.split("suivantes ont été réalisées :", 1)[1].split("Données et ressources", 1)[0]
        entries = [e.strip(" .") for e in listing.split(";") if e.strip(" .")]
        if not all(re.fullmatch(r"\d{4} - Réseau .+", e) for e in entries):
            return None, f"unexpected entries {entries!r}"
        return len(entries), "html.parser text: campaign list split on semicolons"
    if cid == "mtl-311-requests-created-yearly-all-types":
        ln = t.line_with("mtl-311-dataset", "moyenne annuelle d'un million d'appels")
        return frnum(re.search(r"appels, ([\d\s]+?) demandes sont créées", ln).group(1)), "html.parser line"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

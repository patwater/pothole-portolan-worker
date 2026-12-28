#!/usr/bin/env python3
"""Assess behavior for Lima: re-derive every claim from its archive by a second path.

Extract matched the Andina report as flattened regex text. This script reads it through html.parser
lines and takes the number of interventions from the line that names the contract amount, by splitting
on words rather than matching the sentence. The claim stays provisional: it is a news agency's account
of the audit, not the audit report itself.

Usage: python3 -I scripts/assess_lima.py [--root DIR] [--dry-run]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "lima"
ANDINA = "lima-andina-emape-contraloria"
JUDGMENT = {"lima-emape-2018-pavement-interventions":
            "a news agency's report of the Contraloría audit, not the audit report itself"}


def derive(t, cid):
    if cid == "lima-emape-2018-pavement-interventions":
        ln = t.line_with(ANDINA, "monto contractual")
        words = ln.split()
        i = words.index("intervenciones")
        if words[i - 2:i - 1] != ["en"] or not words[i - 1].isdigit():
            return None, f"words before 'intervenciones' not as expected: {words[i - 3:i + 1]}"
        return int(words[i - 1]), "html.parser line with the contract amount; the word before 'intervenciones'"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

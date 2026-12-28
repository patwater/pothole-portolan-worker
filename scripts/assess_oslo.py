#!/usr/bin/env python3
"""Assess behavior for Oslo: re-derive every claim from its archive by a second path.

Extract read both pages as flattened text and matched whole sentences. This script reads them through
the HTML parser via assess_common: the patching practice is the line after the heading "Hva gjør vi med
hull i asfalten?", and the contract areas are counted from the list after "kontraktsområder:" in the
audit page's background paragraph. The patching practice is the agency's own statement on its own page and is
supported; the contract areas come from a 2019 audit and stay provisional.

Usage: python3 -I scripts/assess_oslo.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "oslo"
ASFALT = "oslo-asfaltering"
WINTER = "oslo-krev-2019-10-vinterdrift"
JUDGMENT = {
    "oslo-road-maintenance-contract-areas": "stated in a 2019 audit; the contracts may have changed since",
}


def derive(t, cid):
    if cid == "oslo-pothole-patching-practice":
        nxt = t.line_after(ASFALT, "Hva gjør vi med hull i asfalten?")
        ok = nxt.startswith("Hull i asfaltdekket lappes fortløpende hvis forholdene gjør det mulig")
        return ("continuously, when conditions allow" if ok else None), f"parsed page: line after the heading is '{nxt}'"
    if cid == "oslo-road-maintenance-contract-areas":
        ln = t.line_with(WINTER, "kontraktsområder:")
        lst = re.search(r"kontraktsområder: ([^.]+)\.", ln).group(1)
        areas = [x.strip() for x in re.split(r",| og ", lst) if x.strip()]
        word = re.search(r"konkurranseutsatt i (\w+) kontraktsområder", ln).group(1)
        n = {"fire": 4}.get(word)
        return (len(areas) if n == len(areas) else None), f"parsed page: areas listed {areas}, number in words '{word}'"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

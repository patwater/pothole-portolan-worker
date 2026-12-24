#!/usr/bin/env python3
"""Assess behavior for Amsterdam: re-derive every claim from its archive by a second path.

Extract matched regexes on regex-stripped HTML. This script reads both archives through
html.parser, one text node per line: the catalog's dataset count is checked against the data owner
facet (two separate nodes), and the article's figures are read from the paragraph nodes that hold
them, with the Dutch number words mapped by hand.

Usage: python3 -I scripts/assess_amsterdam.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "amsterdam"
C = "ams-catalog"
N = "ams-bb-herstelopgave"
SECONDHAND = "journalism reporting a commission's figures about structures, not pavement; the report itself is not archived"
JUDGMENT = {
    "ams-traffic-bridges-2019": SECONDHAND,
    "ams-quay-walls-km-2019": SECONDHAND,
    "ams-bridge-inspection-pledge-years-2019": SECONDHAND + "; a pledge, not a result",
}
WORDS = {"acht": 8, "elf": 11}


def derive(t, cid):
    if cid == "ams-catalog-datasets-2026":
        ls = t.lines(C)
        if "De open data catalogus van de gemeente Amsterdam." not in ls:
            return None, "catalog no longer describes itself as Amsterdam's"
        n = int(re.fullmatch(r"(\d+) datasets", next(ln for ln in ls if ln.endswith(" datasets"))).group(1))
        i = ls.index("Data eigenaar (1)")
        if ls[i + 1:i + 3] != ["Gemeente Amsterdam", f"({n})"]:
            return None, "data owner facet does not repeat the dataset count"
        return n, "html.parser nodes: 'N datasets' matched by the data owner facet"
    p = t.joined(N)
    if "8 februari 2019" not in t.lines(N) or "Amsterdam staat voor een enorme" not in p:
        return None, "article date or subject changed"
    if cid == "ams-traffic-bridges-2019":
        return int(re.search(r"Van de (\d+) verkeersbruggen", p).group(1)), "paragraph node: van de N verkeersbruggen"
    if cid == "ams-quay-walls-km-2019":
        return int(re.search(r"de (\d+) km aan kademuren", p).group(1)), "paragraph node: de N km aan kademuren"
    if cid == "ams-bridge-inspection-pledge-years-2019":
        return WORDS.get(re.search(r"alle bruggen de komende (\w+) jaar", p).group(1)), "paragraph node: de komende W jaar"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

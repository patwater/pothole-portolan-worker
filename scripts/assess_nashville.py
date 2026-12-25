#!/usr/bin/env python3
"""Assess behavior for Nashville: re-derive every claim from its archive by a second path.

Extract read each page as flattened text with regular expressions over whole sentences. This script reads
each page through the HTML parser, takes the one line that holds the figure, and reads the number as the
word next to a fixed neighbour (for example the word before "centerline"), stripping commas, plus signs and
"million" by hand. The NewsChannel 5 date is re-read from the archived bytes' published-time meta tag rather
than the JSON-LD field Extract used.

Kept provisional: the two figures given only as the mayor's words, and the news report's count.

Usage: python3 -I scripts/assess_nashville.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "nashville"
PAVING = "nash-road-paving"
HUB7 = "nash-hub-7-years"
HUB8 = "nash-hub-8-years"
NDOT = "nash-ndot-potholes"
NC5 = "nash-nc5-25000-potholes"
MAYOR = "the figure is the mayor's own words quoted in a release, with no dataset or method behind it"
JUDGMENT = {
    "nash-pothole-fill-time-usual": MAYOR + "; 'usually' gives no share or distribution",
    "nash-potholes-filled-2024": MAYOR,
    "nash-potholes-filled-2024-to-august": "a news report of the mayor's figure, not a city publication",
}


def word_before(line, after):
    w = line.split()
    return w[w.index(after) - 1]


def word_after(line, before):
    w = line.split()
    return w[w.index(before) + 1]


def n(tok):
    return int(tok.strip(".,+").replace(",", ""))


def derive(t, cid):
    if cid == "nash-ndot-centerline-miles":
        line = t.line_with(PAVING, "centerline miles of roadway")
        return n(word_before(line, "centerline")), "word before 'centerline' in the parsed paving page"
    if cid == "nash-oci-network-reevaluated-yearly":
        line = t.line_with(PAVING, "of the roadway network is re-evaluated each year")
        if "Overall Condition Index (OCI)" not in t.joined(PAVING):
            return None, "OCI not named"
        frac = word_before(line, "of")
        return {"one-half": 50}.get(frac), f"word before 'of the roadway network' is {frac!r}"
    if cid == "nash-milled-street-max-days":
        line = t.line_with(PAVING, "should not remain milled for more than")
        return n(word_before(line, "days.")), "word before 'days.' in the milling answer"
    if cid == "nash-hub-pothole-requests-2017-2024":
        ls = t.lines(HUB7)
        i = ls.index("Seven Years of hubNashville by the numbers")
        line = next(x for x in ls[i:] if x.endswith("pothole requests"))
        return n(line.split()[0]), f"list line '{line}' after the 'by the numbers' heading"
    if cid == "nash-hub-all-requests-2017-2024":
        line = t.line_with(HUB7, "In total, people have submitted more than")
        line = line[line.index("In total,"):]
        tok = word_after(line, "than")
        if word_after(line, tok) != "million":
            return None, "unit after the total is not 'million'"
        whole, frac = tok.split(".")
        return int(whole) * 1_000_000 + int(frac) * 100_000, f"'{tok} million' in the release text"
    if cid == "nash-hub-all-requests-2017-2025":
        line = t.line_with(HUB8, "requests received since hub implementation")
        if not t.line_with(HUB8, "October 3, 2025"):
            return None, "release date missing"
        return n(line.split()[0]), f"list line '{line}'"
    if cid == "nash-pothole-repair-crews-2025":
        line = t.line_with(NDOT, "repair crews are working")
        return n(word_before(line, "repair")), "word before 'repair crews' in the March 5, 2025 release"
    if cid == "nash-potholes-repaired-2025-to-march":
        line = t.line_with(NDOT, "crews have repaired over")
        return n(word_after(line, "over")), "word after 'repaired over' in the March 5, 2025 release"
    if cid == "nash-pothole-fill-time-usual":
        line = t.line_with(NDOT, "usually filled that within")
        return n(word_before(line, "hours")), "word before 'hours' in the mayor's quoted statement"
    if cid == "nash-potholes-filled-2024":
        line = t.line_with(NDOT, "last year, we filled more than")
        w = line[line.index("last year,"):].split()
        i = w.index("filled")
        if w[i + 1:i + 3] != ["more", "than"]:
            return None, "phrase not 'filled more than'"
        return n(w[i + 3]), "word after 'last year, we filled more than' in the mayor's statement"
    if cid == "nash-potholes-filled-2024-to-august":
        raw = (t.root / t.sources[NC5]["archive"]).read_bytes()
        m = re.search(rb'article:published_time" content="(\d{4}-\d\d-\d\d)', raw)
        if not m or m.group(1) != b"2024-08-19":
            return None, "published_time meta tag missing or not 2024-08-19"
        line = t.line_with(NC5, "potholes have been filled on Metro roads")
        return n(word_after(line, "than")), "word after 'more than' in the report's first paragraph; published 2024-08-19 per its meta tag"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

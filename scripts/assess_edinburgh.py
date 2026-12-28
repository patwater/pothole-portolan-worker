#!/usr/bin/env python3
"""Assess behavior for Edinburgh: re-derive every claim from its archive by a second path.

Extract read the council's pages as regex-stripped, flattened text and the PDFs with `pdftotext -layout`.
This script reads the pages through html.parser, where each risk category on the report page is a pair of
lines ('Category 1', then its description), and the PDFs as `pdftotext -raw` lines. The 2016 audit's
national share for all council roads is taken here from its key messages, a different passage from the
one Extract read, and the area treated is taken by splitting the release's line on 'm2'.

The council's own inspection and Category 1 and 2 timescales are supported: they re-derive and the page says
plainly what they are. The rest stay provisional: the Category 3 timescale is 'up to' in busy periods, the area treated is from a news
release that does not define its period, the survey coverage is a national design described in 2016, and
the condition shares are for Scotland, not Edinburgh.

Usage: python3 -I scripts/assess_edinburgh.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "edinburgh"
NEWS = "edinburgh-investing-millions-news"
PAGE = "edinburgh-report-road-problem"
AUD = "edinburgh-audit-scotland-roads-2016"
WORDS = {"five": 5}

TARGET = "a stated timescale on the council's page, not a measured repair time"
# The inspection, Category 1 and Category 2 timescales are the council's own words on its own page and
# say plainly what they are (stated timescales), so they may be supported.
AREA = "from a news release that calls the period 'last year' and does not name the treatments"
NATIONAL = "a Scotland-wide figure from 2016, not Edinburgh's"
JUDGMENT = {
    "edi-carriageway-area-treated-2024-25": AREA,
    "edi-footway-area-treated-2024-25": AREA,
    "edi-category-3-repair-working-days": TARGET + "; 'up to', during busy periods",
    "edi-srmcs-unclassified-share-surveyed": "the national survey design as described in 2016; Edinburgh's coverage not stated",
    "edi-scotland-unclassified-acceptable-2014-15": NATIONAL,
    "edi-scotland-council-roads-acceptable-2014-15": NATIONAL + "; an approximate figure for a four-year span",
}


def category(t, n):
    ls = t.lines(PAGE)
    desc = ls[ls.index(f"Category {n}") + 1]
    m = re.search(r"within (\w+) (hours|working days)|up to (\d+) working days", desc)
    w = m.group(1) or m.group(3)
    return (WORDS[w] if w in WORDS else int(w)), desc


def derive(t, cid):
    if cid in ("edi-carriageway-area-treated-2024-25", "edi-footway-area-treated-2024-25"):
        ln = t.line_with(NEWS, "m2 of carriageways")
        pieces = ln.split("m2")
        cw = int(pieces[0].split()[-1].replace(",", ""))
        fw = int(pieces[1].split()[-1].replace(",", ""))
        if not ("of carriageways" in pieces[1] and "of footways" in pieces[2]):
            return None, "line does not pair the areas with carriageways and footways"
        return (cw if "carriageway" in cid else fw), f"html.parser line split on 'm2': carriageways {cw:,}, footways {fw:,}"
    if cid == "edi-inspection-target-working-days":
        ln = t.line_with(PAGE, "an inspector will visit")
        w = ln.split("within ")[1].split()[0]
        return WORDS.get(w), f"html.parser line, word after 'within' ({w})"
    if cid.startswith("edi-category-"):
        n = int(cid.split("-")[2])
        v, desc = category(t, n)
        return v, f"line after 'Category {n}': '{desc[:60]}'"
    if cid == "edi-srmcs-unclassified-share-surveyed":
        j = t.joined(AUD)
        m = re.search(r"• (\d+) per cent of unclassified roads are surveyed", j)
        return (int(m.group(1)) if m else None), "raw lines joined, bullet on unclassified roads in paragraph 15"
    if cid == "edi-scotland-unclassified-acceptable-2014-15":
        j = t.joined(AUD)
        s = j[j.index("The condition of unclassified roads declined"):][:200]
        pcts = [int(x) for x in re.findall(r"(\d+) per cent", s)]
        return pcts[1], f"raw lines joined, paragraph 21, second share of {pcts}"
    if cid == "edi-scotland-council-roads-acceptable-2014-15":
        j = t.joined(AUD)
        s = j[j.index("Independent survey results indicate that the condition of council"):][:200]
        if "2011/12 to 2014/15" not in s:
            return None, "key message does not cover 2011/12 to 2014/15"
        return int(re.search(r"around (\d+) per cent", s).group(1)), "raw lines joined, key message 2 (not paragraph 22)"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

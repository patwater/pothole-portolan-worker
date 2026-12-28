#!/usr/bin/env python3
"""Assess behavior for Atlanta: re-derive every claim from its archive by a second path.

Extract read the archives as flattened text with regular expressions. This script reads the PDFs as
`pdftotext -raw` lines and the HTML pages through the HTML parser, and finds each figure in the line that
carries it. Where the source states a figure twice, the second statement is used: the audit's count of streets
lacking approval is read from its words (fifty-six out of eighty-four) rather than its digits.

Only the department's own count of potholes repaired in 2021 is supported; its caveat keeps the word nearly.
The rest stay provisional: the asset management appendix is undated in its text and its survey is about a
decade old; the audit is read in a copy posted by a news site; the downtown figure is a press report of an
announcement.

Usage: python3 -I scripts/assess_atlanta.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "atlanta"
AM = "atl-atldot-asset-management"
POT = "atl-potholes"
AUD = "atl-renew-resurfacing-audit-2017"
WSB = "atl-wsb-downtown-potholes"

UNDATED = "the asset management appendix is undated in its text (its file metadata names January 2018)"
JUDGMENT = {
    "atl-pavement-poor-share-2016": UNDATED + ", the share is approximate, the category thresholds are not given "
                                    "and the survey year comes from a figure title",
    "atl-rescan-share-recommended": UNDATED + ", and it is a recommendation the sources do not show was carried out",
    "atl-paving-investment-need": UNDATED + ", and it is an estimated need with no method given",
    "atl-renew-resurfacing-allocation": "read in a news site's copy of the audit, not the auditor's own; a lower bound",
    "atl-renew-streets-resurfaced-audited": "read in a news site's copy of the audit, not the auditor's own",
    "atl-renew-streets-missing-approval": "read in a news site's copy of the audit, not the auditor's own",
    "atl-downtown-pothole-reduction-2026": "a press report of a department announcement, with no city document "
                                           "giving the counts",
}
WORDS = {"fifty-six": 56, "eighty-four": 84}


def first(t, sid, pattern):
    for ln in t.lines(sid):
        m = re.search(pattern, ln)
        if m:
            return m, ln
    return None, None


def derive(t, cid):
    if cid == "atl-pavement-poor-share-2016":
        if not any(ln == "FIGURE 3: EXISTING PAVEMENT CONDITIONS (2016)" for ln in t.lines(AM)):
            return None, "condition map title not found"
        m, ln = first(t, AM, r"approximately (\d+) percent of existing pavement is in poor or very poor")
        return (int(m.group(1)), f"raw line '{ln[:70]}...'") if m else (None, "share line not found")
    if cid == "atl-rescan-share-recommended":
        m, ln = first(t, AM, r"re-scanning (\d+)% of the City's roads")
        return (int(m.group(1)), "raw line on re-scanning") if m else (None, "re-scan line not found")
    if cid == "atl-paving-investment-need":
        m = re.search(r"need to invest \$(\d+) million per year in maintenance", t.joined(AM))
        return (int(m.group(1)), "joined raw text, need to invest ... per year") if m else (None, "not found")
    if cid == "atl-potholes-repaired-2021":
        m, ln = first(t, POT, r"^In 2021, nearly ([\d,]+) potholes were repaired")
        return (int(m.group(1).replace(",", "")), "parsed page, line beginning 'In 2021'") if m else (None, "not found")
    if cid == "atl-renew-resurfacing-allocation":
        m, ln = first(t, AUD, r"allocated over \$(\d+) million for roadway resurfacing")
        return (int(m.group(1)), f"raw line '{ln}'") if m else (None, "not found")
    if cid == "atl-renew-streets-resurfaced-audited":
        m, _ = first(t, AUD, r"^The scope of this audit included (\d+) streets resurfaced")
        words = re.search(r"Fifty-six out of eighty-four streets \(67%\)", t.joined(AUD))
        if not (m and words and int(m.group(1)) == WORDS["eighty-four"]):
            return None, "scope line and spelled-out total disagree"
        return int(m.group(1)), "raw line on audit scope, matching the spelled-out total (eighty-four)"
    if cid == "atl-renew-streets-missing-approval":
        m = re.search(r"([A-Z][a-z]+-[a-z]+) out of ([a-z]+-[a-z]+) streets \((\d+)%\)", t.joined(AUD))
        if not m:
            return None, "spelled-out finding not found"
        n, d = WORDS[m.group(1).lower()], WORDS[m.group(2)]
        if round(100 * n / d) != int(m.group(3)):
            return None, "spelled-out count does not give the stated percentage"
        return n, f"spelled-out summary '{m.group(0)}', {n}/{d} = {m.group(3)}%"
    if cid == "atl-downtown-pothole-reduction-2026":
        m, _ = first(t, WSB, r"announced downtown now has (\d+)% fewer potholes than it did in 2024")
        return (int(m.group(1)), "parsed page, announcement sentence") if m else (None, "not found")
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

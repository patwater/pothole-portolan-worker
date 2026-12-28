#!/usr/bin/env python3
"""Assess behavior for Stockholm: re-derive every claim from its archive by a second path.

Extract read the audit office's annual reports as `pdftotext -layout` text collapsed to one line (and,
for the 2022 follow-up table, the reading-order text). This script reads them as `pdftotext -raw`
lines through assess_common, joined with spaces, and matches patterns written for that text: the
strategy year from the overall assessment, the seven recommendations counted from the bulleted list
in the 2021 report, the open recommendations counted from the 2022 table row, and the 2023 findings
and recommendations from the follow-up review. These are audit findings about management, and the
audit office is the city's own, so each finding that re-derives is supported, except the customer case
finding, which covers all of the office's work and dates from 2021.

Usage: python3 -I scripts/assess_stockholm.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "stockholm"
A21 = "sthlm-audit-trafiknamnden-2021"
A22 = "sthlm-audit-trafiknamnden-2022"
A23 = "sthlm-audit-trafiknamnden-2023"
JUDGMENT = {
    "sthlm-customer-case-handling-time-target-2021": "the finding covers all customer cases, not potholes, and is from 2021; "
                                                     "the office was introducing a new case system in 2023",
}


def derive(t, cid):
    if cid == "sthlm-maintenance-strategy-last-revised":
        m = re.search(r"underhållstrategin, är inte reviderad sedan år (\d{4})", t.joined(A21))
        return int(m.group(1)), "raw text of the overall assessment, 2021 report"
    if cid == "sthlm-customer-case-handling-time-target-2021":
        ok = "Det finns inga mål för handläggningstider för dessa ärenden" in t.joined(A21)
        return ("no target" if ok else None), "raw text of the customer case review, 2021 report"
    if cid == "sthlm-street-maintenance-recommendations-open-2022":
        j = t.joined(A22)
        i = j.index("Underhållsarbete avseende gator och broar", j.index("ÅR 2021"))
        k = j.index("hantering av synpunkter", i)
        n = j[i:k].count("Rekommendation kvarstår")
        rec21 = t.joined(A21)
        s = rec21.index("Revisionskontoret rekommenderar nämnden att:")
        e = rec21.index("Trafiknämndens hantering av kundärenden", s)
        bullets = len(re.findall(r"(?:^| )(?:Säkerställa att|Identifiera nyckeltal|Låta genomföra|Se till att|Ta fram)",
                                 rec21[s:e]))
        return (n if n == bullets else None), f"raw text: {n} 'Rekommendation kvarstår' in the 2022 row, {bullets} recommendations in 2021"
    j23 = t.joined(A23)
    if cid == "sthlm-annual-street-condition-assessment-2023":
        ok = re.search(r"däremot sker inte motsvarande årliga statusbe-? ?dömning av gator", j23)
        return ("not carried out" if ok else None), "raw text of the 2023 follow-up review"
    if cid == "sthlm-street-maintenance-followup-recommendations-2023":
        s = j23.index("Uppföljande granskning av underhåll avseende gator och")
        r = j23.index("Trafiknämnden rekommenderas att:", s)
        e = j23.index("Behörighet och attest", r)
        return len(re.findall(r"Säkerställa att", j23[r:e])), "raw text: recommendations after the 2023 follow-up review"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

#!/usr/bin/env python3
"""Assess behavior for Barcelona: re-derive every claim from its archive by a second path.

Extract read the service charter and the transparency resolution in pdftotext layout mode,
flattened, and the catalog record through regex-flattened HTML. This script reads `pdftotext -raw`
lines: the charter's pavement row prints as one line, and the 45-day achievement row is taken as the
`% assolit` line that follows the Level 1 objective line, in both places the charter prints it,
which must agree. The catalog record is read through html.parser, one node per file name.

Usage: python3 -I scripts/assess_barcelona.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "barcelona"
G = "bcn-gami-service-charter"
T = "bcn-transparency-pavement-incidents"
C = "bcn-iris-catalog"
YEARS = ["2018", "2019", "2020", "2021", "2022"]
JUDGMENT = {
    "bcn-pavement-judgment-files-to-review-2024": "the redacted print cuts off the sentence that introduces the files",
    "bcn-pavement-court-cases-in-progress-2024": "a count taken from a redacted print, at one date",
    "bcn-paving-level1-within-45-days-2020": "a pandemic year, which the charter says depressed its indicators",
    "bcn-pavement-renewed-repaired-sqm-2020": "a pandemic year, which the charter says depressed its indicators",
}


def es(s):
    s = s.replace("%", "").replace(".", "").replace(",", ".")
    x = float(s)
    return int(x) if x == int(x) else x


def derive(t, cid):
    if cid.startswith(("bcn-pavement-renewed", "bcn-paving-level1")):
        ls = t.lines(G)
        if not any("Barcelona" in ln for ln in ls):
            return None, "charter does not name Barcelona"
        if cid.startswith("bcn-pavement-renewed"):
            rows = [ln for ln in ls if ln.startswith("Metres quadrats de paviments renovats i reparats ")]
            if len(set(rows)) != 1:
                return None, f"pavement rows disagree: {rows}"
            vals = dict(zip(YEARS, (es(x) for x in rows[0].split()[-5:])))
            return vals[cid.rsplit("-", 1)[1]], "raw line of the pavement indicator, the same in both tables"
        if cid == "bcn-paving-level1-45-day-target":
            ln = next(x for x in ls if "pavimentació que milloren la seguretat de conductors i conductores (Nivell 1)" in x)
            return int(re.search(r"\(Nivell 1\): (\d+)%", ln).group(1)), "raw line of the service objectives"
        heads = [i for i, x in enumerate(ls) if x == "pavimentació que milloren la seguretat dels conductors (Nivell 1): 90%"]
        rows = []
        for i in heads:
            nxt = next(x for x in ls[i + 1:i + 4] if x.startswith("% assolit"))
            rows.append(nxt)
        if len(heads) != 2 or len(set(rows)) != 1:
            return None, f"Level 1 rows: {rows}"
        vals = dict(zip(YEARS, (es(x) for x in re.findall(r"[\d,]+%", rows[0]))))
        return vals[cid.rsplit("-", 1)[1]], "raw line after each Level 1 objective; both agree"
    if cid.startswith("bcn-pavement-court-cases") or cid.startswith("bcn-pavement-judgment"):
        j = t.joined(T)
        if "Barcelona" not in j or "2024_EXP_2931065" not in j:
            return None, "resolution does not name Barcelona and its file"
        if "court-cases" in cid:
            return int(re.search(r"hi consten un total de (\d+) expedients judicials actualment en tràmit", j).group(1)), \
                "raw lines, point VI"
        return int(re.search(r"cadascun dels (\d+) expedients", j).group(1)), "raw lines, point VII"
    if cid == "bcn-iris-yearly-files":
        ls = t.lines(C)
        if "Ayuntamiento de Barcelona" not in ls:
            return None, "publisher node not found"
        years = {m.group(1) for ln in ls for m in [re.fullmatch(r"(20\d\d)_(?:IRIS_)?Peticions_[Cc]iutadanes(?:_OpenData)?"
                                                                r"\.(?:csv|xml)", ln)] if m}
        return len(years), f"html.parser nodes naming yearly files ({min(years)} to {max(years)})"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

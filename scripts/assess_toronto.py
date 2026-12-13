#!/usr/bin/env python3
"""Assess behavior for Toronto: re-derive every claim from its archive by a second path.

Extract read the budget PDF in layout mode, where the service level table's columns are spread
across lines and a footnote marker sits between the target and projection. This script reads the
`pdftotext -raw` lines, where the four figures of the pothole row print as one line in column
order, and reads the potholes page through html.parser.

Usage: python3 -I scripts/assess_toronto.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "toronto"
B = "toronto-ts-budget-2025"
JUDGMENT = {
    "tor-roads-resurfaced-km-2024": "an approximate figure whose year is inferred from the list it sits in",
    "tor-major-roads-backlog-2034-projection": "a projection under the capital plan as proposed",
    "tor-local-roads-backlog-2034-projection": "a projection under the capital plan as proposed",
    "tor-potholes-made-safe-4-days-2024-projection": "a projection made for the budget, not a year-end actual",
    "tor-potholes-filled-2024": "the same document also gives almost 300,000 repairs for 2024",
    "tor-utility-cut-permits-per-year": "an approximate annual figure",
}


def pct(s):
    return int(s.rstrip("%"))


def derive(t, cid):
    j = t.joined(B)
    if cid in ("tor-major-roads-good-fair-2024", "tor-local-roads-good-fair-2024"):
        m = re.search(r"Roads in good/fair condition is (\d+)% and (\d+)%", j)
        return int(m.group(1 if "major" in cid else 2)), "raw line: Roads in good/fair condition is M% and L%"
    if cid.startswith("tor-pqi-poor-threshold-"):
        m = re.search(r"below a score of (\d+) for Major Roads and (\d+)", j)
        return int(m.group(1 if cid.endswith("major") else 2)), "raw line: below a score of M for Major Roads and L"
    if cid.startswith("tor-potholes-made-safe-4-days-"):
        ls = t.lines(B)
        i = ls.index("emergency service request1")
        figures = ls[i + 1].split()
        if len(figures) != 4 or not all(re.fullmatch(r"\d+%", f) for f in figures):
            return None, f"row after the measure is not four percentages: {ls[i + 1]!r}"
        a22, a23, target, proj = (pct(f) for f in figures)
        tail = ls[i + 3].split()
        if tail[-2:] != [f"{target}%", f"{target}%"]:
            return None, "2025 and 2026 targets differ from the 2024 target"
        got = {"2022": a22, "2023": a23, "2024-projection": proj, "target": target}[cid.rsplit("4-days-", 1)[1]]
        return got, "raw lines: 2022 actual, 2023 actual, 2024 target, 2024 projection, then 2025 and 2026 targets"
    if cid == "tor-potholes-filled-2024":
        return int(re.search(r"• Filled ([\d,]+) potholes in 2024", j).group(1).replace(",", "")), "raw line: Filled N potholes in 2024"
    if cid == "tor-roads-resurfaced-km-2024":
        return int(re.search(r"approximately (\d+) kilometres of local and major roads", j).group(1)), "raw line"
    if cid.startswith(("tor-major-roads-backlog", "tor-local-roads-backlog")):
        which = "Major" if "major" in cid else "Local"
        m = re.search(rf"The backlog for {which} Roads will increase from \$([\d.]+) (billion|million) at the end of 2024 to "
                      r"\$([\d.]+) billion", j)
        now = float(m.group(1)) * (1000 if m.group(2) == "billion" else 1)
        later = float(m.group(3)) * 1000
        got = later if cid.endswith("projection") else now
        return (int(round(got)) if abs(got - round(got)) < 1e-9 else got), "raw lines: backlog sentence, scaled to millions"
    if cid.startswith(("tor-major-road-rehab-plan", "tor-local-road-rehab-plan")):
        m = re.search(r"Of this, \$([\d.]+) million is planned for the Major Road Rehabilitation Program, and \$([\d.]+) million", j)
        return float(m.group(1 if "major" in cid else 2)), "raw lines: Of this, $M million ... and $L million"
    if cid == "tor-pothole-repair-standard-days":
        ln = t.line_with("toronto-potholes-page", "Crews will repair potholes within")
        word = re.search(r"within (\w+) days", ln).group(1)
        return {"four": 4}.get(word, None), f"html.parser text: within {word} days"
    if cid == "tor-utility-cut-permits-per-year":
        ln = t.line_with("toronto-ag-2025-256794", "utility cut permits")
        return int(re.search(r"approximately ([\d,]+) utility cut permits", ln).group(1).replace(",", "")), "raw line"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

#!/usr/bin/env python3
"""Assess behavior for Wellington: re-derive every claim from its archive by a second path.

Extract read the Figure.NZ data table as flattened regex text and checked it against the chart's embedded
data. This script reads the table through html.parser, where each row is three lines (year, item, value),
and takes the value from the line two below the year whose next line names operating expenditure. The
Auditor-General figures are read from `pdftotext -raw` lines by splitting words rather than matching the
sentence. All six stay provisional: the spending series is Stats NZ's compilation republished by Figure.NZ,
the decay rate is a round council estimate for all assets, and the renewals ratio is national.

Usage: python3 -I scripts/assess_wellington.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "wellington"
FIG = "wellington-figurenz-roading"
STATS = "Stats NZ's compilation as republished by Figure.NZ, not the council's own accounts"
JUDGMENT = {**{f"wlg-roading-opex-{y}": STATS for y in (2015, 2023, 2024, 2025)},
            "wlg-asset-decay-per-week-2014": "a round council estimate for all assets, quoted without a method",
            "wlg-nz-roading-renewals-ratio-2022-23": "a national figure for all councils, not Wellington's own"}


def derive(t, cid):
    if cid.startswith("wlg-roading-opex-"):
        y = cid.rsplit("-", 1)[1]
        ls = t.lines(FIG)
        i = next(k for k in range(len(ls) - 2) if ls[k] == y and ls[k + 1] == "Total operating expenditure")
        return int(ls[i + 2].replace(",", "")), f"html.parser table rows: value two lines below '{y}'"
    if cid == "wlg-asset-decay-per-week-2014":
        ln = t.line_with("wellington-oag-water-and-roads-2014", "assets are decaying at a rate of")
        w = ln.split()
        return int(w[w.index("million") - 1].lstrip("$")), "raw line: the word before 'million'"
    if cid == "wlg-nz-roading-renewals-ratio-2022-23":
        ls = t.lines("wellington-oag-insights-local-govt-2023")
        i = next(k for k, ln in enumerate(ls) if "Renewals in roading infrastructure peaked at" in ln)
        m = re.search(r"declined to (\d+)% in 2022/23", ls[i] + " " + ls[i + 1])
        return (int(m.group(1)) if m else None), "raw lines of paragraph 4.40"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

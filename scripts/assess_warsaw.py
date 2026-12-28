#!/usr/bin/env python3
"""Assess behavior for Warsaw: re-derive every claim from its archive by a second path.

Extract read the ZDM annual reports as `pdftotext -layout` text collapsed to one line, where the
infographics interleave with the text column, and matched each figure with a loose pattern, checking
the 2025 figures against the English edition. This script reads the same reports as `pdftotext -raw`
lines through assess_common, where each infographic label sits on its own lines: the 19115 counts are
the legend lines after "Liczba zgłoszeń", the registered cases are the number on or just above the line
that begins "ZGŁOSZENIA" or "zgłoszenia" followed by "ZAREJESTROWANE" with the year, and the damaged
carriageway and scanned length are the lines above their labels.

Every figure is ZDM's own. The resurfaced length stays provisional: it is approximate and the English
edition's text gives a different figure.

Usage: python3 -I scripts/assess_warsaw.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "warsaw"
R = {y: f"warsaw-zdm-annual-report-{y}" for y in ("2022", "2023", "2024", "2025")}
JUDGMENT = {
    "warsaw-resurfaced-km-2025": "approximate ('ok.'), and the English edition's text says about 45 km",
}
TOTAL_LINE = re.compile(r"^(?:(\d{2} \d{3}) )?(?:ZGŁOSZENIA|zgłoszenia)$")


def pl(s):
    return int(s.replace(" ", ""))


def registered(t, y):
    ls = t.lines(R[y])
    for i, ln in enumerate(ls):
        m = TOTAL_LINE.match(ln)
        if not m:
            continue
        follow = " ".join(ls[i + 1:i + 3])
        if not re.match(rf"(?i)zarejestrowane,? w {y} r\.", follow):
            continue
        if m.group(1):
            return pl(m.group(1)), f"raw line '{ln}' followed by '{follow}'"
        if re.fullmatch(r"\d{2} \d{3}", ls[i - 1]):
            return pl(ls[i - 1]), f"raw line '{ls[i - 1]}' above 'zgłoszenia', followed by '{follow}'"
    return None, f"no registered-cases label for {y}"


def derive(t, cid):
    m = re.fullmatch(r"warsaw-19115-reports-to-zdm-(\d{4})", cid)
    if m:
        y = m.group(1)
        ls = t.lines(R["2025"])
        i = ls.index("Liczba zgłoszeń")
        legend = {}
        for ln in ls[i + 1:i + 10]:
            g = re.fullmatch(r"(20\d\d) ?- ?([\d ]+)", ln)
            if g:
                legend[g.group(1)] = pl(g.group(2))
        bars = ls[ls.index("Liczba zgłoszeń poprzez MCK 19115"):][:20]
        if y == "2025" and "56 424" not in bars:
            return None, "the chart's last bar label does not match"
        return legend.get(y), f"raw legend lines after 'Liczba zgłoszeń' ({len(legend)} years)"
    if cid == "warsaw-19115-surface-damage-reports-2025":
        ln = t.line_with(R["2025"], "uszkodzeń chodników, dróg dla rowerów i jezdni (")
        return int(re.search(r"jezdni \((\d+)\)", ln).group(1)), f"raw line '{ln}'"
    m = re.fullmatch(r"warsaw-emergency-cases-registered-(\d{4})", cid)
    if m:
        return registered(t, m.group(1))
    m = re.fullmatch(r"warsaw-cold-mix-kg-(\d{4})", cid)
    if m:
        y = m.group(1)
        # The 2022 report's raw text has lost its spaces, so spaces are dropped from every year's text.
        j = t.joined(R[y]).replace(" ", "")
        kg = int(re.search(r"zużyliśmy(\d{4,5})kgmasynazimno", j).group(1))
        bags = int(re.search(r"(\d{3})work(?:i|ów)(?:owadze|po)25", j).group(1))
        return (kg if abs(bags * 25 - kg) <= 25 else None), f"raw text: {kg:,} kg and {bags} bags of 25 kg"
    if cid == "warsaw-emergency-damaged-carriageway-2025":
        ls = t.lines(R["2025"])
        i = next(k for k in range(1, len(ls) - 1) if ls[k] == "USZKODZONA" and ls[k + 1] == "JEZDNIA")
        return pl(ls[i - 1]), f"raw line '{ls[i - 1]}' above the label 'USZKODZONA JEZDNIA'"
    if cid == "warsaw-resurfaced-km-2025":
        ln = t.line_with(R["2025"], "o łącznej długości ok.")
        return int(re.search(r"ok\. (\d+) km", ln).group(1)), f"raw line '{ln}'"
    if cid == "warsaw-zdm-view-scanned-km-2025":
        ls = t.lines(R["2025"])
        i = ls.index("SFOTOGRAFOWANYCH")
        if ls[i + 2] != "W 2025 R. DRÓG":
            return None, f"label not followed by the year: {ls[i:i + 3]}"
        return int(ls[i - 1].replace(" km", "")), f"raw line '{ls[i - 1]}' above 'SFOTOGRAFOWANYCH ... W 2025 R. DRÓG'"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

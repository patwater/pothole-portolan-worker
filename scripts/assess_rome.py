#!/usr/bin/env python3
"""Assess behavior for Rome: re-derive every claim from its archive by a second path.

Extract read the agency's chart labels by column in layout text and its sentences in flattened text. This
script reads the same PDF as `pdftotext -raw` lines, where each chart's labels come out left to right just
above its year axis: Figure 1 and Figure 2 above the two 2015-2020 axes, and Figure 5's two series (Roma
Capitale for 2016-2020, then the insurer for 2016-2021) after the source line for the insurer's data. Totals
are checked both as Figure 5 values and as the sum of Figures 1 and 2. The mayor's report is read as `-raw`
lines joined, against Extract's layout and reading-order text.

The mayor's report claims stay provisional: they are the administration's own account, read from a copy on a
trade press site. The road surface report count stays provisional because the source rounds it and leaves the
span open.

Usage: python3 -I scripts/assess_rome.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "rome"
ACOS = "rome-acos-sinistri-risarcimenti"
MAYOR = "rome-rapporto-alla-citta-2025"
MAYOR_WHY = ("the administration's own account of its work, read from a copy on a trade press site rather than "
             "the city's domain")
JUDGMENT = {
    "rome-main-network-length": MAYOR_WHY,
    "rome-main-roads-resurfaced-to-mid-2025": MAYOR_WHY + "; the report does not define the work or the measure",
    "rome-2026-maintenance-framework-agreements": MAYOR_WHY + "; a plan, not yet shown as awarded",
    "rome-road-surface-reports-2020-2021": "the source rounds the count to thousands and leaves open whether it "
                                           "covers one year or two",
}
YEARS = "2015 2016 2017 2018 2019 2020"
NUMLINE = re.compile(r"\d{1,2}\.\d{3}(?: \d{1,2}\.\d{3})*")


def it(s):
    return int(s.replace(".", ""))


def labels_before(ls, idx):
    """Number tokens of the contiguous label lines just above line idx, in order."""
    j = idx
    while j > 0 and NUMLINE.fullmatch(ls[j - 1]):
        j -= 1
    return [it(x) for ln in ls[j:idx] for x in ln.split()]


def figures(t):
    ls = t.lines(ACOS)
    axes = [i for i, ln in enumerate(ls) if ln == YEARS]
    gv = dict(zip(YEARS.split(), labels_before(ls, axes[0])))
    mun = dict(zip(YEARS.split(), labels_before(ls, axes[1])))
    i = ls.index("FONTE: ELABORAZIONI ACOS SU DATI ADIR.")
    toks = []
    for ln in ls[i + 1:]:
        if not NUMLINE.fullmatch(ln):
            break
        toks += [it(x) for x in ln.split()]
    if len(gv) != 6 or len(mun) != 6 or len(toks) != 11:
        raise ValueError("figure labels not as expected")
    rc = dict(zip(["2016", "2017", "2018", "2019", "2020"], toks[:5]))
    adir = dict(zip(["2016", "2017", "2018", "2019", "2020", "2021"], toks[5:]))
    return gv, mun, rc, adir


def derive(t, cid):
    if cid.startswith("rome-main-network-length") or cid.startswith("rome-main-roads") or cid.startswith("rome-2026"):
        j = t.joined(MAYOR)
        if cid == "rome-main-network-length":
            m = re.search(r"Di queste, circa (\d+) km appartengono alla grande viabilità", j)
            return (int(m.group(1)), "raw text, 'circa N km appartengono alla grande viabilità'") if m else (None, "not found")
        if cid == "rome-main-roads-resurfaced-to-mid-2025":
            m = re.search(r"Al primo semestre 2025 sono stati riqualificati circa (\d+) km", j)
            return (int(m.group(1)), "raw text, 'Al primo semestre 2025 ... circa N km'") if m else (None, "not found")
        m = re.search(r"La gara strade da \d+ milioni.*?Ci saranno (\d+) accordi quadro triennali", j)
        return (int(m.group(1)), "raw text of the tender paragraph") if m else (None, "not found")
    gv, mun, rc, adir = figures(t)
    j = t.joined(ACOS)
    if cid == "rome-main-network-compensation-requests-2020":
        return gv["2020"], f"raw labels of Figure 1, 2020 = {gv['2020']}"
    if cid == "rome-main-network-compensation-requests-2019":
        if gv["2019"] != max(gv.values()):
            return None, "2019 is not the largest Figure 1 label"
        return gv["2019"], f"raw labels of Figure 1, 2019 = {gv['2019']}, the largest"
    if cid == "rome-municipal-road-claims-2020":
        return mun["2020"], f"raw labels of Figure 2, 2020 = {mun['2020']}"
    if cid == "rome-municipal-road-claims-2015":
        if mun["2015"] != max(mun.values()):
            return None, "2015 is not the largest Figure 2 label"
        return mun["2015"], f"raw labels of Figure 2, 2015 = {mun['2015']}, the largest"
    if cid.startswith("rome-road-damage-claims-total-"):
        y = cid.rsplit("-", 1)[1]
        if rc[y] != gv[y] + mun[y]:
            return None, f"Figure 5 {rc[y]} differs from {gv[y]} + {mun[y]}"
        return rc[y], f"raw Figure 5 label for {y} = {rc[y]} = Figure 1 {gv[y]} + Figure 2 {mun[y]}"
    if cid == "rome-insurer-claims-received-2021":
        if not re.search(r"Nel 2021, a ADIR sono pervenute %s denunce" % re.escape(f"{adir['2021']:,}".replace(",", ".")), j):
            return None, "text does not repeat the 2021 insurer label"
        return adir["2021"], f"raw Figure 5 insurer label for 2021 = {adir['2021']}, repeated in the text"
    if cid == "rome-road-surface-reports-2020-2021":
        m = re.search(r"raccolte circa (\d+)mila segnalazioni relative a dissesti del manto stradale", j)
        return (int(m.group(1)) * 1000, f"raw text, '{m.group(1)}mila segnalazioni'") if m else (None, "not found")
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

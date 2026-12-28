#!/usr/bin/env python3
"""Assess behavior for Hamilton: re-derive every claim from its archive by a second path.

Extract matched regexes against flattened layout text. This script reads PDFs as `pdftotext -raw` lines, where
each row of the asset plan's Table 5 and of its levels of service table is one line, and the HTML pages
through html.parser. In the one-page 2025 summary of assets the raw lines list the value rows apart from their
labels, so the roads row is taken there as the third value row and checked against the layout line just above
the 'Transportation- Roads' label.

Kept provisional: the OCI figures, which the plan itself rates at medium confidence and which are 2019 values
deteriorated by model to the end of 2021; the funding gap, which the summary rates at low confidence; and the
two MBNCanada figures, read from a copy on another city's site.

Usage: python3 -I scripts/assess_hamilton.py [--root DIR] [--dry-run]
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "hamilton"
TAMP = "hamilton-tamp-2022"
SUM = "hamilton-summary-of-assets-2025"
VFM = "hamilton-auditor-roads-vfm"
PAGE = "hamilton-road-sidewalk-maintenance"
FT25 = "hamilton-freeze-thaw-repairs-news"
B25 = "hamilton-budget-2025-financing-plan"
MBN = "hamilton-mbncanada-2021"
CLASSES = {"expressway": "Expressway", "urban-arterial-major": "Urban Arterial Major",
           "urban-arterial-minor": "Urban Arterial Minor", "urban-collector": "Urban Collector",
           "urban-local": "Urban Local", "rural-arterial": "Rural Arterial", "rural-collector": "Rural Collector",
           "rural-local": "Rural Local"}
OCI_WHY = ("the plan rates its confidence in road pavement condition as medium, and the values are from the 2019 "
           "assessment deteriorated by model to the end of 2021")
MBN_WHY = "a benchmarking network's compilation of the city's own figures, read from a copy on another city's site"
JUDGMENT = {f"hamilton-oci-{k}-2021": OCI_WHY for k in list(CLASSES) + ["network"]}
JUDGMENT.update({"hamilton-roads-funding-gap-per-year-2025": "the summary rates its confidence in the roads figures as low",
                 "hamilton-mbn-good-share-2021": MBN_WHY, "hamilton-mbn-paved-cost-per-lane-km-2021": MBN_WHY})


def f(s):
    s = s.replace(",", "").replace("$", "")
    return int(s) if s.isdigit() else float(s)


def table_row(t, label):
    ln = next(x for x in t.lines(TAMP) if x.startswith(label + " ") and " km $" in x)
    m = re.fullmatch(rf"{label} ([\d,.]+) km \$[\d.]+ [MB] (?:\d+ years \(\d+%\)|No data) (\d+\.\d\d) \d-\w+", ln)
    return (f(m.group(1)), f(m.group(2))) if m else None


def derive(t, cid):
    ls = t.lines(TAMP) if cid.startswith(("hamilton-oci", "hamilton-insp", "hamilton-pothole", "hamilton-renewal",
                                         "hamilton-road-pavement")) else None
    if cid == "hamilton-oci-network-2021":
        ln = next(x for x in ls if x.startswith("SUBTOTAL ") and " km $" in x)
        sub = f(re.search(r"(\d+\.\d\d)\*", ln).group(1))
        los = next(x for x in ls if x.startswith("Overall Road OCI "))
        if f(los.split()[3]) != sub:
            return None, "levels of service line differs from Table 5"
        rows = [table_row(t, lab) for lab in CLASSES.values()]
        w = sum(a * b for a, b in rows) / sum(a for a, _ in rows)
        return sub, f"raw subtotal line, equal to '{los}'; class rows weight to {w:.2f}"
    if cid.startswith("hamilton-oci-") and cid.endswith("-2021"):
        r = table_row(t, CLASSES[cid[len("hamilton-oci-"):-len("-2021")]])
        return (r[1], f"raw Table 5 line, OCI column") if r else (None, "row not found")
    if cid == "hamilton-oci-target":
        los = next(x for x in ls if x.startswith("Overall Road OCI "))
        return int(los.split()[4]), f"raw line '{los}', target column"
    if cid == "hamilton-inspection-cycle-arterial":
        i = ls.index("Expressways")
        if ls[i + 1:i + 4] != ["& Arterial", "Roads", "2-year cycle"]:
            return None, f"Table 7 lines not as expected: {ls[i:i + 4]}"
        return int(ls[i + 3][0]), "raw Table 7 lines under 'Expressways & Arterial Roads'"
    if cid == "hamilton-potholes-repaired-to-mms":
        ln = next(x for x in ls if x.startswith("% potholes repaired to MMS standards"))
        return f(ln.split()[6].rstrip("%")), f"raw line '{ln}'"
    if cid == "hamilton-pothole-repair-budget":
        ln = next(x for x in ls if x.startswith("Maintenance Pothole Repair Per MMS $"))
        return f(ln.rsplit(" ", 1)[1]), f"raw line '{ln}'"
    if cid == "hamilton-renewal-backlog-2022":
        ln = next(x for x in ls if x.endswith("of deferred works that have accumulated over multiple decades and for and have"))
        return f(ln.split()[0]), "raw line beginning the deferred works sentence"
    if cid == "hamilton-road-pavement-replacement-value":
        ln = next(x for x in ls if x.startswith("SUBTOTAL ") and " km $" in x)
        return f(re.search(r"\$(\d+\.\d+) B", ln).group(1)), "raw subtotal line, replacement value column"
    if cid == "hamilton-roads-funding-gap-per-year-2025":
        rows = [x for x in t.lines(SUM) if re.fullmatch(r"\$[\d.]+B \d+ \d+% \d+% \d+% \$[\d.]+[MK] \$[\d.]+[MB]", x)]
        raw = rows[2].split()
        path = Path(t.root) / t.sources[SUM]["archive"]
        lay = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True).stdout.splitlines()
        j = next(i for i, x in enumerate(lay) if x.strip() == "Transportation- Roads")
        above = next(x for x in reversed(lay[:j]) if x.strip()).split()
        if above != raw:
            return None, f"raw third row {raw} differs from the layout row above the label {above}"
        return f(raw[5].rstrip("M")), "third raw value row, equal to the layout row above 'Transportation- Roads'"
    if cid in ("hamilton-road-rehab-spend-five-years-2021", "hamilton-road-renewal-cycle-2021"):
        j = t.joined(VFM)
        if cid.endswith("five-years-2021"):
            m = re.search(r"\$(\d+\.\d) million has been spent on rehabilitation", j)
        else:
            m = re.search(r"it would take (\d+) years to recycle the roads network", j)
        return (f(m.group(1)), "html.parser text of the audit release") if m else (None, "not found")
    if cid == "hamilton-road-repairs-per-year":
        m = re.search(r"responds to between ([\d,]+) and ([\d,]+) road repairs each year", t.joined(PAGE))
        m2 = re.search(r"complete between ([\d,]+) and ([\d,]+) road repairs", t.joined(FT25))
        if not m or not m2 or m.groups() != m2.groups():
            return None, "page and release disagree or are missing"
        return f"{m.group(1)} to {m.group(2)}", "html.parser text of the page and the March 2025 release, which agree"
    if cid == "hamilton-lane-km-2025":
        m = re.search(r"approximately ([\d,]+\.\d+) lane kms of roadway", t.joined(B25))
        return (f(m.group(1)), "raw text of the 2025 budget") if m else (None, "not found")
    if cid in ("hamilton-mbn-good-share-2021", "hamilton-mbn-paved-cost-per-lane-km-2021"):
        ml = t.lines(MBN)
        if cid == "hamilton-mbn-good-share-2021":
            i = ml.index("ROAD405 - Percent of Paved Lane Km Where the Condition is Rated as Good to Very Good")
            hdr = next(k for k in range(i, i + 12) if ml[k].startswith("CAL DUR HAL HAM"))
            row = ml[hdr + 3]
            if not row.startswith("2021 "):
                return None, f"2021 row not where expected: {row}"
            return int(row.split()[1 + ml[hdr].split().index("HAM")].rstrip("%")), f"raw ROAD405 line '{row}', HAM column"
        i = ml.index("ROAD307T - Total Cost for Paved Roads per Paved Lane Km (Hard Top)")
        hdr = next(k for k in range(i, i + 16) if ml[k].startswith("CAL HAM LON"))
        row = ml[hdr + 3]
        if not row.startswith("2021 "):
            return None, f"2021 row not where expected: {row}"
        return f(row.split()[1 + ml[hdr].split().index("HAM")]), f"raw ROAD307T line '{row}', HAM column"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

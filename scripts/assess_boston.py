#!/usr/bin/env python3
"""Assess behavior for Boston: re-derive every claim from its archive by a second path.

Extract parsed the three ArcGIS statistics responses with the json module. This script reads the same
archives as text and pulls each group's attributes out with regular expressions, so a structural
misreading in either path would show as a mismatch. The PCI bands are recounted from the text rows,
and the truncation logic is checked again (rows ordered by PCI, last row above 75). The CityScore
target is read through html.parser.

Usage: python3 -I scripts/assess_boston.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "boston"
YEAR_Q = "boston-pci-by-inspection-year"
VALUE_Q = "boston-pci-length-by-value"
CLASS_Q = "boston-pci-by-functional-class"
NUM = r"(?:-?[\d.]+(?:[eE][-+]?\d+)?|null)"

JUDGMENT = {
    "bos-pci-mean-inspected-2019": "an unweighted mean of the segments inspected that year, about 3 percent of the "
                                   "layer's length",
    "bos-pci-mean-inspected-2024": "an unweighted mean of 105 segments, about 1 percent of the layer's length",
    "bos-pci-layer-segments": "whether the layer covers every city-maintained street is not stated",
    "bos-todays-pci-mean-arterial": "TodaysPCI is not defined in the layer",
    "bos-todays-pci-mean-collector": "TodaysPCI is not defined in the layer",
    "bos-todays-pci-mean-residential-local": "TodaysPCI is not defined in the layer",
    "bos-todays-pci-mean-residential-dead-end": "TodaysPCI is not defined in the layer",
    "bos-pci-segments-25-or-less": "counts segments of unequal length inspected in different years",
    "bos-pci-segments-over-25-to-50": "counts segments of unequal length inspected in different years",
    "bos-pci-segments-over-50-to-75": "counts segments of unequal length inspected in different years",
}


def text(t, source_id):
    return (t.root / t.sources[source_id]["archive"]).read_text(encoding="utf-8")


def groups(raw, key):
    """Each `{"attributes":{...}}` object of the response as a dict of strings, read by regex."""
    out = [dict(re.findall(r'"(\w+)"\s*:\s*("[^"]*"|' + NUM + ")", body))
           for body in re.findall(r'"attributes"\s*:\s*\{([^{}]*)\}', raw)]
    if not out or key not in out[0]:
        raise ValueError(f"no groups keyed by {key}")
    return out


def f(v):
    return float(v.strip('"'))


def derive(t, cid):
    if cid == "boston-pothole-repair-target":
        ln = t.line_with("boston-cityscore", "We aim to repair at least")
        return int(re.search(r"at least (\d+)% of potholes reported through 311 within one business day", ln).group(1)), \
            "html.parser text of the CityScore page"
    if cid == "bos-pci-layer-segments":
        by_year = groups(text(t, YEAR_Q), "inspyear")
        by_class = groups(text(t, CLASS_Q), "functional")
        a, b = sum(int(g["segments"]) for g in by_year), sum(int(g["segments"]) for g in by_class)
        return (a if a == b else None), f"regex rows: inspection-year total {a}, functional-class total {b}"
    m = re.fullmatch(r"bos-pci-mean-inspected-(\d{4})", cid)
    if m:
        g = next(x for x in groups(text(t, YEAR_Q), "inspyear") if x["inspyear"] == m.group(1))
        return round(f(g["pci_avg"]), 1), "regex row for the inspection year, pci_avg rounded to one decimal"
    m = re.fullmatch(r"bos-todays-pci-mean-(.+)", cid)
    if m:
        name = {"arterial": "AR - Arterial", "collector": "CO - Collector", "residential-local": "RT - Residential Local",
                "residential-dead-end": "RE - Residential Dead End"}[m.group(1)]
        g = next(x for x in groups(text(t, CLASS_Q), "functional") if x["functional"] == f'"{name}"')
        return round(f(g["todayspci_avg"]), 1), "regex row for the functional class, todayspci_avg rounded"
    m = re.fullmatch(r"bos-pci-segments-(25-or-less|over-25-to-50|over-50-to-75)", cid)
    if m:
        raw = text(t, VALUE_Q)
        if '"exceededTransferLimit":true' not in raw.replace(" ", ""):
            return None, "response is not marked as truncated; band logic needs review"
        rows = [(f(g["pci"]), int(g["segments"])) for g in groups(raw, "pci")]
        pcis = [p for p, _ in rows]
        if pcis != sorted(pcis) or pcis[-1] <= 75:
            return None, "rows not ordered by PCI or last row at or below 75"
        lo, hi = {"25-or-less": (-1, 25), "over-25-to-50": (25, 50), "over-50-to-75": (50, 75)}[m.group(1)]
        return sum(n for p, n in rows if lo < p <= hi), "regex rows recounted in the band; truncation checked"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

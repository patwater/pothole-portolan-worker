#!/usr/bin/env python3
"""Assess behavior for Ottawa: re-derive every claim from its archive by a second path.

Extract read both plans in pdftotext layout mode, flattened. This script reads table rows from the
`pdftotext -raw` lines, where most rows print as one line. Two charts in the 2025 plan (the roads
condition profile and the average age chart) print their labels out of order in raw mode, so for
those it reads word positions from `pdftotext -bbox` and takes the figures that sit on the same
line as the Roads label, left to right.

Usage: python3 -I scripts/assess_ottawa.py [--root DIR] [--dry-run]
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "ottawa"
A = "ott-tamp-2025"
B = "ott-tamp-2022"
JUDGMENT = {
    "ott-roads-average-age-2024": "read from a chart's printed label",
    "ott-paved-roads-pqi-2033-expected": "a modelled forecast, not a measurement",
    "ott-paved-roads-pqi-2033-target": "a target from modelling",
    "ott-roads-renewal-need-2024-2033": "a modelled estimate of need",
    "ott-roads-renewal-gap-2024-2033": "a modelled gap between need and planned funding",
    "ott-2022-road-resurfacing-cost-current-los-10yr": "a preliminary estimate, with no price year stated",
    "ott-2022-road-funding-difference-arterials-10yr": "a preliminary estimate, with no price year stated",
    "ott-2022-road-funding-difference-collectors-10yr": "a preliminary estimate, with no price year stated",
    "ott-2022-road-funding-difference-local-roads-10yr": "a preliminary estimate, with no price year stated",
    "ott-avg-pqi-equity-areas-2023": "the areas of strong equity concern are not defined in the archived text",
    "ott-avg-pqi-other-areas-2023": "the areas of strong equity concern are not defined in the archived text",
}
WORD = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)">([^<]*)</word>')
_PAGES = {}


def pages(t):
    if not _PAGES:
        path = t.root / t.sources[A]["archive"]
        out = subprocess.run(["pdftotext", "-bbox", str(path), "-"], capture_output=True, text=True, check=True).stdout
        for n, page in enumerate(out.split("<page ")[1:], 1):
            _PAGES[n] = [(float(x), float(y0), float(y1), w) for x, y0, y1, w in WORD.findall(page)]
    return _PAGES


def row_after(words, label, heading):
    """Figures on the same line as the first `label` word below the `heading` word, left to right."""
    top = next(y1 for x, y0, y1, w in words if w == heading)
    lab = min((w for w in words if w[3] == label and w[1] > top), key=lambda w: w[1])
    mid = (lab[1] + lab[2]) / 2
    same = sorted((x, w) for x, y0, y1, w in words if y0 <= mid <= y1 and x > lab[0])
    return [w for x, w in same]


def chart_page(t, *needed):
    for n, words in pages(t).items():
        ws = [w[3] for w in words]
        if all(k in ws for k in needed):
            return words
    raise KeyError(needed)


def num(s):
    s = s.replace("$", "").replace(",", "").replace("(", "").replace(")", "").replace("%", "").strip()
    x = float(s)
    return int(x) if x == int(x) else x


def derive(t, cid):
    ja = t.joined(A)
    if "Ottawa" not in ja:
        return None, "2025 plan does not name Ottawa"
    if cid in ("ott-paved-roads-avg-pqi-2023", "ott-paved-roads-avg-pqi-2019"):
        ln = t.line_with(A, "For paved Roads, the average pavement condition index value (PQI on a scale of 0 to 100)*")
        h, c = ln.split()[-2:]
        return int(c if cid.endswith("2023") else h), "raw line: the PQI row, historical then current"
    if cid.startswith("ott-roads-condition-"):
        words = chart_page(t, "VERY", "Profle", "Structures")
        figs = row_after(words, "Roads", "Profle")
        figs = [f for f in figs if f.endswith("%")]
        if len(figs) != 5:
            return None, f"Roads bar has {figs}"
        key = cid[len("ott-roads-condition-"):-len("-share-2024")]
        order = ["very-good", "good", "fair", "poor", "very-poor"]
        return num(figs[order.index(key)]), "pdftotext -bbox: the Roads bar's labels left to right"
    if cid == "ott-roads-average-age-2024":
        words = chart_page(t, "Age", "Years", "Fleet")
        figs = [f for f in row_after(words, "Roads", "Age") if re.fullmatch(r"\d+", f)]
        return int(figs[0]), "pdftotext -bbox: the figure on the Roads bar's line"
    if cid in ("ott-avg-pqi-equity-areas-2023", "ott-avg-pqi-other-areas-2023"):
        ls = t.lines(A)
        i = ls.index("Average road pavement condition (PQI) in areas of strong equity concern relative to other areas of "
                     "the city Not reported")
        if ls[i + 1] != "Strong equity concern:":
            return None, "equity row layout changed"
        eq = float(ls[i + 2])
        other = float(re.fullmatch(r"city: ([\d.]+)\)", ls[i + 4]).group(1))
        return (eq if "equity-areas" in cid else other), "raw lines after the equity PQI measure"
    if cid.startswith("ott-paved-roads-pqi-2033-"):
        ls = t.lines(A)
        i = ls.index("index value (PQI on a scale of 0 to 100)*")
        cur, exp, tgt = (int(x) for x in ls[i + 1].split()[:3])
        if cur != 57:
            return None, f"expected-performance row starts at {cur}"
        return (exp if cid.endswith("expected") else tgt), "raw line: current, expected, target"
    if cid in ("ott-roads-lane-km-2024", "ott-roads-replacement-cost-2024"):
        ln = t.line_with(A, "lane-km $")
        m = re.fullmatch(r"Roads ([\d,]+) lane-km \$([\d,.]+)", ln)
        return num(m.group(1) if cid.endswith("lane-km-2024") else m.group(2)), "raw line of the inventory table"
    if cid.startswith("ott-roads-renewal-") and cid.endswith("2024-2033") or cid == "ott-roads-integrated-renewal-2024-2033":
        ls = t.lines(A)
        if cid == "ott-roads-integrated-renewal-2024-2033":
            i = ls.index("Renewal - Other")
            j = next(k for k in range(i, i + 4) if ls[k].startswith("Roads"))
            vals = re.findall(r"\$[\d,.]+", " ".join(ls[j:j + 2]))
            return num(vals[0]), "raw lines of the Renewal - Other roads row"
        row = next(ln for ln in ls if re.fullmatch(r"Roads \$[\d,.]+ \$[\d,.]+ \(\$[\d,.]+\)", ln))
        need, fund, gap = (num(x) for x in re.findall(r"[\d,.]+", row.replace("Roads ", "")))
        if round(need - fund, 1) != gap:
            return None, "need less funding is not the gap"
        return {"need": need, "funding": fund, "gap": gap}[cid.split("-")[3]], "raw line of the gap table, checked"
    if cid.startswith("ott-roads-renewal-funding-ratio-"):
        if cid.endswith("2023"):
            ln = t.line_with(A, "share of replacement cost) for roads Not reported")
            return num(ln.split()[-1]), "raw line of the historical and current table"
        ls = t.lines(A)
        i = max(k for k, ln in enumerate(ls) if ln.startswith("0.3% Not applicable"))
        return num(ls[i].split()[3]), "raw line of the expected and target table"

    jb = t.joined(B)
    if "Ottawa" not in jb:
        return None, "2022 plan does not name Ottawa"
    if cid == "ott-2022-roads-lane-km":
        return num(re.search(r"Inventory ([\d,]+) km / ([\d,]+) lane-km", jb).group(2)), "raw line"
    if cid == "ott-2022-roads-replacement-cost":
        return num(re.search(r"Replacement Costs \$([\d.]+) Billion \$[\d.]+ Billion", jb).group(1)), "raw line"
    if cid.startswith("ott-2022-road-"):
        ls = t.lines(B)
        i = ls.index("Roads (integrated program) $510.9 M $510.9 M -")
        block = ls[i:i + 12]
        plan, cost = (num(x) for x in re.findall(r"\$([\d,.]+) M", next(ln for ln in block if ln.startswith("$607"))))
        art = num(re.search(r"Arterials \$([\d.]+) M", " ".join(block)).group(1))
        col = num(block[block.index("Collectors") + 1].replace(" M", ""))
        loc = num(re.search(r"and Lanes \$([\d.]+) M", " ".join(block)).group(1))
        if round(cost - plan, 1) != round(art + col + loc, 1):
            return None, "classes do not add up"
        got = {"ott-2022-road-resurfacing-planned-10yr": plan, "ott-2022-road-resurfacing-cost-current-los-10yr": cost,
               "ott-2022-road-funding-difference-arterials-10yr": art,
               "ott-2022-road-funding-difference-collectors-10yr": col,
               "ott-2022-road-funding-difference-local-roads-10yr": loc}[cid]
        return got, "raw lines of the planned investments table; classes add to cost less plan"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

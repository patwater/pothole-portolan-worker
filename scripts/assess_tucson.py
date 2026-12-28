#!/usr/bin/env python3
"""Assess behavior for Tucson: re-derive every claim from its archive by a second path.

Extract read the archives as flattened layout or reading-order text with regular expressions. This script
reads PDFs as `pdftotext -raw` lines and HTML through html.parser and finds each figure on its own line or
in its own sentence. Where a source has a second figure that should agree it is checked: the Proposition 411
split against its total, the bond's arterial and residential parts against its total, the local-streets need
against the 2017 presentation, and the commission's project-status page by pairing each value with its label
in the raw column order.

Kept provisional: slides hosted by a professional association rather than the city, the university dashboard's
restatement of federal data, the press report, remarks recorded in meeting highlights, a bond split that two
sources give differently, and a resurfaced share whose basis is not stated.

Usage: python3 -I scripts/assess_tucson.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "tucson"
U411 = "tuc-prop-411-update-2024"
BS17 = "tuc-better-streets-2017"
BOC18 = "tuc-boc-annual-2018"
IOAC = "tuc-bcc-42049"
SOS = "tuc-state-of-streets-2024"
MAPAZ = "tuc-mapaz-road-conditions"
KOLD = "tuc-kold-pothole-patrol-2024"

HOSTED = "the department's slides are archived from a professional association's site, not the city's"
SECOND = "a university dashboard restating federal roughness data for the urban area, not a city survey"
REMARK = "an estimate recorded as a remark in meeting highlights, with no method or dollar year"
JUDGMENT = {
    "tuc-neighborhood-very-poor-share-2024": HOSTED + "; the survey year and basis of the share are not stated",
    "tuc-prop411-better-streets-projected": HOSTED,
    "tuc-prop411-neighborhood-annual-budget": HOSTED,
    "tuc-prop411-collected-march-2024": HOSTED,
    "tuc-prop411-neighborhoods-completed-2024": HOSTED,
    "tuc-prop411-square-yards-2023": HOSTED,
    "tuc-mapaz-principal-arterial-poor-2015": SECOND,
    "tuc-mapaz-principal-arterial-good-2015": SECOND,
    "tuc-potholes-filled-per-day-2024": "a press report whose headline and body describe the figure differently",
    "tuc-local-streets-need": REMARK,
    "tuc-all-streets-need": REMARK + "; a lower bound",
    "tuc-prop409-road-bond": "the department's 2017 presentation splits the bond differently between major and "
                             "local streets",
    "tuc-prop411-residential-share-resurfaced-2025": "the page does not say whether the share is by lane miles or "
                                                     "by area, nor its as-of date",
}


def num(s):
    s = s.replace(",", "").replace("$", "")
    return int(s) if s.isdigit() else float(s)


def status_page(t):
    ls = t.lines(IOAC)
    i = ls.index("165 lane miles")
    out = {}
    for k in (i, i + 4):
        vals, labels = ls[k:k + 2], ls[k + 2:k + 4]
        for v, lab in zip(vals, labels):
            out[lab] = v
    return out


def derive(t, cid):
    if cid == "tuc-neighborhood-very-poor-share-2024":
        ls = t.lines(U411)
        i = ls.index("70% of the City's neighborhood streets")
        if not ls[i + 1].startswith("are in a very poor condition") or ls[i + 2] != "between 20-40":
            return None, f"lines after the share not as expected: {ls[i + 1:i + 3]}"
        if "OCI is a numerical index, ranging from 0 for a failed pavement to 100" not in t.joined(BS17):
            return None, "OCI definition not found in the 2017 presentation"
        return int(ls[i].split("%")[0]), "raw slide lines; OCI definition confirmed in the 2017 presentation"
    if cid == "tuc-prop411-better-streets-projected":
        ln = t.line_with(U411, "Breakdown: 80%")
        tot = num(re.search(r"\$(\d+)", t.line_with(U411, "Projected Tax Collection: $740")).group(1))
        a, b = (num(x) for x in re.findall(r"or \$(\d+) million", ln))
        if a + b != tot:
            return None, f"{a} + {b} != {tot}"
        return a, f"raw line '{ln}'; {a} + {b} = {tot}"
    if cid == "tuc-prop411-neighborhood-annual-budget":
        ls = t.lines(U411)
        i = ls.index("Neighborhood Streets Projects")
        if ls[i - 1] != "per year":
            return None, "line before the label is not 'per year'"
        return num(ls[i - 2].rstrip("M")), f"raw lines '{ls[i - 2]} {ls[i - 1]} {ls[i]}'"
    if cid == "tuc-prop411-collected-march-2024":
        ls = t.lines(U411)
        i = ls.index("Projected Tax Collection: $590 million")
        m = re.fullmatch(r"Actual Taxes Collected: \$([\d,]+) \[3/6/2024\]", ls[i + 1])
        return num(m.group(1)), f"raw line after the $590 million projection: '{ls[i + 1]}'"
    if cid == "tuc-prop411-neighborhoods-completed-2024":
        ln = t.line_with(U411, "Neighborhood Projects Completed")
        return int(ln.split()[0]), f"raw line '{ln}'"
    if cid == "tuc-prop409-road-bond":
        j = t.joined(BOC18)
        tot = num(re.search(r"would expend \$(\d+) million over five consecutive", j).group(1))
        a, b = (num(x) for x in re.search(r"approved spending \$(\d+) million on a package of specified arterial "
                                          r"roadways to be improved and \$(\d+) million on residential", j).groups())
        if a + b != tot:
            return None, f"{a} + {b} != {tot}"
        return tot, f"raw lines joined; arterial {a} + residential {b} = {tot}"
    if cid.startswith("tuc-road-recovery"):
        j = t.joined(BOC18)
        m = re.search(r"improved ([\d.]+) lane miles of arterial roadway \([\d.]+ centerline miles\) and ([\d.]+) "
                      r"lane miles of local streets", j)
        return num(m.group(1) if "arterial" in cid else m.group(2)), "raw lines of the executive summary, joined"
    if cid == "tuc-local-streets-need":
        ln = t.line_with(BOC18, "a small part of the estimated $")
        v = num(re.search(r"\$(\d+) million", ln).group(1))
        v17 = num(re.search(r"\$(\d+) Million \(Estimated Need\)", t.line_with(BS17, "(Estimated Need)")).group(1))
        if v != v17:
            return None, f"2018 report {v} differs from 2017 presentation {v17}"
        return v, f"raw line '{ln}', equal to the 2017 presentation's '{v17} Million (Estimated Need)'"
    if cid == "tuc-all-streets-need":
        ln = t.line_with(BOC18, "million cost estimate for fix")
        return num(re.search(r"more than \$(\d+) million", ln).group(1)), f"raw line '{ln}'"
    if cid.startswith("tuc-prop411-") and cid.endswith("-2025"):
        page = status_page(t)
        key = {"tuc-prop411-lane-miles-repaved-2025": "of road repaved",
               "tuc-prop411-residential-share-resurfaced-2025": "of residential streets resurfaced",
               "tuc-prop411-collector-lane-miles-2025": "of collector street resurfaced"}[cid]
        v = page[key]
        return num(re.match(r"[\d.]+", v).group(0)), f"raw column order pairs '{v}' with '{key}'"
    if cid == "tuc-prop411-square-yards-2023":
        ln = t.line_with(SOS, "square yards of roads resurfaced in")
        return num(re.search(r"Over ([\d,]+)", ln).group(1)), f"raw line '{ln}'"
    if cid.startswith("tuc-mapaz"):
        if "poor" in cid:
            ln = t.line_with(MAPAZ, "of other principal arterials in the Tucson urban area rated in poor condition in 2015")
            v = re.search(r"([\d.]+)% of other principal arterials in the Tucson urban area rated in poor", ln).group(1)
        else:
            ln = t.line_with(MAPAZ, "of other principal arterial roadways in the Tucson urban area had a good rating")
            v = re.search(r"In 2015, ([\d.]+)%", ln).group(1)
        return num(v), "parsed dashboard paragraph"
    if cid == "tuc-potholes-filled-per-day-2024":
        ln = t.line_with(KOLD, "potholes per day")
        return int(re.search(r"average of (\d+) potholes per day", ln).group(1)), f"parsed article line '{ln}'"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

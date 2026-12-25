#!/usr/bin/env python3
"""Assess behavior for Philadelphia: re-derive every claim from its archive by a second path.

Extract read the Controller's November 2016 review as layout text with whole-document regexes, the
service page through extract_common's tag stripper, and the two Carto SQL responses with the json
module. This script reads the review as `pdftotext -raw` lines, where the response-time table is one
row per line and each figure is taken from its own line; the service page through html.parser; and the
Carto responses as text, pulling each row's fields out with regular expressions, so a structural
misreading in either path would show as a mismatch. The response table is re-summed, the late count is
re-derived as total minus on time, and the closed counts are checked against the request counts again.

Usage: python3 -I scripts/assess_philadelphia.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "philadelphia"
AUD = "philly-controller-pothole-2016"
PAGE = "philly-report-pothole"
COUNTS = "philly311-pothole-service-names-by-year"
CLOSE = "philly311-pothole-close-days-by-year"
NUM = r"-?[\d.]+(?:[eE][-+]?\d+)?"
JUDGMENT = {}


def n(s):
    return int(s.replace(",", ""))


def table(t):
    """The executive summary's response table, one band per raw line."""
    ls = t.lines(AUD)
    i = ls.index("Response Time Potholes Filled % of Total")
    rows = {}
    for ln in ls[i + 1:i + 6]:
        m = re.fullmatch(r"(1 to 3 days|4 to 49 days|50 to 99 days|100\+ days|Total) ([\d,]+) (.+)", ln)
        if not m:
            raise ValueError(f"table line not as expected: {ln}")
        rows[m.group(1)] = (n(m.group(2)), m.group(3))
    if sum(v[0] for k, v in rows.items() if k != "Total") != rows["Total"][0]:
        raise ValueError("bands do not sum to the total")
    return rows


def carto(t, source_id):
    """Rows of an archived Carto response, read by regex: year -> dict of field strings."""
    raw = (t.root / t.sources[source_id]["archive"]).read_text(encoding="utf-8")
    body = re.search(r'"rows"\s*:\s*\[(.*?)\]\s*,\s*"time"', raw, re.S).group(1)
    out = {}
    for obj in re.findall(r"\{([^{}]*)\}", body):
        f = dict(re.findall(r'"(\w+)"\s*:\s*("[^"]*"|' + NUM + ")", obj))
        if f.get("service_name") != '"Street Defect"':
            raise ValueError(f"unexpected service name {f.get('service_name')}")
        out[int(float(f["year"]))] = f
    return out


def derive(t, cid):
    if cid == "philly-pothole-repair-standard":
        ln = t.line_with(PAGE, "typically repairs potholes within")
        m = re.search(r"Department of Streets typically repairs potholes within (three business days)\.", ln)
        return (m.group(1) if m else None), "html.parser text of the service page"
    rows = table(t) if cid.startswith("philly-potholes-") else None
    if cid == "philly-potholes-repaired-within-standard-2015-2016":
        return float(rows["1 to 3 days"][1].rstrip("%")), "raw table line for 1 to 3 days, percent column"
    if cid == "philly-potholes-repaired-late-2015-2016":
        late = rows["Total"][0] - rows["1 to 3 days"][0]
        return late, f"raw table: total {rows['Total'][0]:,} minus {rows['1 to 3 days'][0]:,} on time"
    if cid == "philly-potholes-over-100-days-2015-2016":
        return rows["100+ days"][0], "raw table line for 100+ days"
    m = re.fullmatch(r"philly-potholes-filled-(fy\d{4})", cid)
    if m:
        j = t.joined(AUD)
        fy = re.search(r"Department filled ([\d,]+) potholes in FY2014 and that figure climbed to ([\d,]+) the "
                       r"following year\. The Department fixed slightly less potholes, ([\d,]+), in FY2016", j)
        return n(fy.group(("fy2014", "fy2015", "fy2016").index(m.group(1)) + 1)), "raw lines joined, Discussion"
    if cid == "philly-paving-goal":
        ln = t.line_with(AUD, "has an annual goal of paving")
        return int(re.search(r"annual goal of paving (\d+) miles", ln).group(1)), "raw line in the Discussion"
    if cid == "philly-miles-paved-fy2016":
        j = t.joined(AUD)
        return int(re.search(r"had paved \d+ and (\d+) miles each year, respectively", j).group(1)), \
            "raw lines joined, second of the two yearly figures"
    if cid == "philly-street-defects-reported-2015-2016":
        ln = t.line_with(AUD, "The initial data was made up of")
        return n(re.search(r"made up of ([\d,]+) street defects", ln).group(1)), "raw line in Methodology"
    counts, close = carto(t, COUNTS), carto(t, CLOSE)
    m = re.fullmatch(r"philly-311-street-defect-requests-(\d{4}|2026-to-date)", cid)
    if m:
        y = 2026 if m.group(1) == "2026-to-date" else int(m.group(1))
        cases = int(counts[y]["cases"])
        if int(close[y]["closed_cases"]) > cases:
            return None, f"closed cases exceed requests for {y}"
        return cases, f"regex row for {y} in the count response; closed count {close[y]['closed_cases']} not above it"
    m = re.fullmatch(r"philly-311-street-defect-(median|p90)-days-to-close-(\d{4})", cid)
    if m:
        row = close[int(m.group(2))]
        med, p90 = float(row["median_days"]), float(row["p90_days"])
        if med > p90:
            return None, "median above 90th percentile"
        v = med if m.group(1) == "median" else p90
        return round(v, 1), f"regex row for {m.group(2)}, {m.group(1)}_days {v:.4f} rounded to one decimal"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

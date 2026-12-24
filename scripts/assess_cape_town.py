#!/usr/bin/env python3
"""Assess behavior for Cape Town: re-derive every claim from its archive by a second path.

Extract read both infrastructure reports in pdftotext layout and reading-order modes, and the 2023
report one layout column at a time. This script reads `pdftotext -raw`, which prints the 2023 report's
columns in order and each sentence on a few short lines, and joins the lines after a known opening.
The city release is read through html.parser. The GOOD statement's archive is gzip-compressed, so it is
decompressed here and read through the same html.parser text class that assess_common uses.

Usage: python3 -I scripts/assess_cape_town.py [--root DIR] [--dry-run]
"""
import gzip
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import _Text, main  # noqa: E402

SLUG = "cape-town"
M25 = "cpt-mayors-infra-report-2025"
M23 = "cpt-mayors-infra-report-2023"
REL = "cpt-service-requests-news"
GOOD = "cpt-forgood-potholes"
GOOD_WHY = "a political party's reading of a city report that is not archived"
MAITLAND = "one study area, not the city, and the report gives no counts behind the percentage"
JUDGMENT = {
    "cpt-road-maintenance-backlog-2025": "an approximate estimate with no method or date given",
    "cpt-roads-requiring-resurfacing-km-2025": "a lower bound (over) with no survey or threshold given",
    "cpt-roads-resurfaced-km-2022-23-to-2024-25": "the period is taken from the page's note on its data, not stated with the figure",
    "cpt-maitland-pothole-defect-requests-change-2022": MAITLAND + "; the last year is taken to be 2022",
    "cpt-roads-stormwater-request-share-2023-24": "the release does not say whether the base is all requests or the top 20",
    "cpt-pothole-backlog-2021-good": GOOD_WHY,
    "cpt-pothole-report-threshold-2018-good": "a former official's account of an internal threshold",
    "cpt-roads-needing-preventative-maintenance-2021-good": GOOD_WHY,
}


def za(s):
    return int(s.replace(" ", ""))


def run_on(t, sid, start, n):
    """The `n` raw lines beginning with the first line that starts with `start`, joined by spaces."""
    ls = t.lines(sid)
    i = next(k for k, ln in enumerate(ls) if ln.startswith(start))
    return " ".join(ls[i:i + n])


def good_lines(t):
    if GOOD not in t.cache:
        p = _Text()
        p.feed(gzip.decompress((t.root / t.sources[GOOD]["archive"]).read_bytes()).decode("utf-8", "replace"))
        t.cache[GOOD] = [" ".join(x.split()).replace("’", "'") for x in p.parts if x.strip()]
    return t.cache[GOOD]


def derive(t, cid):
    if cid.startswith(("cpt-road-maintenance", "cpt-roads-requiring")):
        s = run_on(t, M25, "The City's road network faces a maintenance", 4)
        m = re.fullmatch(r"The City's road network faces a maintenance backlog of approximately R(\d+),(\d) billion, with "
                         r"over (\d[\d ]*\d) km of roads now requiring resurfacing\.", s)
        if not m:
            return None, f"raw lines changed: {s!r}"
        if cid.startswith("cpt-road-maintenance"):
            return float(f"{m.group(1)}.{m.group(2)}"), "raw lines: backlog of approximately R14,8 billion, comma read as decimal"
        return za(m.group(3)), "raw lines: over N km of roads now requiring resurfacing"
    if cid == "cpt-roads-resurfaced-km-2022-23-to-2024-25":
        ls = t.lines(M25)
        i = ls.index("of roads resurfaced,")
        if ls[i + 1] != "rehabilitated or resealed" or ls[i + 2] != "IDP midway review ǀ 16":
            return None, "raw lines around the figure changed"
        note = [k for k in range(i - 40, i) if ls[k] == "a three-year period from the 2022/23 to 2024/25 financial years."]
        if not note:
            return None, "the page's three-year note is not on the same page"
        return int(re.fullmatch(r"(\d+) km", ls[i - 1]).group(1)), "raw line 'N km' above 'of roads resurfaced,' on the page with the 2022/23 to 2024/25 note"
    if cid.startswith("cpt-maitland-"):
        s = run_on(t, M23, "Road maintenance issues consisting of potholes and", 7)
        m = re.search(r"accounting for (\d+)% of all transport service requests .* \(decreased by (\d+)% in the last year\)", s)
        if not m or "three years from 2020 to 2022 (see annexure G:4 for" not in t.lines(M23):
            return None, "raw Maitland passage or its period changed"
        return (int(m.group(1)) if cid.endswith("share-2020-2022") else int(m.group(2))), "raw lines of the Maitland passage"
    if cid == "cpt-c3-system-established":
        s = run_on(t, M23, "The C3 service request system, established", 2)
        return int(re.search(r"established in (\d{4}), is a system", s).group(1)), "raw lines: established in YYYY"
    if cid.startswith(("cpt-service-requests-2023-24", "cpt-roads-stormwater")):
        j = t.joined(REL)
        if "City of Cape Town" not in j or "1 August 2024" not in t.lines(REL):
            return None, "release no longer names the city or its date"
        if cid == "cpt-service-requests-2023-24":
            return za(re.search(r"From 1 July 2023 to 30 June 2024 a total of ([\d ]+) service requests", j).group(1).strip()), \
                "html.parser text: a total of N service requests"
        return int(re.search(r"Roads and Stormwater, including blocked stormwater infrastructure and potholes: (\d+)%", j)
                   .group(1)), "html.parser text: Roads and Stormwater ...: N%"
    if cid.endswith("-good"):
        ls = good_lines(t)
        j = " ".join(ls)
        if "Statement by Brett Herron, GOOD Secretary-General" not in j or "Cape Town" not in j:
            return None, "statement no longer names its author or the city"
        if cid == "cpt-pothole-backlog-2021-good":
            return za(re.search(r"a backlog of (\d{1,3}(?: \d{3})+) potholes", j).group(1)), "decompressed html.parser text"
        if cid == "cpt-pothole-report-threshold-2018-good":
            return int(re.search(r"never have more than (\d+) reports of potholes", j).group(1)), "decompressed html.parser text"
        if cid == "cpt-roads-needing-preventative-maintenance-2021-good":
            return int(re.search(r"and (\d+) km, or \d+%, of the road network", j).group(1)), "decompressed html.parser text"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

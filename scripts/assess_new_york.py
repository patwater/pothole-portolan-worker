#!/usr/bin/env python3
"""Assess behavior for New York: re-derive every claim from its archive by a second path.

Extract read the Comptroller audit pages and the catalog page through extract_common's regex
HTML stripper. This script reads them through html.parser, paragraph by paragraph, finds the one
paragraph that carries each figure by a short phrase, and takes the figure by its position among
the numbers in that sentence rather than by the full anchor pattern Extract used.

Usage: python3 -I scripts/assess_new_york.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "new-york"
TRK = "comptroller-pothole-tracking-audit"
REP = "comptroller-pothole-repair-audit"
PR = "nyc-street-pavement-rating"
JUDGMENT = {
    "nyc-potholes-repaired-fy2015": "the audit found duplicates in the repair list behind the MMR count",
    "nyc-potholes-repaired-local-fy2015": "the audit found duplicates in the repair list behind the MMR count",
    "nyc-potholes-repaired-arterial-fy2015": "the audit found duplicates in the repair list behind the MMR count",
    "nyc-bridge-pothole-repairs-fy2015": "a figure DOT gave the auditors, not published by DOT",
    "nyc-arterial-bridge-share-fy2015": "an approximate share as the audit states it",
    "nyc-local-pothole-avg-days-fy2014": "an MMR average the audit questioned",
    "nyc-local-pothole-avg-days-fy2015": "an MMR average the audit questioned",
    "nyc-potholes-repaired-fy2002": "the audit questioned the accuracy of the repair records behind the MMR figure",
    "nyc-pothole-sample-avg-days-fy2001": "an audit sample from three months, not a citywide measure",
}


def sentence(t, sid, phrase):
    para = next(p for p in t.lines(sid) if phrase in p)
    return next(s for s in re.split(r"(?<=[.)])\s+(?=[A-Z(])", para) if phrase in s)


def numbers(s):
    return [float(x.replace(",", "")) if "." in x else int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*(?:\.\d+)?", s)]


def derive(t, cid):
    if cid in ("nyc-potholes-repaired-fy2015", "nyc-potholes-repaired-local-fy2015", "nyc-potholes-repaired-arterial-fy2015"):
        a = numbers(sentence(t, TRK, "potholes Citywide during Fiscal Year 2015"))
        b = numbers(sentence(t, TRK, "These potholes included"))
        total, (local, arterial) = a[0], b[:2]
        if local + arterial != total:
            return None, "local and arterial counts do not sum to the citywide count"
        got = {"fy2015": total, "local-fy2015": local, "arterial-fy2015": arterial}[cid.split("repaired-", 1)[1]]
        return got, "html.parser paragraph: citywide count, then local and arterial counts, which sum to it"
    if cid == "nyc-bridge-pothole-repairs-fy2015":
        return numbers(sentence(t, TRK, "bridge pothole repairs were completed"))[2], "html.parser sentence: third number"
    if cid == "nyc-arterial-bridge-share-fy2015":
        return numbers(sentence(t, TRK, "accounted for about"))[0], "html.parser sentence: first number"
    if cid in ("nyc-local-pothole-avg-days-fy2014", "nyc-local-pothole-avg-days-fy2015"):
        s = sentence(t, TRK, "it took an average of")
        if "both Fiscal Years 2014 and 2015" not in s:
            return None, "sentence no longer covers both years"
        return numbers(s)[0], "html.parser sentence: one average for both fiscal years"
    if cid in ("nyc-street-potholes-16-30-days-fy2015", "nyc-street-potholes-over-30-days-fy2015"):
        s = sentence(t, TRK, "repaired in 16 to 30 days")
        n = numbers(s)
        if n[1:3] != [16, 30]:
            return None, "sentence no longer reads 16 to 30 days after the first share"
        return (n[0] if "16-30" in cid else n[3]), "html.parser sentence: share in 16 to 30 days, then share over 30 days"
    if cid == "nyc-pothole-repair-goal-days-2016":
        return numbers(sentence(t, TRK, "stated goal is to repair"))[0], "html.parser sentence"
    if cid == "nyc-pothole-liability-window-days":
        s = sentence(t, TRK, "shielded from civil actions")
        return numbers(s)[-1], "html.parser sentence: the day count after the code section"
    if cid == "nyc-potholes-repaired-fy2002":
        s = sentence(t, REP, "potholes citywide")
        return next(x for x in numbers(s) if x > 10000), "html.parser sentence: the citywide count"
    if cid == "nyc-pothole-informal-standard-2002":
        return numbers(sentence(t, REP, "informal standard"))[0], "html.parser sentence"
    if cid == "nyc-pothole-sample-avg-days-fy2001":
        n = numbers(sentence(t, REP, "we took a sample of"))
        if n[0] != 1788 or n[1] + 14 != n[0]:
            return None, "sample and completed counts do not leave 14 open"
        return n[3], "html.parser sentence: sample, completed, share, average days"
    if cid in ("nyc-pavement-rating-good-min", "nyc-pavement-rating-poor-max"):
        s = t.line_with(PR, "Ratings are based on a scale from 1 to 10")
        num = r"(\d+(?:\.\d+)?)"
        good = int(float(re.search(rf"Good \(%\) - ratings of {num}", s).group(1)))
        poor = int(float(re.search(rf"Poor \(%\) - ratings of {num} to {num}", s).group(2)))
        return (good if cid.endswith("good-min") else poor), "html.parser text of the catalog description"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

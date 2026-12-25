#!/usr/bin/env python3
"""Assess behavior for Taipei: re-derive every claim from its archive by a second path.

Extract read the two OpenDocument tables with ElementTree, row by row. This script reads content.xml
as a string instead: tags are replaced by line breaks with a regular expression, and each figure is
found by position, as the lines that follow a request type's name (first stage, then second stage).
The numbers are pulled with a different pattern from Extract's (any number before 小時內 or 日內).

The two first-stage limits of the current table are supported: the city's own legal publication, read
the same way twice, with plain wording. The two second-stage limits stay provisional because 回復 can
mean a reply or a restoration, and the earlier table's row stays provisional because it is an earlier,
undated version. Neither table states its effective date; the caveats say so.

Usage: python3 -I scripts/assess_taipei.py [--root DIR] [--dry-run]
"""
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "taipei"
CUR = "tpe-1999-time-limits"
OLD = "tpe-1999-time-limits-old"
STAGE2 = "回復 in the second stage can mean a reply to the reporter or a restoration of the road, and the table does not say which"
JUDGMENT = {"tpe-pothole-second-stage-limit": STAGE2,
            "tpe-road-subsidence-second-stage-limit": STAGE2,
            "tpe-earlier-narrow-road-pothole-repair-limit": ("an earlier, undated version of the rules, superseded on the evidence of file numbers and file "
                                                             "properties only")}
_LINES = {}


def lines(t, source_id):
    if source_id not in _LINES:
        xml = zipfile.ZipFile(t.root / t.sources[source_id]["archive"]).read("content.xml").decode("utf-8")
        text = re.sub(r"</text:p>|</table:table-cell>", "\n", xml)
        text = re.sub(r"<[^>]+>", "", text)
        _LINES[source_id] = [x.strip() for x in text.splitlines() if x.strip()]
    return _LINES[source_id]


def after(t, source_id, item, dept, office):
    """The two lines after a request type's name, once its department and office lines precede it."""
    ls = lines(t, source_id)
    hits = [i for i, x in enumerate(ls) if x == item and ls[i - 2:i] == [dept, office]]
    if len(hits) != 1:
        raise ValueError(f"{item}: {len(hits)} matches")
    i = hits[0]
    return ls[i + 1], ls[i + 2]


def hours(cell):
    return [int(x) for x in re.findall(r"(\d+)小時內", cell)]


def days(cell):
    return [int(x) for x in re.findall(r"(\d+)日內", cell)]


def derive(t, cid):
    if cid.startswith("tpe-pothole-"):
        s1, s2 = after(t, CUR, "市區道路坑洞處理", "工務局", "新工處")
        if cid == "tpe-pothole-arrival-limit":
            if "到達現場" not in s1:
                return None, f"no arrival wording in {s1!r}"
            return hours(s1)[0], f"content.xml lines: first number before 小時內 in {s1!r}"
        if cid == "tpe-pothole-emergency-repair-limit":
            if "緊急修復" not in s1:
                return None, f"no emergency repair wording in {s1!r}"
            return hours(s1)[1], f"content.xml lines: second number before 小時內 in {s1!r}"
        if cid == "tpe-pothole-second-stage-limit":
            return days(s2)[0], f"content.xml lines: number before 日內 in {s2!r}"
    if cid == "tpe-road-subsidence-second-stage-limit":
        s1, s2 = after(t, CUR, "路面下陷掏空", "工務局", "新工處")
        if s1 != "無":
            return None, f"first stage is {s1!r}, not none"
        return days(s2)[0], f"content.xml lines: 路面下陷掏空, first stage 無, number before 日內 in {s2!r}"
    if cid == "tpe-earlier-narrow-road-pothole-repair-limit":
        s1, _ = after(t, OLD, "8公尺以下市區道路坑洞處理", "民政局", "各區公所")
        h = hours(s1)
        if len(h) != 1 or "緊急修復" not in s1:
            return None, f"first stage not a single emergency repair limit: {s1!r}"
        return h[0], f"content.xml lines of the earlier table: 民政局, 各區公所, then {s1!r}"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

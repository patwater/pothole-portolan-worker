#!/usr/bin/env python3
"""Assess behavior for Edmonton: re-derive every claim from its archive by a second path.

Extract read each page as regex-flattened text with anchored patterns. This script reads the pages
through html.parser, finds the line that holds each figure by a short needle and takes the number
from that line alone, checking first that each page still names the City of Edmonton.

Usage: python3 -I scripts/assess_edmonton.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "edmonton"
STORY = "edm-new-pothole-tool"
CLAIMS_PAGE = "edm-pothole-damage-claims"
REPAIRS = "edm-roadway-repair-types"
OPEN311 = "edm-311-open-data"

JUDGMENT = {
    "edm-asphalt-road-maintenance-budget-2025": "the year is read from the story's posting date; a budget, not spending",
    "edm-potholes-filled-2024": "a figure quoted from a staff member in a city story, not a report",
    "edm-311-pothole-reports-2024": "a figure from a city story, before duplicates are removed",
    "edm-311-pothole-notifications-2025-to-may-4": "a part-year count whose year is read from the posting date",
    "edm-potholes-repaired-2025-to-may-4": "a part-year count whose year is read from the posting date",
    "edm-paved-streets-alleys-km": "a round figure; centreline or lane length not stated",
    "edm-potholes-filled-2019": "a rounded lower bound",
    "edm-damage-claims-valid-share-2018": "an upper bound with no count of claims",
    "edm-gravel-road-repair-service-level-days": "a stated range, value at its low end",
    "edm-311-inquiries-yearly-all-types": "an approximate, undated figure for every request type",
}


def n(s):
    return int(s.replace(",", ""))


def line(t, sid, needle):
    if "Edmonton" not in t.joined(sid):
        raise ValueError(f"{sid} no longer names Edmonton")
    return t.line_with(sid, needle)


def derive(t, cid):
    if cid == "edm-asphalt-road-maintenance-budget-2025":
        if "Posted on May 21, 2025" not in t.joined(STORY):
            return None, "posting date changed"
        ln = line(t, STORY, "for asphalt road maintenance")
        return float(re.search(r"\$([\d.]+) million", ln).group(1)), "html.parser line: $N million this year"
    if cid == "edm-potholes-filled-2024":
        ln = line(t, STORY, "potholes in 2024")
        return n(re.search(r"filled ([\d,]+) potholes in 2024", ln).group(1)), "html.parser line with the quote"
    if cid == "edm-311-pothole-reports-2024":
        ln = line(t, STORY, "reports of potholes")
        return n(re.search(r"received ([\d,]+) reports of potholes", ln).group(1)), "html.parser line"
    if cid == "edm-311-pothole-reports-duplicate-share-2024":
        ln = line(t, STORY, "were duplicates last year")
        return int(re.search(r"If (\d+) per cent were duplicates", ln).group(1)), "html.parser line: the quoted repeat"
    if cid in ("edm-311-pothole-notifications-2025-to-may-4", "edm-potholes-repaired-2025-to-may-4"):
        ln = line(t, STORY, "as of May 4")
        m = re.search(r"received ([\d,]+) pothole notifications and repaired ([\d,]+) potholes", ln)
        return n(m.group(1 if "notifications" in cid else 2)), "html.parser line: received N ... and repaired M"
    if cid == "edm-paved-streets-alleys-km":
        ln = line(t, STORY, "kilometres of paved streets and alleys")
        return n(re.search(r"([\d,]+) kilometres of paved", ln).group(1)), "html.parser line"
    if cid == "edm-potholes-filled-2019":
        ln = line(t, CLAIMS_PAGE, "potholes in 2019")
        return n(re.search(r"over ([\d,]+) potholes", ln).group(1)), "html.parser line: over N potholes in 2019"
    if cid == "edm-damage-claims-valid-share-2018":
        ln = line(t, CLAIMS_PAGE, "submitted claims in 2018")
        return int(re.search(r"less than (\d+)%", ln).group(1)), "html.parser line: less than N%"
    if cid == "edm-damage-claim-notice-days":
        ln = line(t, CLAIMS_PAGE, "Written notice of the incident")
        return int(re.search(r"\((\d+)\) days", ln).group(1)), "html.parser line: thirty (N) days"
    if cid == "edm-gravel-road-repair-service-level-days":
        ln = line(t, REPAIRS, "service level of")
        return int(re.search(r"service level of (\d+)-\d+ days", ln).group(1)), "html.parser line, low end of range"
    if cid == "edm-311-inquiries-yearly-all-types":
        ln = line(t, OPEN311, "inquiries a year")
        return n(re.search(r"approximately ([\d,]+) inquiries", ln).group(1)), "html.parser line"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

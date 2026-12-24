#!/usr/bin/env python3
"""Extract behavior for Baltimore: derive claims from archived copies in sources/.

Baltimore's archive is thin. Of nine listed sources, five were fetched, and only one holds a
Baltimore figure that a claim can carry:

- The Build Better Bmore Spring Service Sprint story map (ArcGIS StoryMaps, April 13, 2023). Its
  text lives in the page's embedded JSON, not its visible HTML, so this script reads the JSON text
  nodes. It gives the sprint's 90-day targets: potholes to repair and lane miles to resurface.

What is not used:
- The two catalog.data.gov records filed as Baltimore (bal-311-potholes-historical and
  bal-perf-metrics-pothole) are the City of Chicago's datasets: their titles, publisher text and
  descriptions name Chicago and its transportation department. Nothing is taken from them, and the
  script stops if either one stops naming Chicago, so the choice is revisited.
- The two Repave Baltimore pages describe how the transportation department plans paving and what
  residents can expect, with no figure.
- The Baltimore Banner story is journalism, a lead only (lane miles planned for 2026, potholes filled
  in 2025 and 2026, a pavement condition index more than ten years old and due to be updated).
- The live 311 layer and both Comptroller audits were refused under robots.txt (HTTP 403).

Run with: python3 -I scripts/extract_baltimore.py [--root DIR]
"""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "baltimore"
SPRINT = "bal-sprint-storymap"
SPRINT_DOC = "the City of Baltimore's Build Better Bmore Spring Service Sprint story map (ArcGIS StoryMaps)"


def story_text(path):
    """The story map's text nodes, from the JSON embedded in the page, joined with whitespace collapsed."""
    raw = path.read_text(encoding="utf-8", errors="replace")
    parts = []
    for t in re.findall(r'"text":"((?:[^"\\]|\\.)*)"', raw):
        t = html.unescape(re.sub(r"<[^>]+>", " ", json.loads('"' + t + '"')))
        parts.append(t)
    return re.sub(r"\s+", " ", " ".join(parts)).replace("’", "'").replace("“", '"').replace("”", '"')


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # Misfiled catalog records: Chicago's, not Baltimore's. Stop if that changes.
    for sid in ("bal-311-potholes-historical", "bal-perf-metrics-pothole"):
        a = led.arc(sid)
        if "City of Chicago" not in a.flat or "Baltimore" in a.flat:
            raise ExtractError(f"{sid} no longer reads as a Chicago record; review it for Baltimore figures")

    s = led.arc(SPRINT)
    text = story_text(s.path)
    if "Baltimore" not in text or "Mayor Scott" not in text:
        raise ExtractError("story map text does not name Baltimore and its mayor")
    m = re.search(r"On April 13, 2023, Mayor Scott announced the #BuildBmoreBetter Spring Service Sprint, a (\d+) day "
                  r"intensive effort to: Repair ([\d,]+) potholes Remove [\d,]+ graffiti markings Resurface (\d+) miles of "
                  r"road", text)
    if not m:
        raise ExtractError("sprint overview anchor not found")
    days, holes, miles = num(m.group(1)), num(m.group(2)), num(m.group(3))
    lm = re.search(r"committed to (\d+) lane-miles of road resurfacing in the next (\d+) days", text)
    if not lm or num(lm.group(1)) != miles or num(lm.group(2)) != days:
        raise ExtractError("resurfacing section does not restate the overview's target")
    if "TRM-Potholes" not in text or "TRM-Pickup Pothole" not in text:
        raise ExtractError("pothole request types not named")
    claims.append(led.base(
        SPRINT, id="bal-sprint-pothole-target-2023",
        statement=f"Baltimore's spring 2023 service sprint, announced on April 13, 2023, set a target to repair "
                  f"{holes:,} potholes in {days} days.",
        value=holes, unit="potholes (target)", period="2023 (90 days from April 13)", kind="policy",
        method=f"Read from the overview of {SPRINT_DOC}, from the text in the page's embedded JSON.",
        confidence="provisional",
        caveats="A target, not a count of repairs made. The archived story map shows a map of pothole requests but no "
                "total of potholes repaired, so whether the target was met is not known from it. Its pothole map counts "
                "resident requests (TRM-Potholes) and potholes the department spotted itself (TRM-Pickup Pothole)."))
    claims.append(led.base(
        SPRINT, id="bal-sprint-resurfacing-target-2023",
        statement=f"Baltimore's spring 2023 service sprint committed to resurfacing {miles} lane miles of road in {days} "
                  "days, from April 13, 2023.",
        value=miles, unit="lane miles (target)", period="2023 (90 days from April 13)", kind="policy",
        method=f"Read from the overview and the road resurfacing section of {SPRINT_DOC}, which agree.",
        confidence="provisional",
        caveats="A target, not work done. The overview says miles of road and the resurfacing section lane miles; "
                "the section's lane-mile wording is used. A lane mile is one lane of road one mile long."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

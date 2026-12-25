#!/usr/bin/env python3
"""Extract behavior for Taipei: derive claims from archived copies in sources/.

What is used (sources in Chinese; methods give the original wording):
- The table of dispatch items and processing time limits for the 1999 Taipei citizen hotline
  (「1999臺北市民當家熱線」派工項目及處理時限表), laws.gov.taipei file 0000172469. For each request type
  it names the responsible department (一級機關) and executing office (執行機關) and two time limits: a
  first stage (第一階段, reaching the site and an emergency or initial fix) and a second stage (第二階段,
  completing 回復 and logging in the system). The urban road pothole row (市區道路坑洞處理) and the road
  subsidence row (路面下陷掏空) are read.
- An earlier version of the same table, file 0000162625, which split road potholes by road width: roads
  over 8 metres to the Public Works Department's New Construction Office, roads of 8 metres and under to
  the district offices under the Civil Affairs Department. Its rows are read for how the rule changed,
  and its over-8-metre row is cross-checked against the current table.

Both files are OpenDocument text (.odt, archived with a .bin suffix); they are read here with the
standard library (zipfile and ElementTree on content.xml), table row by table row. Neither file states
its own effective date. Its file properties, which are not an official date, put the first in January
2016 and the second in May 2015; the ordering of the two follows those and the file numbers, and is
said to be uncertain in each caveat.

What is not used: the Research, Development and Evaluation Commission's home page (rdec.gov.taipei)
names the 1999 hotline among its services and lists awards, but gives no count of reports, of potholes,
or of how often the time limits are met. It is checked only for the hotline's name.

Run with: python3 -I scripts/extract_taipei.py [--root DIR]
"""
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, html_text, run  # noqa: E402

SLUG = "taipei"
CUR = "tpe-1999-time-limits"
OLD = "tpe-1999-time-limits-old"
RDEC = "tpe-rdec"
TITLE = "附件：「1999臺北市民當家熱線」派工項目及處理時限表"
NS = {"table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
      "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0"}
CUR_DOC = ("the Taipei City Government's table of dispatch items and processing time limits for the 1999 citizen "
           "hotline (「1999臺北市民當家熱線」派工項目及處理時限表), laws.gov.taipei file 0000172469")
OLD_DOC = "the earlier version of the same table, laws.gov.taipei file 0000162625"
UNDATED = ("The table states no effective date. That file 0000172469 is the current version and 0000162625 the earlier "
           "one is read from the file numbers and the files' own properties (January 2016 and May 2015), not from any "
           "statement in the documents.")
STAGE2 = ("The second stage reads 完成回復及系統登錄; 回復 can mean a reply to the person who reported or restoration of "
          "the road, and the table does not say which.")
TARGET = "A time limit set in the hotline's rules, not a measured time; no record of how often it is met was found."


def odt_rows(path):
    """The rows of every table in an .odt file, each row a list of cell texts (paragraphs joined)."""
    t, p = "{%s}" % NS["table"], "{%s}p" % NS["text"]
    try:
        root = ET.fromstring(zipfile.ZipFile(path).read("content.xml"))
    except (zipfile.BadZipFile, KeyError, ET.ParseError) as exc:
        raise ExtractError(f"cannot read {path} as OpenDocument text: {exc}")
    paras = [("".join(x.itertext())).strip() for x in root.iter(p)]
    rows = [["".join("".join(q.itertext()) for q in c.iter(p)).strip() for c in r if c.tag == t + "table-cell"]
            for r in root.iter(t + "table-row")]
    return paras, rows


class Table:
    def __init__(self, led, source_id):
        s = led.sources[source_id]
        if s.get("status") != "fetched":
            raise ExtractError(f"source {source_id} is not fetched")
        self.paras, self.rows = odt_rows(Path(led.root) / s["archive"])
        if TITLE not in self.paras:
            raise ExtractError(f"{source_id}: title not found")
        head = next((r for r in self.rows if r and r[0] == "項目"), None)
        if head is None or head[3:5] != ["通報項目", "處理時限"]:
            raise ExtractError(f"{source_id}: header row not as expected: {head}")
        if not any(r[:2] == ["第一階段", "第二階段"] for r in self.rows):
            raise ExtractError(f"{source_id}: stage header not found")
        self.id = source_id

    def row(self, item):
        hits = [r for r in self.rows if len(r) == 6 and r[0].isdigit() and r[3] == item]
        if len(hits) != 1:
            raise ExtractError(f"{self.id}: expected one row for {item}, found {len(hits)}")
        return hits[0]


def first_stage(cell, what):
    m = re.fullmatch(r"(?:(\d+)小時內到達現場、)?(\d+)小時內完成緊急修復處理及登錄", cell)
    if not m:
        raise ExtractError(f"first stage not as expected for {what}: {cell!r}")
    return (int(m.group(1)) if m.group(1) else None), int(m.group(2))


def second_stage(cell, what):
    m = re.fullmatch(r"(\d+)日內完成回復及系統登錄", cell)
    if not m:
        raise ExtractError(f"second stage not as expected for {what}: {cell!r}")
    return int(m.group(1))


def build(root):
    led = Ledger(root, SLUG)
    cur, old = Table(led, CUR), Table(led, OLD)

    r = cur.row("市區道路坑洞處理")
    if r[1:3] != ["工務局", "新工處"]:
        raise ExtractError(f"pothole row agencies not as expected: {r[1:3]}")
    arrive, fix = first_stage(r[4], "pothole first stage")
    reply = second_stage(r[5], "pothole second stage")

    # Cross-check: the earlier table's row for roads over 8 metres has the same office and limits.
    w = old.row("超過8米市區道路坑洞處理")
    if w[1:3] != r[1:3] or first_stage(w[4], "earlier wide-road row") != (arrive, fix) or \
            second_stage(w[5], "earlier wide-road row") != reply:
        raise ExtractError(f"earlier over-8-metre row differs from the current pothole row: {w}")
    n = old.row("8公尺以下市區道路坑洞處理")
    if n[1:3] != ["民政局", "各區公所"]:
        raise ExtractError(f"earlier narrow-road row agencies not as expected: {n[1:3]}")
    n_arrive, n_fix = first_stage(n[4], "earlier narrow-road first stage")
    if n_arrive is not None:
        raise ExtractError("earlier narrow-road row unexpectedly sets an arrival time")
    n_reply = second_stage(n[5], "earlier narrow-road second stage")
    if any("8公尺以下" in x[3] or "超過8" in x[3] for x in cur.rows if len(x) == 6):
        raise ExtractError("current table unexpectedly still splits rows by road width")

    s = cur.row("路面下陷掏空")
    if s[1:3] != ["工務局", "新工處"] or s[4] != "無":
        raise ExtractError(f"subsidence row not as expected: {s}")
    sub = second_stage(s[5], "subsidence second stage")

    rdec = Path(root) / led.sources[RDEC]["archive"]
    if "1999臺北市民當家熱線" not in html_text(rdec.read_bytes()):
        raise ExtractError("the commission's page does not name the 1999 hotline")

    period = "undated table, current version (file 0000172469)"
    base = dict(period=period, kind="policy", confidence="provisional")
    claims = [
        led.base(CUR, id="tpe-pothole-arrival-limit",
                 statement=f"Taipei's 1999 hotline rules give the Public Works Department's New Construction Office "
                           f"{arrive} hour to reach the site of a reported urban road pothole.",
                 value=arrive, unit="hours (time limit to reach the site)", **base,
                 method=f"Read from {CUR_DOC}: the row 市區道路坑洞處理 (urban road pothole), department 工務局, office "
                        f"新工處, first stage {r[4]}. The earlier version's row for roads over 8 metres gives the same.",
                 caveats=TARGET + " " + UNDATED),
        led.base(CUR, id="tpe-pothole-emergency-repair-limit",
                 statement=f"Taipei's 1999 hotline rules give the New Construction Office {fix} hours to complete an "
                           "emergency repair of a reported urban road pothole and log it.",
                 value=fix, unit="hours (time limit to complete an emergency repair)", **base,
                 method=f"Read from {CUR_DOC}: the same row, first stage {r[4]} (緊急修復, emergency repair). The "
                        "earlier version's row for roads over 8 metres gives the same.",
                 caveats=TARGET + " An emergency repair is a first-stage fix, not the permanent one. " + UNDATED),
        led.base(CUR, id="tpe-pothole-second-stage-limit",
                 statement=f"Taipei's 1999 hotline rules give the New Construction Office {reply} days to complete the "
                           "second stage for a reported urban road pothole and log it in the system.",
                 value=reply, unit="days (time limit for the second stage)", **base,
                 method=f"Read from {CUR_DOC}: the same row, second stage {r[5]}.",
                 caveats=TARGET + " " + STAGE2 + " " + UNDATED),
        led.base(CUR, id="tpe-road-subsidence-second-stage-limit",
                 statement=f"Taipei's 1999 hotline rules give the New Construction Office {sub} days to complete the "
                           "second stage for a reported road subsidence or cavity, with no first-stage limit.",
                 value=sub, unit="days (time limit for the second stage)", **base,
                 method=f"Read from {CUR_DOC}: the row 路面下陷掏空 (road surface subsidence or hollowing), first stage "
                        f"無 (none), second stage {s[5]}.",
                 caveats=TARGET + " Subsidence is a separate request type from potholes. " + STAGE2 + " " + UNDATED),
        led.base(OLD, id="tpe-earlier-narrow-road-pothole-repair-limit",
                 statement=f"An earlier version of Taipei's 1999 hotline rules gave the district offices {n_fix} hours "
                           "to complete an emergency repair of a reported pothole on a road 8 metres wide or narrower.",
                 value=n_fix, unit="hours (time limit to complete an emergency repair)",
                 period="undated table, earlier version (file 0000162625)", kind="policy", confidence="provisional",
                 method=f"Read from {OLD_DOC}: the row 8公尺以下市區道路坑洞處理 (urban road potholes, 8 metres and "
                        f"under), department 民政局 (Civil Affairs), office 各區公所 (district offices), first stage "
                        f"{n[4]}, second stage {n[5]}; no arrival limit is set for this row.",
                 caveats="The current table has no road-width split and assigns all urban road potholes to the New "
                         f"Construction Office; the earlier one set the same {n_reply}-day second stage for narrow "
                         "roads. " + TARGET + " " + UNDATED),
    ]
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

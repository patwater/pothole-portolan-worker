#!/usr/bin/env python3
"""Extract behavior for Wellington (Wellington City Council): derive claims from archived copies in sources/.

Seven of the ten listed sources could not be fetched: every page on wellington.govt.nz and the 2020
combined report on transportprojects.org.nz were refused because the sites' robots.txt returned HTTP 403.
So none of the council's annual reports, its long-term plan or its road maintenance pages, which would carry
New Zealand's mandatory road measures (smooth travel exposure and the share of requests answered in time),
is archived. Three national or secondary sources remain:

- Figure.NZ's chart of Wellington City Council's roading income and expenditure, from Stats NZ's Local
  Authority Financial Statistics. Its data table gives total operating expenditure on roading by year ended
  June; the values are also embedded in the page's chart data, which is used as a cross-check.
- The Office of the Auditor-General's 2014 report on water and roads, whose case study gives the council's
  own estimate of how fast its assets were decaying, and its 2023 insights report, which gives the national
  ratio of roading renewals to depreciation. The national ratio is written as context and is labelled as
  covering all councils, not Wellington.

Run with: python3 -I scripts/extract_wellington.py [--root DIR]
"""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "wellington"
FIG = "wellington-figurenz-roading"
OAG14 = "wellington-oag-water-and-roads-2014"
OAG23 = "wellington-oag-insights-local-govt-2023"
YEARS = (2015, 2023, 2024, 2025)


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    f = led.arc(FIG)
    f.require(r"Income and expenditure on roading by Wellington City Council, New Zealand", "title")
    f.require(r"Year ended June 2003.2025, NZD thousands", "unit and years")
    f.require(r"Provider: Stats NZ", "provider")
    f.require(r"For the two units with unavailable data for the 2024 year, imputed values were derived", "2024 imputation")
    f.require(r"Roading: Includes maintenance of gravel and tar-sealed roadways, bridges, cycle lanes, verges, and "
              r"footpaths\.", "roading definition")
    embedded = html.unescape(f.path.read_text(encoding="utf-8"))
    chart = {int(y): int(v) for v, y in re.findall(
        r'\{"value":(\d+),"Cell X":\d+,"Cell Y":\d+,"Year ended June":"(\d{4})","Income and expenditure item":'
        r'"Total operating expenditure","Activity":"Roading","Local authority":"Wellington City Council"', embedded)}
    for y in YEARS:
        v = num(f.get(rf"\b{y} Total operating expenditure ([\d,]+)", f"{y} operating expenditure"))
        if chart.get(y) != v:
            raise ExtractError(f"{y}: table gives {v}, chart data gives {chart.get(y)}")
        claims.append(led.base(
            FIG, id=f"wlg-roading-opex-{y}",
            statement=f"Wellington City Council's total operating expenditure on roading was {v:,} thousand New Zealand "
                      f"dollars in the year ended June {y}, in Stats NZ's local authority financial statistics as "
                      "charted by Figure.NZ.",
            value=v, unit="thousand New Zealand dollars", period=f"year ended June {y}", kind="spending",
            method=f"Read from the data table of the Figure.NZ chart: '{y} Total operating expenditure {v:,}' (NZD "
                   "thousands); the chart's embedded data gives the same value.",
            confidence="provisional",
            caveats="Stats NZ's figures, compiled from the council's census return and annual report, as republished by "
                    "Figure.NZ, not read from the council's own accounts. Operating expenditure only, not capital "
                    "renewal. Stats NZ's roading activity also covers bridges, cycle lanes, verges and footpaths, and "
                    "the figures are in dollars of each year, not adjusted for inflation." +
                    (" Stats NZ notes that two councils' figures for the June 2024 year were imputed from their annual "
                     "plans; the page does not say which." if y == 2024 else "")))

    o = led.arc(OAG14)
    o.require(r"Water and roads: Funding and management challenges", "2014 title")
    m = o.get(r"Wellington City Council estimates that its assets are decaying at a rate of \$(\d+) million each week",
              "decay rate")
    claims.append(led.base(
        OAG14, id="wlg-asset-decay-per-week-2014",
        statement=f"Wellington City Council estimated that its assets were decaying at a rate of {m} million New Zealand "
                  "dollars each week, in a case study in the Auditor-General's 2014 report on water and roads.",
        value=int(m), unit="million New Zealand dollars per week", period="2014 (date of the report)", kind="backlog",
        method="Read from case study 8 of the report: 'Wellington City Council estimates that its assets are decaying "
               "at a rate of $... million each week'.",
        confidence="provisional",
        caveats="The council's own round estimate for all of its assets, not roads alone, quoted by the Auditor-General "
                "without a method. More than ten years old."))

    a = led.arc(OAG23)
    a.require(r"Insights into local government: 2023", "2023 title")
    peak, now = a.groups(r"Renewals in roading infrastructure peaked at (\d+)% of depreciation in 2017/18 and declined "
                         r"to (\d+)% in 2022/23", "roading renewals ratio")
    a.require(r"the steep decline in 2022/23 is related to councils updating their depreciation estimates in 2022/23, "
              r"rather than any decrease in renewals", "auditor's explanation")
    claims.append(led.base(
        OAG23, id="wlg-nz-roading-renewals-ratio-2022-23",
        statement=f"Across New Zealand's councils, renewals of roading infrastructure were {now} percent of depreciation "
                  f"in 2022/23, down from a peak of {peak} percent in 2017/18, according to the Auditor-General.",
        value=int(now), unit="percent of depreciation (all New Zealand councils)", period="2022/23", kind="backlog",
        method="Read from paragraph 4.40 of the Auditor-General's Insights into local government: 2023.",
        confidence="provisional",
        caveats="A national figure for all councils, not for Wellington City Council. The Auditor-General attributes "
                "the fall in 2022/23 to councils revising their depreciation estimates rather than to lower renewal "
                "spending."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

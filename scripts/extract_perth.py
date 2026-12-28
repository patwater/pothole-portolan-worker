#!/usr/bin/env python3
"""Extract behavior for Perth (the City of Perth local government): derive claims from archived copies in sources/.

Three kinds of record carry numbers.

- The City of Perth's own documents: the street maintenance page (how often roads are inspected for
  condition), the 2025/26 annual budget and the 2026/27 budget in the minutes of the special council meeting
  of 22 July 2026 (the renewal line for the roads network and the capital line for road infrastructure), and
  the 2024/25 annual report (the statutory asset ratios, which cover all of the City's assets).
- The Western Australian Local Government Association's (WALGA) annual Report on Local Government Road Assets
  and Expenditure, 2023-24 and 2024-25 editions, whose Appendix 9 gives a row for each metropolitan council:
  the "state of the road asset" (written down value over replacement value), sealed road sustainability,
  preservation performance, expenditure by work category, the expenditure required to keep roads at their
  current standard, and the average age of sealed pavement. The report says the state of the road asset is
  computed from road ages and unit costs, so it is an accounting measure of consumed life, not a survey; it
  is written as backlog, never as measured condition.

Not written: the 2016 Corporate Asset Management Plan rates roads on a 1 to 5 condition scale in a pie chart
whose slice labels are not in the text layer, so the shares cannot be tied to grades; the state's financial
ratios page is a guideline with no council figures; the 2024/25 report card has no road figures; network
lengths differ between the street maintenance page, the annual report and WALGA and are not claims.

Run with: python3 -I scripts/extract_perth.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "perth"
PAGE = "perth-street-maintenance"
BUD25 = "perth-budget-2025-26"
SCM26 = "perth-scm-minutes-2026-07-22"
AR25 = "perth-annual-report-2024-25"
WALGA = {"2024-25": "perth-walga-road-assets-2024-25", "2023-24": "perth-walga-road-assets-2023-24"}
N = r"([\d,]+)"
WALGA_CAVEAT = ("Figures the City of Perth reported to WALGA's annual survey of local governments, as compiled by the "
                "association; not a City publication. WALGA covers sealed roads in built-up areas for this council.")
RATIO_CAVEAT = ("A statutory ratio for all of the City's depreciable assets (buildings, parks, lighting and others as "
                "well as roads), not for roads alone. It is computed from book values and depreciation, not from a "
                "condition survey.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- City street maintenance page: inspection cycle ------------------------------------------
    p = led.arc(PAGE)
    p.require(r"Most roads within the city are managed and maintained by the City of Perth", "scope")
    word = p.get(r"The City undertakes condition inspections of roads every (\w+) years", "road inspection cycle")
    years = {"two": 2, "three": 3, "four": 4, "five": 5}[word]
    claims.append(led.base(
        PAGE, id="perth-road-inspection-cycle",
        statement=f"The City of Perth says it undertakes condition inspections of its roads every {years} years "
                  f"('every {word} years'), on its street maintenance page.",
        value=years, unit="years between road condition inspections", period="stated December 2026", kind="policy",
        method="Read from the Roads paragraph of the street maintenance page: 'The City undertakes condition "
               "inspections of roads every ... years'.",
        confidence="provisional",
        caveats="A stated cycle; the page does not publish the inspection results, the rating method or when the last "
                "inspection was made. Freeways and some main roads in the city are Main Roads WA's, not the City's."))

    # ---- Budgets: renewal line and capital acquisitions for road infrastructure --------------------
    b = led.arc(BUD25)
    b.require(r"City of Perth Annual Budget 2025/26", "2025/26 title")
    r25 = num(b.get(r"Asset Renewal - Roads Network Renewal " + N, "2025/26 roads renewal"))
    s = led.arc(SCM26)
    s.require(r"Adoption of the Annual Budget 2026/27", "2026/27 adoption item")
    r26 = num(s.get(r"Table 5 \(A\) - Capital Renewal Program 2026/27:.{0,200}?Asset Renewal - Roads Network Renewal " + N,
                    "2026/27 roads renewal"))
    for cid, v, yr, src, where in (("perth-roads-renewal-budget-2025-26", r25, "2025/26", BUD25, "the 2025/26 annual budget"),
                                   ("perth-roads-renewal-budget-2026-27", r26, "2026/27", SCM26,
                                    "the 2026/27 annual budget adopted at the special council meeting of 22 July 2026")):
        claims.append(led.base(
            src, id=cid,
            statement=f"The City of Perth budgeted {v:,} Australian dollars for renewal of its roads network in {yr}, "
                      f"in {where}.",
            value=v, unit="Australian dollars", period=yr, kind="spending",
            method="Read from the 'Asset Renewal - Roads Network' row (expense type Renewal) of Table 5 (A), the "
                   "capital renewal program, in the budget.",
            confidence="provisional",
            caveats="A budget, not spending. Renewal of roads only; road maintenance is budgeted within a wider "
                    "infrastructure maintenance service that also covers paths, drainage and street furniture."))

    g = b.groups(r"Infrastructure Infrastructure - Roads \(" + N + r"\) \(" + N + r"\) \(" + N + r"\) Infrastructure - Paths",
                 "2025/26 road infrastructure acquisitions")
    b.require(r"Detail Note 2024/25 2024/25 2025/26 Budget Actual \(Est\) Budget Property, Plant & Equipment",
              "2025/26 acquisitions header")
    act25 = num(g[1])
    g2 = s.groups(r"Infrastructure - Roads \(" + N + r"\) \(" + N + r"\) \(" + N + r"\) Total \(" + N + r"\)",
                  "2026/27 road infrastructure acquisitions")
    s.require(r"Detail Note 2025/26 2025/26 2026/27 Budget Actual \(Est\) Budget Property, Plant & Equipment",
              "2026/27 acquisitions header")
    act26, bud27 = num(g2[1]), num(g2[2])
    for cid, v, yr, kindword, src, where in (
            ("perth-road-capital-2024-25-est", act25, "2024/25", "estimated actual", BUD25, "the 2025/26 annual budget"),
            ("perth-road-capital-2025-26-est", act26, "2025/26", "estimated actual", SCM26, "the 2026/27 annual budget"),
            ("perth-road-capital-budget-2026-27", bud27, "2026/27", "budgeted", SCM26, "the 2026/27 annual budget")):
        claims.append(led.base(
            src, id=cid,
            statement=f"The City of Perth's {kindword} acquisition of road infrastructure was {v:,} Australian dollars "
                      f"in {yr}, in {where}.",
            value=v, unit="Australian dollars", period=yr + (" (estimated actual)" if "estimated" in kindword else " (budget)"),
            kind="spending",
            method="Read from the 'Infrastructure - Roads' row of the Infrastructure block in Note 10 (a), Acquisition of "
                   "Assets, in the budget's notes; the column header names the year and whether it is budget or "
                   "estimated actual.",
            confidence="provisional",
            caveats="Capital acquisition of road assets (renewal, upgrade and new), not maintenance. An estimate made "
                    "before the year's accounts closed, or a budget." +
                    (" The 2026/27 budget shows the 2025/26 road budget as 6,247,013 dollars, while the 2025/26 budget "
                     "itself gave 5,250,000, so the line was amended during the year." if yr == "2025/26" else "")))
    old26 = num(g[2])
    amended26 = num(g2[0])
    if (old26, amended26) != (5250000, 6247013):
        raise ExtractError(f"2025/26 road budget figures changed: {old26}, {amended26}")

    # ---- Annual report 2024/25: statutory asset ratios (all assets) -------------------------------
    a = led.arc(AR25)
    a.require(r"TABLE 2: Key Financial Ratios", "ratio table")
    cons = a.groups(r"Asset Consumption Ratio ([\d.]+)% ([\d.]+)% ([\d.]+)% ([\d.]+)% ([\d.]+)% \(ideally between 50% and 70%\)",
                    "asset consumption ratio")
    sus = a.groups(r"Asset Sustainability Ratio ([\d.]+)% ([\d.]+)% ([\d.]+)% ([\d.]+)% ([\d.]+)% \(ideally greater than 90%\)",
                   "asset sustainability ratio")
    a.require(r"Financial Ratio 2020/21 2021/22 2022/23 2023/24 2024/25", "ratio years")
    claims.append(led.base(
        AR25, id="perth-asset-consumption-ratio-2024-25",
        statement=f"The City of Perth reported an asset consumption ratio of {num(cons[4])} percent for 2024/25, against "
                  f"{num(cons[0])} percent in 2020/21, in its 2024/25 annual report.",
        value=num(cons[4]), unit="percent (written down value over replacement cost, all assets)", period="2024/25",
        kind="backlog",
        method="Read from the Asset Consumption Ratio row of Table 2, Key Financial Ratios, columns 2024/25 and 2020/21.",
        confidence="provisional",
        caveats=RATIO_CAVEAT + " The report calls it an indicator of the 'aged condition' of fixed assets."))
    claims.append(led.base(
        AR25, id="perth-asset-sustainability-ratio-2024-25",
        statement=f"The City of Perth reported an asset sustainability ratio of {num(sus[4])} percent for 2024/25, "
                  f"meaning renewal spending above that year's depreciation, in its 2024/25 annual report.",
        value=num(sus[4]), unit="percent (renewal spending over depreciation, all assets)", period="2024/25",
        kind="backlog",
        method="Read from the Asset Sustainability Ratio row of Table 2, Key Financial Ratios, column 2024/25; the "
               "report's definition compares renewal and replacement spending with annual depreciation.",
        confidence="provisional", caveats=RATIO_CAVEAT))

    # ---- WALGA Appendix 9, Metropolitan Regional Road Group: the PERTH rows -------------------------
    for yr, sid in WALGA.items():
        w = led.arc(sid)
        w.require(r"Report on Local Government Road Assets and Expenditure " + yr.replace("-", "-20"), f"{yr} title")
        if yr == "2024-25":
            w.require(r"The written down value over replacement value is a National Performance Measure termed: 'state of "
                      r"the road asset'", "state of the road asset definition")
            w.require(r"The performance measure is calculated by dividing the annual preservation expenditure by the "
                      r"annual life cycle cost", "sealed road sustainability definition")
        t1 = w.groups(r"(?<!SOUTH )PERTH (-?[\d.]+) ([\d.]+)% (\d+)% ([\d.]+) ROCKINGHAM", f"{yr} Table 1 Perth row")
        t5 = w.groups(r"(?<!SOUTH )PERTH " + r" ".join([N] * 5) + r" ([\d.]+)% ([\d.]+)% ([\d.]+)% ([\d.]+)% " + N + " " + N +
                      r" ROCKINGHAM", f"{yr} Table 5 Perth row")
        t8 = w.groups(r"(?<!SOUTH )PERTH (\d+) (\d+) (\d+) (\d+) 0 0 0 PERTH", f"{yr} Table 8 Perth row")
        state, sust, perf = num(t1[0]), int(t1[2]), num(t1[3])
        maint, renew, upg, exp_, total = (num(x) for x in t5[:5])
        required, actual = num(t5[9]), num(t5[10])
        if maint + renew + upg + exp_ != total:
            raise ExtractError(f"{yr}: Perth work categories {t5[:4]} do not sum to {total}")
        if maint + renew != actual:
            raise ExtractError(f"{yr}: maintenance {maint} plus renewal {renew} is not preservation {actual}")
        if abs(round(100 * maint / total, 1) - num(t5[5])) > 0.1:
            raise ExtractError(f"{yr}: maintenance share does not reproduce")
        age = int(t8[1])
        if yr == "2024-25" and int(w.get(r"the average age for the City of Perth is (\d+) years", "age in text")) != age:
            raise ExtractError("Perth pavement age in text differs from Table 8")
        tag = yr
        base = dict(period=yr, confidence="provisional")
        claims.append(led.base(
            sid, id=f"perth-walga-state-of-road-asset-{tag}", **base,
            statement=f"WALGA's {yr} report gives the City of Perth's roads a 'state of the road asset' of {state} "
                      f"(written down value over replacement value) for {yr}.",
            value=state, unit="ratio (written down value over replacement value)", kind="backlog",
            method="Read from the PERTH row of Appendix 9, Table 1, 'Road assets and expenditure indicators', first "
                   "column; the report defines the measure as written down value over replacement value.",
            caveats=WALGA_CAVEAT + " An accounting measure of how much of the roads' value remains, computed from road "
                                   "ages and unit costs, not from a condition survey, so it is not a measure of the "
                                   "pavement's surface."))
        claims.append(led.base(
            sid, id=f"perth-walga-sealed-road-sustainability-{tag}", **base,
            statement=f"WALGA's {yr} report gives the City of Perth a sealed road sustainability of {sust} percent "
                      f"for {yr}.",
            value=sust, unit="percent (preservation spending over annual life cycle cost, sealed roads)", kind="backlog",
            method="Read from the PERTH row of Appendix 9, Table 1, third column. The report computes the measure as "
                   "annual preservation expenditure divided by annual life cycle cost; its regional average (74%) "
                   "matches Table 29's metropolitan figure.",
            caveats=WALGA_CAVEAT + " A National Performance Measure of spending against a modelled life cycle "
                                   "cost; above 100 percent means spending more than the model requires."))
        claims.append(led.base(
            sid, id=f"perth-walga-road-maintenance-{tag}", **base,
            statement=f"The City of Perth spent {maint:,} thousand Australian dollars on road and bridge maintenance in "
                      f"{yr}, according to WALGA's {yr} report.",
            value=maint, unit="thousand Australian dollars", kind="spending",
            method=f"Read from the PERTH row of Appendix 9, Table 5, 'Expenditure by work categories', Maintenance "
                   f"column; maintenance, renewal, upgrade and expansion sum to the row's total of {total:,}.",
            caveats=WALGA_CAVEAT + " WALGA's maintenance category includes patching potholes along with sweeping, "
                                   "signs, lighting, footpaths and verges."))
        claims.append(led.base(
            sid, id=f"perth-walga-road-renewal-{tag}", **base,
            statement=f"The City of Perth spent {renew:,} thousand Australian dollars on capital renewal of roads and "
                      f"bridges in {yr}, according to WALGA's {yr} report.",
            value=renew, unit="thousand Australian dollars", kind="spending",
            method="Read from the PERTH row of Appendix 9, Table 5, Renewal column.",
            caveats=WALGA_CAVEAT + " Renewal covers resealing, reconstruction and the replacement of kerbs, lighting, "
                                   "signs and paths."))
        claims.append(led.base(
            sid, id=f"perth-walga-required-preservation-{tag}", **base,
            statement=f"WALGA's {yr} report estimates the expenditure required to preserve the City of Perth's roads "
                      f"at their current standard at {required:,} thousand Australian dollars for {yr}, against "
                      f"actual preservation spending of {actual:,} thousand.",
            value=required, unit="thousand Australian dollars", kind="backlog",
            method="Read from the PERTH row of Appendix 9, Table 5, 'Preservation, Required expenditure'; the actual "
                   "column equals maintenance plus renewal in the same row.",
            caveats=WALGA_CAVEAT + " A modelled requirement from standard unit costs and road lengths, not a measured "
                                   "need. Here actual preservation spending exceeds it, so there is no shortfall."))
        claims.append(led.base(
            sid, id=f"perth-walga-pavement-age-{tag}", **base,
            statement=f"WALGA's {yr} report gives the average pavement age of the City of Perth's {int(t8[0])} km of "
                      f"sealed roads in built-up areas as {age} years for {yr}.",
            value=age, unit="years (average pavement age)", kind="backlog",
            method="Read from the PERTH row of Appendix 9, Table 8, 'Sealed road age', pavement age column for roads "
                   "in built-up areas" + ("; the report's text gives the same 58 years." if yr == "2024-25" else "."),
            caveats=WALGA_CAVEAT + " The report says road ages come from Main Roads WA's historical records, some of "
                                   "them very old. Age is not condition."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

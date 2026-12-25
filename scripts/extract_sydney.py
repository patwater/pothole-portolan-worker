#!/usr/bin/env python3
"""Extract behavior for Sydney: derive claims from archived copies in sources/.

Two archived records carry figures, both council attachments setting out the City of Sydney's Resourcing
Strategy: the 2024 strategy and the draft 2026 strategy. Each contains an Asset Management Strategy and a
Community Asset Management Plan with a section on road assets. Every figure is the City of Sydney
council's own, for the roads it manages inside its local government area, not for metropolitan Sydney.

Condition uses the IPWEA / International Infrastructure Management Manual (IIMM) rating from 1 (very good)
to 5 (very poor); the plans define "satisfactory" as the share of assets in condition 1, 2 or 3. From
each strategy the asset condition table gives the road pavements' average condition, the year of the
latest assessment and the share rated satisfactory. The 2024 plan also gives the road surface's overall
condition and the approximate share in condition 4 or 5 (section dated 30 June 2023), the count of road
defects identified each year from 2017/18 to 2022/23, the intervention level for renewal, road network
spending by year and the Report on Infrastructure Assets estimates at 30 June 2023. The 2026 draft gives
the 2025 condition assessment's shares in condition 4 and 5 with their targets, the count of road-related
customer requests in FY2024, streets and structures spending by year, and the Report on Infrastructure
Assets estimates at 30 June 2025.

Cross-checks: the 2022/23 operating and maintenance spend appears in both strategies, in thousands in 2024
and in millions in 2026, and must agree; the 2024 road network spending table's five-year average must
equal the mean of its five rows.

Amounts are written in "million Australian dollars", which the kind_units check reads as a currency.

The third source, the NSW Office of Local Government's special schedules guide, redirected to the
office's home page when fetched, so its archive holds no guidance and yields no claim.

Run with: python3 -I scripts/extract_sydney.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "sydney"
R24 = "syd-resourcing-2024"
R26 = "syd-resourcing-2026-draft"
AUD = "million Australian dollars"
SCOPE = ("The City of Sydney council's own roads inside its local government area, not metropolitan Sydney; "
         "state roads are managed by the state.")
DRAFT = " The 2026 strategy is a draft put to council, and its figures may change before adoption."
IIMM = "IPWEA / IIMM condition rating, 1 (very good) to 5 (very poor)"


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Resourcing Strategy 2024 ----------------------------------------------------------------
    a = led.arc(R24)
    a.require(r"Satisfactory = % total of assets with 1, 2, or 3 Condition", "satisfactory definition")
    a.require(r"Condition Description 1 Very Good 2 Good 3 Fair 4 Poor 5 Very Poor", "rating scale")
    avg, year, nxt, sat = a.groups(r"Current Asset Condition Assessments Asset Category Asset Component Average "
                                   r"Condition Latest Year of Assessment Next proposed Assessment % of Assets rated "
                                   r"as Satisfactory Roads Road Pavements ([\d.]+) (20\d\d) (20\d\d) (\d+) ",
                                   "2024 condition table, road pavements")
    avg, sat = float(avg), int(sat)
    ci = dict(name="City of Sydney road pavement condition rating (IPWEA / IIMM)", scale=IIMM,
              survey_year=year, network_share_surveyed="not stated",
              survey_method="council condition assessment of road assets on the IIMM 1 to 5 scale; method not "
                            "described in the strategy")
    claims.append(led.base(
        R24, id="syd-road-pavement-avg-condition-2019",
        statement=f"The City of Sydney's road pavements had an average condition of {avg} on a scale of 1 (very "
                  f"good) to 5 (very poor) at the latest assessment, in {year}, according to its 2024 Asset "
                  "Management Strategy.",
        value=avg, unit="on a scale of 1 (very good) to 5 (very poor)", period=year, kind="measured_condition",
        condition_index=ci,
        method="Read from the Road Pavements row of the strategy's table of current asset condition assessments "
               "(average condition, latest year of assessment, next proposed assessment, share satisfactory).",
        confidence="provisional",
        caveats=SCOPE + f" The table gives {nxt} as the next proposed assessment. The plan's road section in the "
                        "same document says a survey of road surface condition was completed in 2022 and gives an "
                        "overall road surface condition of 2.7, so the two parts of the strategy do not agree on "
                        "the latest survey."))
    claims.append(led.base(
        R24, id="syd-road-pavement-satisfactory-2019",
        statement=f"{sat} percent of the City of Sydney's road pavements were rated satisfactory (condition 1, 2 or "
                  f"3) at the latest assessment, in {year}, according to its 2024 Asset Management Strategy.",
        value=sat, unit="percent of road pavements", period=year, kind="measured_condition",
        condition_index=dict(ci, scale="share of road pavement assets in condition 1, 2 or 3 of the IIMM 1 to 5 "
                                       "scale"),
        method="Read from the Road Pavements row of the table of current asset condition assessments, column "
               "\"% of Assets rated as Satisfactory\".",
        confidence="provisional",
        caveats=SCOPE + " The strategy does not say whether the share is by length, area or value."))

    a.require(r"Current Condition.{0,4}Roads \(at 30 June 2023\)", "road surface condition section date")
    a.require(r"A survey of inventory and condition of the road surface associated traffic facilities was "
              r"completed in 2022", "2022 survey")
    ov, poor = a.groups(r"The overall condition of the road surface as identified in previous assessment is "
                        r"([\d.]+) and approximately (\d+)% of the road network falls within categories 4 or 5",
                        "road surface overall condition")
    ov, poor = float(ov), int(poor)
    ci22 = dict(name="City of Sydney road surface condition rating (IPWEA / IIMM)", scale=IIMM,
                survey_year="the previous assessment; the plan says a survey of road surface inventory and "
                            "condition was completed in 2022",
                network_share_surveyed="not stated",
                survey_method="survey of road surface inventory and condition; method not described")
    claims.append(led.base(
        R24, id="syd-road-surface-overall-condition-2023",
        statement=f"The overall condition of the City of Sydney's road surface was {ov} on a scale of 1 (very good) "
                  "to 5 (very poor), as identified in the previous assessment, according to the road section of "
                  "its 2024 Community Asset Management Plan, dated at 30 June 2023.",
        value=ov, unit="on a scale of 1 (very good) to 5 (very poor)", period="at 30 June 2023",
        kind="measured_condition", condition_index=ci22,
        method="Read from the plan's text under Current Condition, Roads (at 30 June 2023): \"The overall condition "
               "of the road surface as identified in previous assessment is 2.7\".",
        confidence="provisional",
        caveats=SCOPE + " The same strategy's condition table gives road pavements an average of 2.6 from a 2019 "
                        "assessment; the plan does not explain the difference."))
    claims.append(led.base(
        R24, id="syd-road-surface-poor-share-2023",
        statement=f"Approximately {poor} percent of the City of Sydney's road network fell in condition 4 (poor) or "
                  "5 (very poor) at the previous assessment, according to its 2024 Community Asset Management "
                  "Plan.",
        value=poor, unit="percent of the road network", period="at 30 June 2023", kind="measured_condition",
        condition_index=dict(ci22, scale="share of the road network in condition 4 or 5 of the IIMM 1 to 5 scale"),
        method="Read from the plan's text: \"approximately 5% of the road network falls within categories 4 or "
               "5\".",
        confidence="provisional",
        caveats=SCOPE + " An approximate figure. The plan's chart gives the distribution as a share of gross "
                        "replacement cost; the text does not say whether its share is by cost or length."))

    defects = a.groups(r"Road defects: • (\d+) in 2017/18 • (\d+) in 2018/19 • (\d+) in 2019/20 • (\d+) in "
                       r"2020/21 • (\d+) in 2021/22 • (\d+) in 2022/23 Footpath defects", "road defects series")
    defects = [int(x) for x in defects]
    a.require(r"significant increase in the road defects identified in last year", "defects commentary")
    for fy, v in (("2017/18", defects[0]), ("2022/23", defects[5])):
        claims.append(led.base(
            R24, id=f"syd-road-defects-identified-{fy.replace('/', '-')}",
            statement=f"The City of Sydney identified {v:,} road defects in {fy}, according to the levels of "
                      "service table in its 2024 Community Asset Management Plan.",
            value=v, unit="road defects", period=fy, kind="program_output",
            method=f"Read from the Safety row of the road assets levels of service table (\"Issues/defects "
                   f"identified\"), which lists road defects for each year from 2017/18 to 2022/23; the series is "
                   f"{', '.join(str(x) for x in defects)}.",
            confidence="provisional",
            caveats=SCOPE + " The plan does not say how defects are identified (inspection, resident reports or "
                            "both) or whether potholes are counted separately. It is a count of defects found, not "
                            "a condition survey. The plan attributes the rise in the last year to a wet La Nina "
                            "period and heavier road use after Covid; the target is a fall from the previous "
                            "year."))

    lvl = int(a.get(r"Intervention Level Action Road Condition (\d) Renewal", "road intervention level"))
    claims.append(led.base(
        R24, id="syd-road-renewal-intervention-level",
        statement=f"The City of Sydney's intervention level for renewing a road is condition {lvl} (poor) on its 1 "
                  "to 5 scale, according to its 2024 Community Asset Management Plan.",
        value=lvl, unit="on the 1 to 5 condition scale", period="2024", kind="policy",
        method="Read from the plan's table of technical levels of service and intervention levels, row Road.",
        confidence="provisional",
        caveats="A planning standard, not a measured outcome. The plan says a review of service levels, "
                "inspection frequency, intervention levels and response times is continuing."))

    rows = a.groups(r"Year Operating/Maintenance Renewal Upgrade Expansion "
                    r"2018/19 ([\d,]+) ([\d,]+) [\d,]+ [\d,]+ 2019/20 ([\d,]+) ([\d,]+) [\d,]+ [\d,]+ "
                    r"2020/21 ([\d,]+) ([\d,]+) [\d,]+ [\d,]+ 2021/22 ([\d,]+) ([\d,]+) [\d,]+ [\d,]+ "
                    r"2022/23 ([\d,]+) ([\d,]+) [\d,]+ [\d,]+ 5 Year Average ([\d,]+) ([\d,]+) [\d,]+ [\d,]+ "
                    r"Figures shown in \$000", "road network expenditure table")
    vals = [num(x) for x in rows]
    opex, renew = vals[0:10:2], vals[1:10:2]
    if abs(sum(renew) / 5 - vals[11]) > 1:
        raise ExtractError(f"renewal five-year average does not reproduce: {vals}")
    # The operating column's printed average (10,978) is not the mean of its rows (10,987.4); recorded below.
    opex_mean, opex_avg = sum(opex) / 5, vals[10]
    op23, re23 = opex[4] / 1000, renew[4] / 1000
    for cid, v, what in (("syd-road-opex-2022-23", op23, "operating and maintenance"),
                         ("syd-road-renewal-2022-23", re23, "renewal")):
        claims.append(led.base(
            R24, id=cid,
            statement=f"The City of Sydney spent {v} million Australian dollars on {what} of its road network in "
                      "2022/23, according to its 2024 Community Asset Management Plan.",
            value=v, unit=AUD, period="2022/23", kind="spending",
            method=f"Read from the plan's table of road network expenditure over five years, 2022/23 row, "
                   f"{what} column, given in thousands of dollars. The renewal column's five-year average equals the "
                   "mean of its rows; the operating column's printed average does not (see caveats).",
            confidence="provisional",
            caveats=SCOPE + " The plan says operating and maintenance figures are business unit actuals and "
                            "renewal figures come from the financial reports. The road network here includes "
                            "footpaths, kerbs and bridges as well as road pavements; nominal dollars. The "
                            f"table's printed five-year average for operating and maintenance, {opex_avg:,} "
                            f"thousand, is not the mean of its rows, {opex_mean:,.1f} thousand."))

    sat_cost, agreed, req, act = a.groups(r"Roads Sealed Roads – surface course ([\d,]+) ([\d,]+) ([\d,]+) ([\d,]+) ",
                                          "2023 sealed road surface row")
    a.require(r"Report on Infrastructure Assets as at 30 June 2023", "report date")
    a.require(r"reflects the estimated cost to restore all Council assets to condition .?3.? or better", "definition")
    claims.append(led.base(
        R24, id="syd-sealed-surface-cost-to-satisfactory-2023",
        statement=f"The City of Sydney estimated the cost to bring the surface course of its sealed roads to a "
                  f"satisfactory standard at {num(sat_cost) / 1000} million Australian dollars at 30 June 2023, "
                  "according to its 2024 Community Asset Management Plan.",
        value=num(sat_cost) / 1000, unit=AUD, period="at 30 June 2023", kind="backlog",
        method="Read from the plan's excerpt of the Report on Infrastructure Assets as at 30 June 2023, row Sealed "
               "Roads, surface course, first column, given in thousands of dollars.",
        confidence="provisional",
        caveats=SCOPE + " The NSW Office of Local Government definition is the cost to restore all assets to "
                        f"condition 3 or better. The cost to reach the council's own agreed service level was "
                        f"{num(agreed) / 1000} million; base structure is a separate row. An estimate, not spending."))
    claims.append(led.base(
        R24, id="syd-sealed-surface-maintenance-actual-2022-23",
        statement=f"The City of Sydney spent {num(act) / 1000} million Australian dollars on maintenance of the "
                  f"surface course of its sealed roads in 2022/23, against {num(req) / 1000} million required, "
                  "according to its 2024 Community Asset Management Plan.",
        value=num(act) / 1000, unit=AUD, period="2022/23", kind="spending",
        method="Read from the plan's excerpt of the Report on Infrastructure Assets as at 30 June 2023, row Sealed "
               "Roads, surface course, columns 2022/23 required and actual maintenance, in thousands of dollars.",
        confidence="provisional",
        caveats=SCOPE + " Covers the surface course of sealed roads only; nominal dollars."))

    km = int(a.get(r"Roads Road Surface (\d+) km [\d.]+ Road Base \d+ km", "road surface length"))
    claims.append(led.base(
        R24, id="syd-road-surface-km",
        statement=f"The City of Sydney manages {km} km of road surface, according to the asset inventory in its "
                  "2024 Community Asset Management Plan.",
        value=km, unit="km of road", period="2024", kind="policy",
        method="Read from the plan's asset inventory, row Roads, Road Surface.",
        confidence="provisional",
        caveats=SCOPE + " The draft 2026 plan gives the same length."))

    # ---- Draft Resourcing Strategy 2026 ----------------------------------------------------------
    b = led.arc(R26)
    b.require(r"Draft Resourcing Strategy 2026", "draft title")
    b.require(r"Satisfactory = % total of assets with 1, 2, or 3 Condition", "satisfactory definition")
    if int(b.get(r"Road surface (\d+) ?km", "2026 road surface length")) != km:
        raise ExtractError("2026 road surface length differs from 2024")
    avg6, year6, nxt6, sat6 = b.groups(r"Roads Road pavements ([\d.]+) (20\d\d) (20\d\d) (\d+) Footpaths",
                                       "2026 condition table, road pavements")
    avg6, sat6 = float(avg6), int(sat6)
    ci6 = dict(ci, survey_year=year6)
    claims.append(led.base(
        R26, id="syd-road-pavement-avg-condition-2022",
        statement=f"The City of Sydney's road pavements had an average condition of {avg6} on a scale of 1 (very "
                  f"good) to 5 (very poor) at the latest assessment, in {year6}, according to its draft 2026 Asset "
                  "Management Strategy.",
        value=avg6, unit="on a scale of 1 (very good) to 5 (very poor)", period=year6, kind="measured_condition",
        condition_index=ci6,
        method="Read from the Road pavements row of the draft strategy's table of current asset condition "
               "assessments (Figure 7).",
        confidence="provisional",
        caveats=SCOPE + f" The table gives {nxt6} as the next proposed assessment. The draft plan says its "
                        "condition information reflects the latest values reported in Special Schedule 7." + DRAFT))
    claims.append(led.base(
        R26, id="syd-road-pavement-satisfactory-2022",
        statement=f"{sat6} percent of the City of Sydney's road pavements were rated satisfactory (condition 1, 2 or "
                  f"3) at the latest assessment, in {year6}, according to its draft 2026 Asset Management Strategy.",
        value=sat6, unit="percent of road pavements", period=year6, kind="measured_condition",
        condition_index=dict(ci6, scale="share of road pavement assets in condition 1, 2 or 3 of the IIMM 1 to 5 "
                                        "scale"),
        method="Read from the Road pavements row of the draft strategy's table of current asset condition "
               "assessments, column \"% of assets rated as satisfactory\".",
        confidence="provisional",
        caveats=SCOPE + " The strategy does not say whether the share is by length, area or value." + DRAFT))

    c4, c5 = b.groups(r"Percentage of roads in condition 4 & 5 Condition 4 – ([\d.]+)% .{0,400}?Condition 5 – "
                      r"([\d.]+)% \(2025 condition assessment\)", "2025 condition 4 and 5 shares")
    t4, t5 = b.groups(r"\(2025 condition assessment\) Condition 4 – less than (\d+)% Condition 5 – (\d+)%",
                      "condition targets")
    ci25 = dict(name="City of Sydney road condition rating (IPWEA / IIMM)",
                scale="share of roads in the given condition on the IIMM 1 to 5 scale",
                survey_year="2025", network_share_surveyed="not stated",
                survey_method="2025 condition assessment; method not described. The draft plan gives a full "
                              "condition audit of the road network every 4 to 5 years.")
    for cid, v, grade in (("syd-roads-condition-4-share-2025", float(c4), "4 (poor)"),
                          ("syd-roads-condition-5-share-2025", float(c5), "5 (very poor)")):
        claims.append(led.base(
            R26, id=cid,
            statement=f"{v} percent of the City of Sydney's roads were in condition {grade} in the 2025 condition "
                      "assessment, according to its draft 2026 Community Asset Management Plan.",
            value=v, unit="percent of roads", period="2025", kind="measured_condition", condition_index=ci25,
            method="Read from the Renewal row of the draft plan's streets technical levels of service table "
                   "(\"Percentage of roads in condition 4 & 5\", 2025 condition assessment).",
            confidence="provisional",
            caveats=SCOPE + f" The target in the same row is less than {t4} percent in condition 4 and {t5} percent "
                            "in condition 5. The draft's own condition table still gives 2022 as the latest road "
                            "pavement assessment, and the 2024 plan gave approximately 5 percent in condition 4 or "
                            "5; the draft does not explain the change or whether the shares are by length or "
                            "value." + DRAFT))
    claims.append(led.base(
        R26, id="syd-roads-condition-4-target",
        statement=f"The City of Sydney's draft 2026 Community Asset Management Plan sets a target of less than {t4} "
                  f"percent of roads in condition 4 (poor) and {t5} percent in condition 5 (very poor).",
        value=int(t4), unit="percent of roads", period="draft 2026", kind="policy",
        method="Read from the Renewal row of the draft plan's streets technical levels of service table, "
               "future/target performance column.",
        confidence="provisional",
        caveats="A target with no date attached." + DRAFT))

    req6 = num(b.get(r"([\d,]+) road-related customer requests in FY2024", "road-related customer requests"))
    b.require(r"Service requests are expected to increase marginally due to funding constraints", "outlook")
    claims.append(led.base(
        R26, id="syd-road-customer-requests-fy2024",
        statement=f"The City of Sydney received {req6:,} road-related customer requests in FY2024, according to its "
                  "draft 2026 Community Asset Management Plan.",
        value=req6, unit="customer requests", period="FY2024", kind="reported_demand",
        method="Read from the streets customer levels of service table, row for road surfacing (\"1,627 "
               "road-related customer requests in FY2024\").",
        confidence="provisional",
        caveats="A count of requests from residents and other customers, which depends on how readily people "
                "report; it is not a measure of the roads. The plan uses it as a customer measure for road "
                "surfacing and expects requests to rise marginally because of funding constraints. FY2024 is "
                "presumably the year to June 2024; the plan does not say." + DRAFT))

    lc = b.groups(r"2022/23 ([\d.]+) ([\d.]+) [\d.]+ .{0,200}?2023/24 ([\d.]+) ([\d.]+) [\d.]+ 2024/25 ([\d.]+) "
                  r"([\d.]+) [\d.]+ 5-year average", "streets and structures expenditure table")
    op23b, _, _, _, op25, re25 = (float(x) for x in lc)
    if round(op23, 1) != op23b:
        raise ExtractError(f"2022/23 operating spend differs: {op23} (2024) against {op23b} (2026)")
    for cid, v, what in (("syd-streets-opex-2024-25", op25, "operating and maintenance"),
                         ("syd-streets-renewal-2024-25", re25, "renewal")):
        claims.append(led.base(
            R26, id=cid,
            statement=f"The City of Sydney spent {v} million Australian dollars on {what} of its streets and "
                      "structures in 2024/25, according to its draft 2026 Community Asset Management Plan.",
            value=v, unit=AUD, period="2024/25", kind="spending",
            method=f"Read from the draft plan's table of streets and structures expenditure over five years, "
                   f"2024/25 row, {what} column ($m); its 2022/23 operating figure matches the 2024 plan's road "
                   "network figure.",
            confidence="provisional",
            caveats=SCOPE + " Streets and structures include footpaths, kerbs, bridges, street furniture and "
                            "lighting as well as road pavements; the 2022/23 renewal figure differs between the two "
                            "plans, so the scopes are not identical. Nominal dollars." + DRAFT))

    s6, ag6, rq6, ac6 = b.groups(r"Sealed roads – surface course ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ",
                                 "2025 sealed road surface row")
    b.require(r"Report on Infrastructure Assets at 30 June 2025", "report date")
    claims.append(led.base(
        R26, id="syd-sealed-surface-cost-to-satisfactory-2025",
        statement=f"The City of Sydney estimated the cost to bring the surface course of its sealed roads to a "
                  f"satisfactory standard at {float(s6)} million Australian dollars at 30 June 2025, according to "
                  "its draft 2026 Community Asset Management Plan.",
        value=float(s6), unit=AUD, period="at 30 June 2025", kind="backlog",
        method="Read from the draft plan's excerpt of the Report on Infrastructure Assets at 30 June 2025, row "
               "Sealed roads, surface course, first column ($m).",
        confidence="provisional",
        caveats=SCOPE + f" The cost to restore all assets to condition 3 or better. The cost to reach the council's "
                        f"own agreed service level was {float(ag6)} million. An estimate, not spending." + DRAFT))
    claims.append(led.base(
        R26, id="syd-sealed-surface-maintenance-actual-2024-25",
        statement=f"The City of Sydney spent {float(ac6)} million Australian dollars on maintenance of the surface "
                  f"course of its sealed roads in 2024/25, against {float(rq6)} million required, according to its "
                  "draft 2026 Community Asset Management Plan.",
        value=float(ac6), unit=AUD, period="2024/25", kind="spending",
        method="Read from the draft plan's excerpt of the Report on Infrastructure Assets at 30 June 2025, row "
               "Sealed roads, surface course, columns 2024/25 required and actual maintenance ($m).",
        confidence="provisional",
        caveats=SCOPE + " Covers the surface course of sealed roads only; nominal dollars." + DRAFT))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

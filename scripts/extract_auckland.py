#!/usr/bin/env python3
"""Extract behavior for Auckland: derive claims from archived copies in sources/.

Auckland's roads are run by Auckland Transport (AT). Four archived sources carry figures:

- AT's Monthly Indicators Report for January 2023 (filed as at-monthly-indicators; the month was
  unconfirmed at Discover). Its statement-of-intent measures give ride quality by smooth travel
  exposure (STE) for urban and rural roads, the share of road assets in acceptable condition, the
  share of the sealed local network resurfaced so far in 2022/23, and the share of road and footpath
  requests answered within time, each with its 2022/23 target.
- AT's Asset Management Plan 2021 (2021-2031), submitted for board approval in July 2021: road
  pavement condition from the June 2020 inventory, STE and carriageway condition for 2019/20, the
  value of pavement base in very poor condition, and recommended maintenance and renewal needs.
- The 28 November 2024 release on the pothole promise: the 24-hour and five-working-day targets
  and the first five weeks' results, and the share of the sealed network renewed the year before.
- The 11 June 2026 release on the road renewal record: kilometres resurfaced in 2025/26 to date.

The pothole page restates the promise and an approximate yearly renewal length, and the
Auditor-General's transport index lists no review of Auckland's local roads; neither is used for a
figure. Spending and backlog are in New Zealand dollars.

Run with: python3 -I scripts/extract_auckland.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num, run  # noqa: E402

SLUG = "auckland"
MI = "at-monthly-indicators"
MI_DOC = "Auckland Transport's Monthly Indicators Report for January 2023"
AMP = "at-asset-management-plan"
AMP_DOC = "the Auckland Transport Asset Management Plan 2021 (2021-2031), submitted for board approval in July 2021"
PROMISE = "at-pothole-promise-kept"
PROMISE_DOC = "Auckland Transport's 28 November 2024 release on its pothole promise"
RENO = "at-road-reno-record"
RENO_DOC = "Auckland Transport's 11 June 2026 release on its road renewal record"
NZD = "million New Zealand dollars"


def ste(year, kind):
    return {"name": "Road maintenance standards (ride quality) as measured by smooth travel exposure (STE)",
            "scale": f"percent of {kind} roads meeting AT's road maintenance standard for ride quality. The roughness "
                     "threshold, and whether the share is by length or by travel, are not stated in this source.",
            "survey_year": year, "network_share_surveyed": NOT_STATED,
            "survey_method": "not stated in this source; AT's 2021 asset management plan describes road roughness as "
                             "measured on the NAASRA scale"}


def acceptable(year, what, method=NOT_STATED):
    return {"name": f"Share of {what} in acceptable condition as defined by AT's asset management plan",
            "scale": "percent in acceptable condition; the definition of acceptable is not stated in this source",
            "survey_year": year, "network_share_surveyed": NOT_STATED, "survey_method": method}


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Monthly Indicators Report, January 2023 ----------------------------------------------------
    m = led.arc(MI)
    m.require(r"Auckland Transport Monthly Indicators Report January 2023", "report title and month")
    m.require(r"SOI 2022/23", "2022/23 statement of intent targets")
    rural_q, = m.groups(r"Rural: 88% 2022 Quarter: ([\d.]+)%", "rural STE, October to December 2022")
    urban_q = m.get(r"For the October to December 2022 Quarter, ([\d.]+)% of urban roads met road maintenance standards",
                    "urban STE, October to December 2022")
    m.require(r"Urban: 78% 2022 Quarter: " + urban_q.replace(".", r"\.") + "%", "urban STE in the summary table")
    urban_fy = m.get(r"smooth travel exposure \(STE\) for all urban roads was (\d+)%, six per centage points above the "
                     r"target", "urban STE 2021/22")
    rural_fy = m.get(r"smooth travel exposure \(STE\) for all rural roads was (\d+)%, four percentage points higher than "
                     r"the target", "rural STE 2021/22")
    ste_q = ("A ride-quality measure from AT's own reporting against its statement of intent. The report marks this "
             "quarter as a non-reporting period for the measure; the annual result is the one judged against the target.")
    ste_fy = ("A ride-quality measure from AT's own reporting against its statement of intent; the annual result judged "
              "against the target (78 percent urban, 88 percent rural in 2022/23).")
    for key, label, value, period in (("urban-2022-q4", "urban", num(urban_q), "October to December 2022"),
                                      ("rural-2022-q4", "rural", num(rural_q), "October to December 2022"),
                                      ("urban-2021-22", "urban", num(urban_fy), "2021/22"),
                                      ("rural-2021-22", "rural", num(rural_fy), "2021/22")):
        claims.append(led.base(
            MI, id=f"akl-ste-{key}",
            statement=f"Auckland Transport reports that {value} percent of {label} roads met its road maintenance "
                      f"standard for ride quality, measured by smooth travel exposure, in {period}.",
            value=value, unit=f"percent of {label} roads", period=period, kind="measured_condition",
            method=f"Read from {MI_DOC}" + (" (summary table of statement-of-intent measures)." if "rural-2022" in key
                                            else " (measure 2.6.7 or 2.6.8 commentary)."),
            confidence="provisional", caveats=ste_q if "q4" in key else ste_fy,
            condition_index=ste("October to December 2022" if "q4" in key else "2021/22", label)))
    for label, value in (("urban", 78), ("rural", 88)):
        m.require(rf"SOI Target - {label.capitalize()} \({value}%\)", f"{label} STE target")
        claims.append(led.base(
            MI, id=f"akl-ste-target-{label}-2022-23",
            statement=f"Auckland Transport's 2022/23 target is for {value} percent of {label} roads to meet its road "
                      "maintenance standard for ride quality, measured by smooth travel exposure.",
            value=value, unit=f"percent of {label} roads", period="2022/23", kind="policy",
            method=f"Read from the statement-of-intent targets in {MI_DOC}.",
            confidence="provisional", caveats="A target set in AT's 2022/23 statement of intent, not a result."))

    assets_q = m.get(r"For the October to December 2022 Quarter, the percentage of road assets in acceptable condition is "
                     r"([\d.]+)%", "road assets acceptable, October to December 2022")
    assets_fy = m.get(r"The FY 21/22 result for the percentage of road assets in acceptable conditions was ([\d.]+)%",
                      "road assets acceptable 2021/22")
    m.require(r"SOI Target \(92%\)", "road assets target")
    for key, value, period in (("2022-q4", num(assets_q), "October to December 2022"),
                               ("2021-22", num(assets_fy), "2021/22")):
        claims.append(led.base(
            MI, id=f"akl-road-assets-acceptable-{key}",
            statement=f"Auckland Transport reports {value} percent of its road assets in acceptable condition, as defined "
                      f"by its asset management plan, in {period}.",
            value=value, unit="percent of road assets", period=period, kind="measured_condition",
            method=f"Read from measure 2.6.5 of {MI_DOC}.",
            confidence="provisional",
            caveats="The 2022/23 target is 92 percent. The report does not define acceptable condition or say whether the "
                    "share is by length, area or value, or which road assets are counted.",
            condition_index=acceptable(period, "road assets")))

    km_ytd, pct_ytd = m.groups(r"This financial year-to-date, ([\d.]+) km, or ([\d.]+) %, of local roads have been "
                               r"resurfaced / rehabilitated", "resurfacing year to date")
    m.require(r"FY to the end of January 2023: 2\.15% \(148\.3 km\)", "resurfacing in the summary table")
    target_resurf = m.get(r"sealed local road network that is resurfaced ([\d.]+)%", "resurfacing target")
    m.require(r"record levels of rainfall", "rainfall caveat")
    rain = ("Seven months into the year. The report says record rainfall cost over 70 percent of chip sealing days "
            "before Christmas and that the measure was not on track to meet its target.")
    claims.append(led.base(
        MI, id="akl-resurfaced-km-2022-23-to-january",
        statement=f"Auckland Transport resurfaced or rehabilitated {num(km_ytd)} km of sealed local roads in 2022/23 "
                  "up to the end of January 2023.",
        value=num(km_ytd), unit="kilometres of road", period="July 2022 to January 2023", kind="program_output",
        method=f"Read from measure 2.6.4 of {MI_DOC}.", confidence="provisional", caveats=rain))
    claims.append(led.base(
        MI, id="akl-resurfaced-share-2022-23-to-january",
        statement=f"Auckland Transport resurfaced or rehabilitated {num(pct_ytd)} percent of its sealed local road network "
                  "in 2022/23 up to the end of January 2023.",
        value=num(pct_ytd), unit="percent of the sealed local road network", period="July 2022 to January 2023",
        kind="program_output", method=f"Read from measure 2.6.4 of {MI_DOC}.", confidence="provisional",
        caveats=rain + " Whether the share is by length or by area is not stated."))
    claims.append(led.base(
        MI, id="akl-resurfacing-target-2022-23",
        statement=f"Auckland Transport's 2022/23 target is to resurface {num(target_resurf)} percent of its sealed local "
                  "road network.",
        value=num(target_resurf), unit="percent of the sealed local road network", period="2022/23", kind="policy",
        method=f"Read from the statement-of-intent targets in {MI_DOC}.", confidence="provisional",
        caveats="A target, not a result."))

    resp, resp_target = m.groups(r"12 month to the end of January 2023: ([\d.]+)% \(SOI target (\d+)%\)",
                                 "road and footpath requests answered in time")
    m.require(r"This data relates to jobs dispatched to our maintenance contractors by the call centre", "response basis")
    claims.append(led.base(
        MI, id="akl-requests-answered-in-time-12m-to-january-2023",
        statement=f"Auckland Transport gave a response within its specified time frames to {num(resp)} percent of customer "
                  "service requests about roads and footpaths in the 12 months to the end of January 2023.",
        value=num(resp), unit="percent of requests", period="February 2022 to January 2023", kind="response_time",
        method=f"Read from measure 2.7.9 of {MI_DOC}.", confidence="provisional",
        caveats=f"The 2022/23 target is {resp_target} percent. The report says the data relate to jobs that the call "
                "centre dispatched to maintenance contractors. The time frames themselves are not stated, and the "
                "measure covers all road and footpath requests, not potholes alone."))
    claims.append(led.base(
        MI, id="akl-requests-answered-in-time-target-2022-23",
        statement=f"Auckland Transport's 2022/23 target is to respond within its specified time frames to {resp_target} "
                  "percent of customer service requests about roads and footpaths.",
        value=num(resp_target), unit="percent of requests", period="2022/23", kind="policy",
        method=f"Read from the statement-of-intent targets in {MI_DOC}.", confidence="provisional",
        caveats="A target, not a result."))

    # ---- Asset Management Plan 2021 ---------------------------------------------------------------------
    a = led.arc(AMP)
    a.require(r"Status of document: Submitted for Board approval July 2021", "plan status")
    a.require(r"Source: Inventory and condition reports June 2020, Asset valuation 2020", "condition data date")
    pav, = a.groups(r"Road pavement Replacement value \$[\d.]+ B (\d+)% rated moderate or better condition 7,661 km of "
                    r"roads: 6,843 km sealed and 818 km unsealed", "road pavement condition")
    a.require(r"Road pavement .{0,200}?High confidence in condition rating", "confidence in pavement rating")
    claims.append(led.base(
        AMP, id="akl-pavement-moderate-or-better-2020",
        statement=f"Auckland Transport's 2021 asset management plan rates {pav} percent of its road pavement in moderate or "
                  "better condition, from inventory and condition reports of June 2020.",
        value=num(pav), unit="percent of road pavement", period="June 2020", kind="measured_condition",
        method=f"Read from the asset inventory table (Table 2-1) of {AMP_DOC}.",
        confidence="provisional",
        caveats="The plan rates condition on a five-point scale from very good to very poor and reports high confidence in "
                "the pavement rating. The accompanying figure shows asset condition by value, so the share may be by "
                "value rather than length. The plan says most roads of unknown base condition are access and low-volume "
                "roads.",
        condition_index={"name": "AT asset condition rating, reported as the share rated moderate or better",
                          "scale": "five grades: 1 very good, 2 good, 3 moderate, 4 poor, 5 very poor, plus unknown",
                          "survey_year": "June 2020", "network_share_surveyed": NOT_STATED,
                          "survey_method": "not stated for this figure; the plan says AT monitors its critical roads "
                                           "every 1 to 2 years"}))
    surf, base = a.groups(r"(\d+\.\d) per cent of road pavement surfaces and (\d+\.\d) per cent of road pavement bases are "
                          r"in very poor condition", "very poor shares")
    for key, label, value in (("surface", "road pavement surfaces", num(surf)), ("base", "road pavement bases", num(base))):
        claims.append(led.base(
            AMP, id=f"akl-pavement-{key}-very-poor-2020",
            statement=f"Auckland Transport's 2021 asset management plan puts {value} percent of its {label} in very poor "
                      "condition, from June 2020 condition data.",
            value=value, unit=f"percent of {label}", period="June 2020", kind="measured_condition",
            method=f"Read from section 7.1.2 of {AMP_DOC}.",
            confidence="provisional",
            caveats="The plan's condition figures are drawn from inventory and condition reports of June 2020. Whether "
                    "the share is by length, area or value is not stated.",
            condition_index={"name": "AT asset condition rating, very poor grade",
                             "scale": "five grades from very good to very poor; this is the share in the very poor grade",
                             "survey_year": "June 2020", "network_share_surveyed": NOT_STATED,
                             "survey_method": NOT_STATED}))
    a.require(r"Road roughness \(NAASRA\) is a measure of the condition of the pavement base", "NAASRA note")
    cw_now, cw_t, r_now, r_t, u_now, u_t = a.groups(
        r"carriageway surface in (\d+)% (\d+)% in acceptable acceptable condition condition Road roughness \(ride quality\) "
        r"as (\d+)% (\d+)% measured by smooth travel exposure for rural roads Road roughness \(ride quality\) as (\d+)% "
        r"(\d+)% measured by smooth travel exposure for urban roads", "Table 7-7 condition rows")
    a.require(r"Performance or service measure 2019/ Target", "Table 7-7 column heads")
    t77 = f"Read from the 2019/2020 column of Table 7-7 (sealed roads governance indicators) in {AMP_DOC}."
    claims.append(led.base(
        AMP, id="akl-carriageway-acceptable-2019-20",
        statement=f"Auckland Transport's 2021 asset management plan reports {cw_now} percent of carriageway surface in "
                  "acceptable condition in 2019/2020.",
        value=num(cw_now), unit="percent of carriageway surface", period="2019/2020", kind="measured_condition",
        method=t77, confidence="provisional",
        caveats=f"The plan's target is {cw_t} percent. Acceptable condition is not defined in this table.",
        condition_index=acceptable("2019/2020", "carriageway surface")))
    for label, value, target in (("rural", r_now, r_t), ("urban", u_now, u_t)):
        claims.append(led.base(
            AMP, id=f"akl-ste-{label}-2019-20",
            statement=f"Auckland Transport's 2021 asset management plan reports road roughness (ride quality) by smooth "
                      f"travel exposure of {value} percent for {label} roads in 2019/2020.",
            value=num(value), unit=f"percent of {label} roads", period="2019/2020", kind="measured_condition",
            method=t77, confidence="provisional",
            caveats=f"The plan's target is {target} percent. The plan's own definition of the measure is not given in "
                    "this table.",
            condition_index=ste("2019/2020", label)))
    resp_p, resp_tp = a.groups(r"Percentage of customer service (0\.\d+) (0\.\d+) Council group to customers requests "
                               r"relating to roads and requirements footpaths that receive a response within specified "
                               r"timeframes", "requests answered in time 2019/20")
    claims.append(led.base(
        AMP, id="akl-requests-answered-in-time-2019-20",
        statement=f"Auckland Transport's 2021 asset management plan reports that {round(float(resp_p) * 100, 1)} percent of "
                  "customer service requests about roads and footpaths received a response within specified timeframes "
                  "in 2019/2020.",
        value=round(float(resp_p) * 100, 1), unit="percent of requests", period="2019/2020", kind="response_time",
        method=t77 + f" The plan prints the share as a proportion ({resp_p}), converted here to a percentage.",
        confidence="provisional",
        caveats=f"The plan's target is {round(float(resp_tp) * 100)} percent. The time frames are not stated, and the "
                "measure covers all road and footpath requests, not potholes alone."))
    vp = a.get(r"most significant value of assets \(\$(\d+) million\) in very poor condition", "very poor base value")
    a.require(r"The road pavement base is AT's most valuable asset", "pavement base sentence")
    claims.append(led.base(
        AMP, id="akl-pavement-base-very-poor-value-2020",
        statement=f"Auckland Transport's 2021 asset management plan values its road pavement base in very poor condition at "
                  f"{vp} million New Zealand dollars, from its 2020 valuation.",
        value=num(vp), unit=NZD, period="2020 valuation", kind="backlog",
        method=f"Read from section 3 (condition of road pavement base assets) of {AMP_DOC}.",
        confidence="provisional",
        caveats="The value of assets in very poor condition, from the 2020 valuation; it is not a costed estimate of the "
                "work needed to renew them. The plan says pavement base is one of two classes with significant gaps in "
                "condition data."))
    maint = a.get(r"recommended investment in sealed road routine maintenance is \$([\d.]+) million per year", "maintenance")
    a.require(r"restore the level of funding to \$2,362 per kilometre of sealed road per year", "per km figure")
    claims.append(led.base(
        AMP, id="akl-sealed-road-maintenance-need-2021",
        statement=f"Auckland Transport's 2021 asset management plan recommends {num(maint)} million New Zealand dollars a "
                  "year for routine maintenance of existing sealed roads.",
        value=num(maint), unit=f"{NZD} per year", period="2021-2031 plan", kind="spending",
        method=f"Read from section 7.1.5 of {AMP_DOC}.",
        confidence="provisional",
        caveats="A recommended investment need, not a budget or money spent. The plan says it would reverse earlier "
                "declines in maintenance budgets."))
    renew = a.get(r"Asphalt resurfacing \$[\d.]+ .{0,80}? Total \$([\d.]+) \$196\.1", "renewals need 2021/22")
    a.require(r"Table 7-6: Sealed road renewals investment . asset needs \(uninflated\)", "Table 7-6 title")
    claims.append(led.base(
        AMP, id="akl-sealed-road-renewals-need-2021-22",
        statement=f"Auckland Transport's 2021 asset management plan puts sealed road renewal needs for 2021/2022 at "
                  f"{num(renew)} million New Zealand dollars.",
        value=num(renew), unit=NZD, period="2021/2022", kind="spending",
        method=f"Read from the 2021/2022 column of Table 7-6 (sealed road renewals investment, asset needs, uninflated) "
               f"in {AMP_DOC}.",
        confidence="provisional",
        caveats="Asset needs before funding constraints, uninflated; not a budget or money spent. It covers pavement "
                "rehabilitation, chipseal and asphalt resurfacing, preseal repairs, and technical support."))

    # ---- Pothole promise release, 28 November 2024 ------------------------------------------------------
    p = led.arc(PROMISE)
    p.require(r"Date: 28 November 2024", "release date")
    weeks_n, share = p.groups(r"In the five weeks since AT announced their commitment to fill potholes fast, (\d+) potholes "
                              r"have been filled with (\d+)% of these being completed within the response time targets",
                              "first five weeks")
    promise_pct = p.get(r"The pothole promise is to repair (\d+)% of potholes within 24 hours of notification on AT's "
                        r"busiest roads", "promise")
    p.require(r"The 24 hour response time applies to AT's arterial and regional road network", "scope of 24 hours")
    other_days = p.get(r"The promise also sets a (five|\d+) working day response time for all other sealed roads",
                       "other roads")
    other_days = {"five": 5}.get(other_days) or num(other_days)
    claims.append(led.base(
        PROMISE, id="akl-pothole-promise-24-hours",
        statement=f"Auckland Transport's pothole promise is to repair {promise_pct} percent of potholes within 24 hours of "
                  "notification on its arterial and regional roads.",
        value=num(promise_pct), unit="percent of potholes", period="from October 2024", kind="policy",
        method=f"Read from {PROMISE_DOC}.", confidence="provisional",
        caveats="The release says the 24-hour target covers about 1,400 km of arterial and regional sealed roads. AT's "
                "pothole page says a pothole repair is a temporary repair to make the road safe."))
    claims.append(led.base(
        PROMISE, id="akl-pothole-promise-other-roads-days",
        statement=f"Auckland Transport's pothole promise sets a {other_days} working day response time for potholes on "
                  "all other sealed roads.",
        value=other_days, unit="working days", period="from October 2024", kind="policy",
        method=f"Read from {PROMISE_DOC} (the text says five).", confidence="provisional",
        caveats="The share of potholes the five-day time applies to is not stated."))
    claims.append(led.base(
        PROMISE, id="akl-potholes-filled-first-five-weeks",
        statement=f"Auckland Transport filled {num(weeks_n)} potholes in the five weeks after it announced its pothole "
                  "promise, by 28 November 2024.",
        value=num(weeks_n), unit="potholes filled", period="five weeks to 28 November 2024", kind="program_output",
        method=f"Read from {PROMISE_DOC}.", confidence="provisional",
        caveats="A count over five weeks from a media release; the release says over half were in the Franklin, "
                "Waitakere and Albany areas."))
    claims.append(led.base(
        PROMISE, id="akl-potholes-within-target-first-five-weeks",
        statement=f"Auckland Transport reports that {share} percent of potholes filled in the five weeks after its pothole "
                  "promise was announced were completed within the response time targets.",
        value=num(share), unit="percent of potholes filled", period="five weeks to 28 November 2024",
        kind="response_time", method=f"Read from {PROMISE_DOC}.", confidence="provisional",
        caveats="Self-reported in a media release over five weeks. Both time targets (24 hours and five working days) "
                "count, and the split between them is not given."))
    last, this_ = p.groups(r"Last year we renewed ([\d.]+)% by area of our sealed road network and this year we intend to "
                           r"increase this to ([\d.]+)%", "share renewed")
    claims.append(led.base(
        PROMISE, id="akl-sealed-network-renewed-2023-24",
        statement=f"Auckland Transport renewed {num(last)} percent by area of its sealed road network in 2023/24, as "
                  "reported in its November 2024 release.",
        value=num(last), unit="percent of the sealed road network by area", period="2023/24", kind="program_output",
        method=f"Read from {PROMISE_DOC}, a quote from AT's road maintenance manager; the release says last year, read "
               "as the 2023/24 financial year.", confidence="provisional",
        caveats="The year is inferred from a release dated November 2024 that sets this against the 2024/25 plan."))
    claims.append(led.base(
        PROMISE, id="akl-sealed-network-renewal-plan-2024-25",
        statement=f"Auckland Transport intended to renew {num(this_)} percent by area of its sealed road network in 2024/25.",
        value=num(this_), unit="percent of the sealed road network by area", period="2024/25", kind="policy",
        method=f"Read from {PROMISE_DOC}.", confidence="provisional",
        caveats="An intention stated in a release, not a result."))
    reno_km = p.get(r"AT's commitment is to reseal or rehabilitate more than (\d+) km of sealed roads in the 2024/25 year",
                    "summer road reno")
    claims.append(led.base(
        PROMISE, id="akl-summer-road-reno-commitment-2024-25",
        statement=f"Auckland Transport committed to reseal or rehabilitate more than {reno_km} km of sealed roads in "
                  "2024/25.",
        value=num(reno_km), unit="kilometres of road", period="2024/25", kind="policy",
        method=f"Read from {PROMISE_DOC}.", confidence="provisional",
        caveats="A commitment, not a result; the 2026 release reports what was achieved."))

    # ---- Road renewal record release, 11 June 2026 ------------------------------------------------------
    r = led.arc(RENO)
    r.require(r"Date: 11 June 2026", "release date")
    tot, asph, chip, rehab = (num(x) for x in r.groups(
        r"To date AT has completed (\d+)km of resurfacing \(comprising (\d+)km of asphalt, (\d+)km of chip seal and (\d+)km "
        r"of pavement rehabilitation\)", "2025/26 resurfacing"))
    if asph + chip + rehab != tot:
        raise ExtractError(f"resurfacing parts {asph}+{chip}+{rehab} do not sum to {tot}")
    reno_c = "A count to 11 June 2026, close to the end of the financial year, from a media release."
    claims.append(led.base(
        RENO, id="akl-resurfaced-km-2025-26-to-june",
        statement=f"Auckland Transport resurfaced or rehabilitated {tot} km of roads in 2025/26 up to 11 June 2026.",
        value=tot, unit="kilometres of road", period="July 2025 to 11 June 2026", kind="program_output",
        method=f"Read from {RENO_DOC}; the three parts (asphalt, chip seal, rehabilitation) sum to the total.",
        confidence="provisional", caveats=reno_c))
    for key, label, value in (("asphalt", "asphalt resurfacing", asph), ("chip-seal", "chip seal resurfacing", chip),
                              ("rehabilitation", "pavement rehabilitation", rehab)):
        claims.append(led.base(
            RENO, id=f"akl-{key}-km-2025-26-to-june",
            statement=f"Auckland Transport completed {value} km of {label} in 2025/26 up to 11 June 2026.",
            value=value, unit="kilometres of road", period="July 2025 to 11 June 2026", kind="program_output",
            method=f"Read from {RENO_DOC}.", confidence="provisional", caveats=reno_c))
    prev = r.get(r"Last year we achieved about (\d+)km", "2024/25 approximate")
    claims.append(led.base(
        RENO, id="akl-resurfaced-km-2024-25",
        statement=f"Auckland Transport says it resurfaced or rehabilitated about {prev} km of roads in 2024/25.",
        value=num(prev), unit="kilometres of road", period="2024/25", kind="program_output",
        method=f"Read from {RENO_DOC}, a quote saying last year, read as the 2024/25 financial year.",
        confidence="provisional", caveats="An approximate figure in a quote; the year is inferred from the release date."))
    need_pct, need_km = r.groups(r"to keep up with its maintenance needs, (8-9)% \((525-575)km\) of the network needs to be "
                                 r"resurfaced each year", "resurfacing need")
    r.require(r"The Auckland road network comprises 7,000km of sealed roads", "network length in release")
    claims.append(led.base(
        RENO, id="akl-resurfacing-need-km-per-year",
        statement=f"Auckland Transport says {need_km} km, or {need_pct} percent, of its sealed network needs to be "
                  "resurfaced each year to keep up with maintenance needs.",
        value=need_km, unit="kilometres of road per year", period="as stated in June 2026", kind="policy",
        method=f"Read from {RENO_DOC}.", confidence="provisional",
        caveats="A range stated against a network of 7,000 km of sealed roads; AT's pothole page gives just over 7,800 km "
                "and the 2021 asset management plan gives 6,843 km, so the base varies by source."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

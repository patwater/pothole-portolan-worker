#!/usr/bin/env python3
"""Extract behavior for Ottawa: derive claims from archived copies in sources/.

Ottawa's figures come from its two Transportation Services Asset Management Plans, which Ontario
Regulation 588/17 requires:

- The 2025 plan (version 2.0, May 2025; asset data from March 2024): the average Pavement Quality
  Index (PQI) of paved roads in 2019 and 2023, the roads' condition profile weighted by replacement
  cost, the PQI in areas of strong equity concern and elsewhere, how often each road class is
  surveyed, the road inventory, replacement cost and average age, the ten-year renewal need,
  planned funding and gap for roads, the renewal funding ratio, and the plan's expected and target
  PQI for 2033.
- The 2022 plan (version 1.1, March 2022), the city's first under the regulation: its road
  inventory and replacement cost, the PQI it reported as current, and its ten-year comparison of
  planned road resurfacing and preservation funding against the cost of holding roads at their
  current level of service, broken down by road class.

What is not used:
- The Open Government Portal record filed as Ottawa's 311 dataset (ott-311-open-canada) is the City
  of Montreal's 311 dataset, published through Quebec's portal; nothing is taken from it, and the
  script stops if it stops naming Montreal.
- Every ottawa.ca page listed (the resurfacing news release, both 311 and maintenance pages and the
  open data portal) answered HTTP 403 at fetch.
- The plans' citywide figures (all transportation assets) are not road figures and are not used.

Run with: python3 -I scripts/extract_ottawa.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num, run  # noqa: E402

SLUG = "ottawa"
P25 = "ott-tamp-2025"
P22 = "ott-tamp-2022"
DOC25 = "the City of Ottawa's Transportation Services Asset Management Plan, version 2.0 (May 2025)"
DOC22 = "the City of Ottawa's Transportation Asset Management Plan, version 1.1 (March 2022)"
CAD = "million Canadian dollars (2024 dollars)"
SCALE = ("0 to 100; the plans band it Very Good 80 to 100, Good 60 to 80, Fair 40 to 60, Poor 20 to 40 and Very Poor "
         "below 20")
METHOD = ("Automatic Road Analyzer collecting surface distress and ride comfort data with pavement images every 10 m, "
          "combined into one index; the 2025 plan gives survey cycles of 2 years for the City Freeway, 3 years for "
          "arterials and collectors and 5 years for local roads and lanes, so a year's network average mixes surveys of "
          "different ages")


def pqi(year):
    return {"name": "Pavement Quality Index (PQI)", "scale": SCALE, "survey_year": year,
            "network_share_surveyed": NOT_STATED, "survey_method": METHOD}


def money(s):
    """A dollar figure as printed; a whole number becomes an int, so statement and value read alike."""
    x = num(s.replace("$", "").replace(" ", "").replace(",", ""))
    return int(x) if x == int(x) else x


def fmt(x):
    """Thousands separators for whole numbers only; a decimal is written as stored, so the value appears verbatim."""
    return f"{x:,}" if isinstance(x, int) else str(x)


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # Misfiled: the Open Government Portal record is Montreal's 311 dataset.
    m = led.arc("ott-311-open-canada")
    if "City of Montreal" not in m.flat or "Ottawa" in m.flat:
        raise ExtractError("ott-311-open-canada no longer reads as Montreal's dataset; review it for Ottawa figures")

    # ---- 2025 plan ----------------------------------------------------------------------------------
    a = led.arc(P25)
    if "Ottawa" not in a.flat:
        raise ExtractError("2025 plan does not name Ottawa")
    a.require(r"MAY 2025 VERSION 2\.0 Transportation Services Asset Management Plan", "2025 plan title")
    a.require(r"The values in this section are based on asset data from March 2024", "asset data date")
    a.require(r"Automated data is integrated into", "single index")
    for cls, yrs in (("City Freeway", 2), ("Arterials and Collectors", 3), ("Local Roads and Lanes", 5)):
        a.require(rf"{cls}: Every {yrs} years", f"survey cycle {cls}")
    hist, cur = (num(x) for x in a.groups(
        r"Historical Performance \(2019\) Current Performance \(2023\) For paved Roads, the average pavement condition index "
        r"value \(PQI on a scale of 0 to 100\)\* (\d+) (\d+)", "PQI 2019 and 2023"))
    for year, value, col in ((2023, cur, "current performance (2023)"), (2019, hist, "historical performance (2019)")):
        claims.append(led.base(
            P25, id=f"ott-paved-roads-avg-pqi-{year}",
            statement=f"Ottawa's 2025 asset management plan reports the average Pavement Quality Index of its paved roads "
                      f"as {value} for {year}.",
            value=value, unit="PQI (0-100)", period=str(year), kind="measured_condition",
            method=f"Read from the levels of service table of {DOC25}, {col} column.",
            confidence="provisional",
            caveats="A network average over all paved roads, Fair on the plan's bands. Road classes are surveyed on "
                    "cycles of two to five years, so the figure mixes surveys of different years. The plan does not say "
                    "how the average is weighted or what share of the network was surveyed for it."
                    + (" The 2022 plan reported the same figure as its current value." if year == 2019 else ""),
            condition_index=pqi(year)))

    profile = a.groups(r"VERY GOOD GOOD FAIR POOR VERY POOR Roads (\d+)% (\d+)% (\d+)% (\d+)% (\d+)% Bridges",
                       "roads condition profile")
    profile = [num(x) for x in profile]
    if sum(profile) != 100:
        raise ExtractError(f"roads condition profile sums to {sum(profile)}")
    a.require(r"Condition distribution percentages are weighted based on replacement cost", "profile weighting")
    for (key, label), value in zip((("very-good", "Very Good"), ("good", "Good"), ("fair", "Fair"), ("poor", "Poor"),
                                    ("very-poor", "Very Poor")), profile):
        claims.append(led.base(
            P25, id=f"ott-roads-condition-{key}-share-2024",
            statement=f"Ottawa's 2025 asset management plan rates {value} percent of its roads, by replacement cost, "
                      f"{label}, on asset data from March 2024.",
            value=value, unit="percent of roads by replacement cost", period="2024", kind="measured_condition",
            method=f"Read from the condition profile of transportation services assets in {DOC25} (Roads bar).",
            confidence="provisional",
            caveats="Shares are weighted by replacement cost, not by length or area. The plan says ratings combine "
                    "condition data with expert judgment; for paved roads the rating follows the PQI bands. Read from a "
                    "chart's printed labels.",
            condition_index=pqi("2024 (asset data as of March 2024)")))

    eq, other = (num(x) for x in a.groups(
        r"Strong equity concern: ([\d.]+) Average road pavement condition \(PQI\) in areas of strong equity concern relative "
        r"to other areas of the city Not reported \(Other areas of the Function city: ([\d.]+)\)", "equity PQI"))
    for key, label, value in (("equity-areas", "in areas of strong equity concern", eq),
                              ("other-areas", "in the other areas of the city", other)):
        claims.append(led.base(
            P25, id=f"ott-avg-pqi-{key}-2023",
            statement=f"Ottawa's 2025 asset management plan gives an average Pavement Quality Index of {value} for roads "
                      f"{label}, as current performance for 2023.",
            value=value, unit="PQI (0-100)", period="2023", kind="measured_condition",
            method=f"Read from the levels of service table of {DOC25} (function attribute, current performance column).",
            confidence="provisional",
            caveats="The plan does not define the areas of strong equity concern in the archived text, and gives no "
                    "historical figure for this measure. Same survey cycles as the citywide average.",
            condition_index=pqi(2023)))

    now, exp, target = (num(x) for x in a.groups(
        r"For paved Roads, the average pavement condition (\d+) (\d+) (\d+) Lifecycle modelling index value", "2033 PQI"))
    if now != cur:
        raise ExtractError(f"expected-performance table starts from PQI {now}, not {cur}")
    for key, value, what, cav in (
            ("expected", exp, "expects the average Pavement Quality Index of its paved roads to fall to",
             "A forecast from lifecycle modelling under planned funding, not a measurement."),
            ("target", target, "sets a target average Pavement Quality Index for its paved roads of",
             "The target comes from lifecycle modelling. Under planned funding the plan expects the average to fall, "
             "not to rise to the target.")):
        claims.append(led.base(
            P25, id=f"ott-paved-roads-pqi-2033-{key}",
            statement=f"Ottawa's 2025 asset management plan {what} {value} by 2033.",
            value=value, unit="PQI (0-100)", period="2033", kind="policy",
            method=f"Read from the expected and target performance table of {DOC25}.",
            confidence="provisional", caveats=cav))

    lane_km, rc = a.groups(r"Roads ([\d,]+) lane-km \$([\d,.]+) Bridges and Bridge Culverts", "road inventory")
    lane_km, rc = num(lane_km), money(rc)
    a.require(r"Replacement Cost Asset Class Inventory \(Millions; 2024\$\)", "inventory units")
    claims.append(led.base(
        P25, id="ott-roads-lane-km-2024",
        statement=f"Ottawa's 2025 asset management plan counts {lane_km:,} lane-kilometres of roads, on asset data from "
                  "March 2024.",
        value=lane_km, unit="lane-kilometres", period="2024", kind="policy",
        method=f"Read from the transportation asset inventory and replacement cost table of {DOC25}.",
        confidence="provisional",
        caveats="Paved and gravel roads together, as the plan's roads asset class."))
    claims.append(led.base(
        P25, id="ott-roads-replacement-cost-2024",
        statement=f"Ottawa's 2025 asset management plan puts the replacement cost of its roads at {fmt(rc)} million "
                  "Canadian dollars in 2024 dollars.",
        value=rc, unit=CAD, period="2024", kind="policy",
        method=f"Read from the transportation asset inventory and replacement cost table of {DOC25}.",
        confidence="provisional",
        caveats="A valuation of the asset, not spending or need."))
    age = num(a.get(r"Average Age of Transportation Assets Roads (\d+) Bridges", "roads average age"))
    claims.append(led.base(
        P25, id="ott-roads-average-age-2024",
        statement=f"Ottawa's 2025 asset management plan gives the average age of its roads as {age} years, on asset data "
                  "from March 2024.",
        value=age, unit="years", period="2024", kind="policy",
        method=f"Read from the average age of transportation assets chart in {DOC25} (its printed label).",
        confidence="provisional",
        caveats="Age is not condition; the plan does not say how age is averaged across road sections."))

    need, fund, gap = (money(x) for x in a.groups(
        r"Renewal Roads (\$[\d,.]+) (\$[\d,.]+) \((\$[\d,.]+)\) Bridges and Bridge Culverts", "roads renewal gap"))
    if round(need - fund, 1) != gap:
        raise ExtractError(f"renewal need {need} minus funding {fund} is not the gap {gap}")
    need_tab = money(a.get(r"Paved Roads (\$[\d,.]+) \$[\d,.]+ \$[\d,.]+ Bridges", "renewal needs table"))
    if need_tab != need:
        raise ExtractError("renewal needs table and gap table disagree for roads")
    other_r = money(a.get(r"Renewal - Other Roads 14 (\$[\d,.]+) \$[\d,.]+ -", "renewal other roads"))
    a.require(r"Capital Service Area Gap for Transportation Services 10-Year Need 10-Year Funding 10-Year Gap", "gap table")
    a.require(r"The analysis assumed that 100% of integrated funding is allocated to these .opportunistic. renewals",
              "integrated funding note")
    caveat_ten = ("Over the ten years 2024 to 2033, in 2024 dollars. Excludes the integrated renewal program, which the plan "
                  "counts separately as Renewal - Other and funds in full.")
    claims.append(led.base(
        P25, id="ott-roads-renewal-need-2024-2033",
        statement=f"Ottawa's 2025 asset management plan estimates the ten-year renewal need of its roads at {fmt(need)} "
                  "million Canadian dollars in 2024 dollars.",
        value=need, unit=CAD, period="2024-2033", kind="spending",
        method=f"Read from the capital service area gap table of {DOC25}; it matches the renewal needs forecast table.",
        confidence="provisional",
        caveats="An estimate of need from lifecycle modelling, not money budgeted or spent. " + caveat_ten))
    claims.append(led.base(
        P25, id="ott-roads-renewal-funding-2024-2033",
        statement=f"Ottawa's 2025 asset management plan counts {fmt(fund)} million Canadian dollars of planned ten-year "
                  "renewal funding for its roads, in 2024 dollars.",
        value=fund, unit=CAD, period="2024-2033", kind="spending",
        method=f"Read from the capital service area gap table of {DOC25}.",
        confidence="provisional",
        caveats="Planned funding from the 2024 ten-year capital budget forecast, not money spent. " + caveat_ten))
    claims.append(led.base(
        P25, id="ott-roads-renewal-gap-2024-2033",
        statement=f"Ottawa's 2025 asset management plan finds a ten-year renewal funding gap of {fmt(gap)} million Canadian "
                  "dollars for its roads, in 2024 dollars.",
        value=gap, unit=CAD, period="2024-2033", kind="backlog",
        method=f"Read from the capital service area gap table of {DOC25}; the script checks it equals need less funding.",
        confidence="provisional",
        caveats="The difference between modelled renewal need and planned funding, not a survey of the pavement. "
                + caveat_ten))
    claims.append(led.base(
        P25, id="ott-roads-integrated-renewal-2024-2033",
        statement=f"Ottawa's 2025 asset management plan funds {fmt(other_r)} million Canadian dollars over ten years for "
                  "roads renewed with other projects, in 2024 dollars.",
        value=other_r, unit=CAD, period="2024-2033", kind="spending",
        method=f"Read from the Renewal - Other rows of the capital service area gap table of {DOC25}.",
        confidence="provisional",
        caveats="Opportunistic renewal coordinated with other projects; the plan assumes need equals the planned budget, "
                "so it shows no gap. Planned, not spent."))
    ratio, ratio_t = (num(x) for x in a.groups(
        r"Asset renewal funding ratio \(renewal funding as a ([\d.]+)% Not applicable ([\d.]+)% Lifecycle modelling share "
        r"of replacement cost\) for roads", "roads renewal funding ratio"))
    for key, value, what, cav in (
            ("2023", ratio, "Ottawa's 2025 asset management plan gives the renewal funding ratio for roads as {v} percent "
                            "of replacement cost for 2023.",
             "Renewal funding as a share of replacement cost; the plan does not say over what period it is counted."),
            ("2033-target", ratio_t, "Ottawa's 2025 asset management plan sets a target renewal funding ratio for roads "
                                     "of {v} percent of replacement cost by 2033.",
             "A target from lifecycle modelling, not a budget.")):
        claims.append(led.base(
            P25, id=f"ott-roads-renewal-funding-ratio-{key}",
            statement=what.format(v=value), value=value, unit="percent of replacement cost",
            period="2023" if key == "2023" else "2033", kind="policy",
            method=f"Read from the levels of service tables of {DOC25}.",
            confidence="provisional", caveats=cav))

    # ---- 2022 plan ----------------------------------------------------------------------------------
    b = led.arc(P22)
    if "Ottawa" not in b.flat:
        raise ExtractError("2022 plan does not name Ottawa")
    b.require(r"Transportation Asset Management Plan March 2022 Version 1\.1", "2022 plan title")
    b.require(r"the City has created this frst version of its Transportation Asset Management Plan", "first version")
    km, lkm, rc22 = b.groups(r"Roads Bridges and Bridge Culverts Inventory ([\d,]+) km / ([\d,]+) lane-km .{0,60}?"
                             r"Replacement Costs \$([\d.]+) Billion", "2022 road inventory")
    km, lkm, rc22 = num(km), num(lkm), num(rc22)
    claims.append(led.base(
        P22, id="ott-2022-roads-lane-km",
        statement=f"Ottawa's 2022 asset management plan counts {lkm:,} lane-kilometres of roads over {km:,} kilometres.",
        value=lkm, unit="lane-kilometres", period="2022", kind="policy",
        method=f"Read from the inventory and valuation summary of {DOC22}.",
        confidence="provisional",
        caveats="The 2025 plan counts more lane-kilometres on asset data from March 2024."))
    claims.append(led.base(
        P22, id="ott-2022-roads-replacement-cost",
        statement=f"Ottawa's 2022 asset management plan puts the replacement cost of its roads at {rc22} billion Canadian "
                  "dollars.",
        value=rc22, unit="billion Canadian dollars", period="2022", kind="policy",
        method=f"Read from the inventory and valuation summary of {DOC22}.",
        confidence="provisional",
        caveats="A valuation, not spending; the price year is not stated, so it is not comparable with the 2025 plan's "
                "figure in 2024 dollars."))
    p22 = num(b.get(r"For paved roads, the average pavement condition index value (\d+) pathways will be kept",
                    "2022 plan PQI"))
    if p22 != hist:
        raise ExtractError(f"2022 plan PQI {p22} differs from the 2025 plan's 2019 figure {hist}")

    row = b.groups(r"Roads \(integrated program\) \$([\d.]+) M \$([\d.]+) M - Roads City Freeway - \(resurfacing and "
                   r"Arterials \$([\d.]+) M preservation\) \$([\d.,]+) M \$([\d.,]+) M Collectors \$([\d.]+) M Local Roads "
                   r"and Lanes \$([\d.]+) M", "2022 renewal funding difference")
    integ, integ_need, art, plan, cost, col, loc = (money(x) for x in row)
    if round(cost - plan, 1) != round(art + col + loc, 1):
        raise ExtractError("road class differences do not add up to cost less planned investment")
    ten = ("Ten-year figures from the city's first plan under the provincial regulation; the price year is not stated. "
           "The planned investment follows the 2017 Long Range Financial Plan, which prioritizes critical roads such as the "
           "freeway and arterials, while the provincial basis costs holding every road at its current level of service.")
    claims.append(led.base(
        P22, id="ott-2022-road-resurfacing-planned-10yr",
        statement=f"Ottawa's 2022 asset management plan counts {fmt(plan)} million Canadian dollars of planned ten-year "
                  "investment in road resurfacing and preservation.",
        value=plan, unit="million Canadian dollars", period="10 years from the 2022 plan", kind="spending",
        method=f"Read from the ten-year planned investments table of {DOC22}.",
        confidence="provisional", caveats="Planned, not spent. " + ten))
    claims.append(led.base(
        P22, id="ott-2022-road-resurfacing-cost-current-los-10yr",
        statement=f"Ottawa's 2022 asset management plan estimates that holding all roads at their current level of service "
                  f"would cost {fmt(cost)} million Canadian dollars in resurfacing and preservation over ten years.",
        value=cost, unit="million Canadian dollars", period="10 years from the 2022 plan", kind="spending",
        method=f"Read from the ten-year planned investments table of {DOC22}.",
        confidence="provisional", caveats="A preliminary estimate of need, not money budgeted. " + ten))
    for key, label, value in (("arterials", "arterials", art), ("collectors", "collectors", col),
                              ("local-roads", "local roads and lanes", loc)):
        claims.append(led.base(
            P22, id=f"ott-2022-road-funding-difference-{key}-10yr",
            statement=f"Ottawa's 2022 asset management plan finds a ten-year renewal funding difference of {fmt(value)} "
                      f"million Canadian dollars for {label}.",
            value=value, unit="million Canadian dollars", period="10 years from the 2022 plan", kind="backlog",
            method=f"Read from the ten-year planned investments table of {DOC22}; the three road classes add up to the "
                   "estimated cost less the planned investment.",
            confidence="provisional",
            caveats="The City Freeway shows no difference. " + ten))
    b.require(r"Roads \(integrated program\) \$510\.9 M \$510\.9 M -", "integrated program equal")
    if integ != integ_need:
        raise ExtractError("integrated program planned and cost differ")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

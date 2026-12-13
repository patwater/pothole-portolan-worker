#!/usr/bin/env python3
"""Extract behavior for Austin: derive claims from archived copies in sources/.

The archived record with numbers is Austin Transportation and Public Works' Right of Way Asset Management
Plan (RAMP) presentation of 6 January 2026 (council document 465119). Its streets slides give the FY25
condition of the network in lane miles by letter grade, the share graded satisfactory against the goal,
satisfactory shares by functional class, and the planned FY26 maintenance by treatment. The street
maintenance program page states the 80 per cent goal in words.

Not written: the open data pages describe yearly aggregated condition tables (FY2018 onward, and FY2018 to
FY2019 by council district, marked draft) but hold no values; the segment-level condition layer refused by
robots.txt; the catalog entries for the M-E-8 measures and for 311 requests answered 404, so there are no
request counts or repair times. The treatment costs per lane mile are unit costs, not spending.

Run with: python3 -I scripts/extract_austin.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "austin"
RAMP = "austin-council-doc-465119"
SCALE = ("Letter condition grade: A excellent, B good, C fair, D poor, F failed; grades A to C count as "
         "satisfactory and D and F as unsatisfactory")
METHOD = ("Not described in the RAMP presentation. The city's open data description of its street condition "
          "tables says a contract vendor surveys one third to one half of the city each year and that each "
          "year's reported value aggregates the three most recent survey years.")


def build(root):
    led = Ledger(root, SLUG)
    r = led.arc(RAMP)
    r.require(r"Right of Way Asset Management Plan \(RAMP\) Austin Transportation and Public Works \| January 6, "
              r"2026", "title and date")
    network = num(r.get(r"([\d,]+) lane miles of streets", "network lane miles"))
    g = r.groups(r"Acceptability Condition Grade Lane Miles Goal FY25 A - Excellent ([\d,]+) .{0,60}?B - Good "
                 r"([\d,]+) ([\d.]+)% ([\d.]+)% .{0,60}?C - Fair ([\d,]+) (\d+)% (\d+)% (\d+)% .{0,60}?D - Poor "
                 r"([\d,]+) .{0,60}?Unsatisfactory ([\d.]+)% F - Failed ([\d,]+)", "grade table")
    a, b, goal, sat, c, art, col, res, d, unsat, f = (num(g[0]), num(g[1]), float(g[2]), float(g[3]), num(g[4]),
                                                      int(g[5]), int(g[6]), int(g[7]), num(g[8]), float(g[9]),
                                                      num(g[10]))
    graded = a + b + c + d + f
    if round(100 * (a + b + c) / graded, 1) != sat or round(sat + unsat, 1) != 100.0:
        raise ExtractError(f"grade table does not reproduce the satisfactory share: {g}")
    r.require(r"Condition by Functional Class Satisfactory B - Good .{0,40}?Arterial Collector Residential", "classes")

    def ci(name):
        return dict(name=name, scale=SCALE, survey_year="FY2025", network_share_surveyed="not stated",
                    survey_method=METHOD)

    cover = (f"The grade table covers {graded:,} lane miles; the same presentation gives the network as {network:,} "
             "lane miles. City-maintained streets only; state highways are not included.")
    claims = [led.base(
        RAMP, id="austin-streets-satisfactory-share-fy25",
        statement=f"{sat} per cent of Austin's street lane miles were graded satisfactory (A to C) in FY25, "
                  f"against a goal of {goal:.0f} per cent, according to the city's January 2026 asset "
                  "management plan.",
        value=sat, unit="per cent of lane miles graded A to C", period="FY2025", kind="measured_condition",
        condition_index=ci("Street condition grade, Austin Transportation and Public Works"),
        method="Read from the Streets Condition slide of the RAMP presentation; recomputed from the lane miles by "
               "grade, which give the same share.",
        confidence="provisional",
        caveats=cover)]
    claims.append(led.base(
        RAMP, id="austin-streets-failed-lane-miles-fy25",
        statement=f"{f:,} lane miles of Austin's streets were graded F (failed) and {d:,} D (poor) in FY25, "
                  "according to the city's January 2026 asset management plan.",
        value=f, unit="lane miles graded F", period="FY2025", kind="measured_condition",
        condition_index=ci("Street condition grade, Austin Transportation and Public Works"),
        method="Read from the lane-miles column of the Streets Condition slide of the RAMP presentation.",
        confidence="provisional",
        caveats=cover + f" Together D and F make up {unsat} per cent of graded lane miles."))
    claims.append(led.base(
        RAMP, id="austin-arterials-satisfactory-share-fy25",
        statement=f"{art} per cent of Austin's arterial streets were graded satisfactory in FY25, against {col} per "
                  f"cent of collectors and {res} per cent of residential streets, according to the city's January "
                  "2026 asset management plan.",
        value=art, unit="per cent of arterials graded satisfactory", period="FY2025", kind="measured_condition",
        condition_index=ci("Street condition grade by functional class, Austin Transportation and Public Works"),
        method="Read from the Condition by Functional Class panel of the Streets Condition slide.",
        confidence="provisional",
        caveats="The slide does not say whether the shares are of lane miles or of segments. " + cover))

    page = led.arc("austin-preventative-maintenance")
    pg = int(page.get(r"Our goal is to maintain at least (\d+) percent of Austin's streets in fair or better "
                      r"condition\.", "goal on program page"))
    if pg != goal:
        raise ExtractError("program page goal differs from the RAMP goal")
    claims.append(led.base(
        "austin-preventative-maintenance", id="austin-pavement-condition-goal",
        statement=f"Austin's goal is to keep at least {pg} per cent of its streets in fair or better condition, "
                  "according to the city's street maintenance program page.",
        value=pg, unit="per cent of streets fair or better (goal)", period="stated December 2026", kind="policy",
        method="Read from the street maintenance program page; the RAMP presentation gives the same goal.",
        confidence="provisional",
        caveats="A goal, not a measurement."))

    plan = r.groups(r"Crack Seal (\d+) miles .{0,80}?Fog Seal (\d+) miles .{0,80}?Seal Coat (\d+) miles .{0,80}?"
                    r"Overlay (\d+) miles .{0,80}?Total (\d+) miles", "FY26 plan")
    parts, total = [int(x) for x in plan[:4]], int(plan[4])
    if sum(parts) != total:
        raise ExtractError(f"FY26 plan does not add up: {plan}")
    claims.append(led.base(
        RAMP, id="austin-street-maintenance-planned-fy26",
        statement=f"Austin planned {total} lane miles of street maintenance for FY26, mostly crack seal, fog seal "
                  "and seal coat, according to the city's January 2026 asset management plan.",
        value=total, unit="lane miles planned", period="FY2026", kind="program_output",
        method="Read from the Planned FY26 Maintenance list on the Streets slide; the four treatments were checked "
               "to sum to the total.",
        confidence="provisional",
        caveats=f"A plan, not work done. Crack seal {parts[0]}, fog seal {parts[1]}, seal coat {parts[2]} and "
                f"overlay {parts[3]} lane miles; the slide labels them miles and the overview lane miles."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

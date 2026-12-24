#!/usr/bin/env python3
"""Extract behavior for New York: derive claims from archived copies in sources/.

Every current New York source failed to fetch on 2026-12-13: the Mayor's Management Report and
Preliminary MMR DOT chapters, the pothole work orders metadata PDF and the mayor's September 2026
release. The three open data pages that were archived are catalog pages; the only figures in them
are the street pavement rating scale, which this version records as two policy claims.
What remains are three NYC Comptroller audit pages, which quote the MMR and report the auditors'
own samples. This version takes its claims from the two pothole audits (2002 and 2016). The 2012
audit of DOT's MMR indicators holds no pothole figure; its finding is kept in the notes.

The figures are therefore historical, Fiscal Years 2001 to 2015. Aggregate queries on the city's
311, closed pothole work order and street pavement rating datasets wait on proposal
queue/proposals/2026-12-13-002-register-new-york-datasets.md (see cities/new-york/notes.md).

Run with: python3 -I scripts/extract_new_york.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "new-york"
FY2015 = "FY2015 (July 1, 2014 to June 30, 2015)"
MMR_DUPLICATES = ("The audit found that the FY2015 list of repaired potholes from DOT's Field Information Tracking System "
                  "(FITS) held duplicates and triplicates that inflated the count, and further inaccuracies in the repair "
                  "data DOT uses for the MMR.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Comptroller audit ME15-114A, June 29, 2016: tracking of pothole repairs, FY2015 ----------
    trk_id = "comptroller-pothole-tracking-audit"
    trk = led.arc(trk_id)
    trk.require(r"Audit Report on the Department of Transportation['’]s Tracking of Pothole Repairs June 29, 2016 \| ME15-114A",
                "audit title, date and number")
    trk.require(r"The audit scope was Fiscal Year 2015, July 1, 2014, through June 30, 2015", "audit scope")
    total, local, arterial = (num(x) for x in trk.groups(
        r"DOT repaired ([\d,]+) potholes Citywide during Fiscal Year 2015\. These potholes included ([\d,]+) located on "
        r"local streets and ([\d,]+) located on the arterial highway system", "MMR FY2015 potholes repaired"))
    if local + arterial != total:
        raise ExtractError(f"FY2015 local {local} plus arterial {arterial} does not equal the total {total}")
    bridge = num(trk.get(r"DOT informed us that ([\d,]+) bridge pothole repairs were completed during Fiscal Year 2015",
                         "bridge pothole repairs"))
    trk.require(r"In addition to the 370,204 street pothole repairs and 90,289 highway pothole repairs that were reported in the MMR",
                "footnote naming the MMR figures")
    mmr_quote = ("The figure is the Mayor's Management Report's, as quoted in the Comptroller's 2016 audit; the MMR itself "
                 "could not be fetched. ")
    claims.append(led.base(
        trk_id, id="nyc-potholes-repaired-fy2015",
        statement=f"The Mayor's Management Report states that DOT repaired {total:,} potholes citywide in Fiscal Year 2015.",
        value=total, unit="potholes repaired", period=FY2015, kind="program_output",
        method="Read from the executive summary of Comptroller audit ME15-114A, which quotes the MMR.",
        confidence="provisional", caveats=mmr_quote + MMR_DUPLICATES))
    for key, value, where in (("local", local, "on local streets"), ("arterial", arterial, "on the arterial highway system")):
        claims.append(led.base(
            trk_id, id=f"nyc-potholes-repaired-{key}-fy2015",
            statement=f"The Mayor's Management Report states that DOT repaired {value:,} potholes {where} in Fiscal Year 2015.",
            value=value, unit="potholes repaired", period=FY2015, kind="program_output",
            method=f"Read from the executive summary of Comptroller audit ME15-114A; the local and arterial figures add to the "
                   f"citywide {total:,}.",
            confidence="provisional", caveats=mmr_quote + MMR_DUPLICATES))
    claims.append(led.base(
        trk_id, id="nyc-bridge-pothole-repairs-fy2015",
        statement=f"DOT told the Comptroller's auditors that its Division of Bridges completed {bridge:,} pothole repairs in "
                  "Fiscal Year 2015, beyond the MMR's street and highway counts.",
        value=bridge, unit="potholes repaired", period=FY2015, kind="program_output",
        method="Read from footnote 1 of Comptroller audit ME15-114A.",
        confidence="provisional",
        caveats="Reported by DOT to the auditors and not published in the MMR. The audit found that the Division of Bridges "
                "did not track the timeliness of its repairs."))
    share = num(trk.get(r"Potholes on arterial highways and bridges accounted for about (\d+) percent of all pothole repairs",
                        "arterial and bridge share"))
    claims.append(led.base(
        trk_id, id="nyc-arterial-bridge-share-fy2015",
        statement=f"Potholes on arterial highways and bridges were about {share} percent of all pothole repairs DOT made in "
                  "Fiscal Year 2015, according to the Comptroller's audit.",
        value=share, unit="percent of pothole repairs", period=FY2015, kind="program_output",
        method="Read from the audit findings of Comptroller audit ME15-114A, which gives the share as about 20 percent.",
        confidence="provisional",
        caveats="An approximate share stated by the auditors. The audit found that neither the Arterial Maintenance Unit nor "
                "the Division of Bridges tracked how long their repairs took."))
    avg = trk.get(r"The MMR reported that it took an average of ([\d.]+) days in both Fiscal Years 2014 and 2015 to repair a "
                  r"reported pothole located on a local street", "average days to repair, local streets")
    for fy, label in (("2014", "FY2014 (July 1, 2013 to June 30, 2014)"), ("2015", FY2015)):
        claims.append(led.base(
            trk_id, id=f"nyc-local-pothole-avg-days-fy{fy}",
            statement=f"The Mayor's Management Report states that DOT took an average of {avg} days to repair a reported "
                      f"pothole on a local street in Fiscal Year {fy}.",
            value=float(avg), unit="days", period=label, kind="response_time",
            method="Read from the executive summary of Comptroller audit ME15-114A, which quotes the MMR's figure for both "
                   "fiscal years.",
            confidence="provisional",
            caveats=mmr_quote + "It covers local streets only; the audit found that repair times on arterial highways and "
                    "bridges were not tracked. The audit also found the repair data behind the MMR inaccurate in places."))
    mid, late, lo, hi = trk.groups(
        r"The audit found that ([\d.]+) percent of reported potholes were repaired in 16 to 30 days, and ([\d.]+) percent took "
        r"more than 30 days to repair, ranging from (\d+) to (\d+) days", "repair time distribution")
    trk.require(r"almost 10 percent of the street potholes reported in Fiscal Year 2015 were repaired more than 15 days after "
                r"the date of the report", "share past 15 days")
    scope = ("The auditors' analysis of street potholes tracked by DOT's Street Maintenance Unit in FY2015; arterial "
             "highway and bridge repairs were not tracked and are not included. ")
    claims.append(led.base(
        trk_id, id="nyc-street-potholes-16-30-days-fy2015",
        statement=f"The Comptroller's audit found that {mid} percent of reported street potholes in Fiscal Year 2015 were "
                  "repaired 16 to 30 days after they were reported.",
        value=float(mid), unit="percent of reported street potholes", period=FY2015, kind="response_time",
        method="Read from the audit findings of Comptroller audit ME15-114A.",
        confidence="provisional",
        caveats=scope + "Repairs after day 15 fall outside the window in which the city is shielded from pothole damage "
                        "claims under Administrative Code §7-201(c)(2)."))
    claims.append(led.base(
        trk_id, id="nyc-street-potholes-over-30-days-fy2015",
        statement=f"The Comptroller's audit found that {late} percent of reported street potholes in Fiscal Year 2015 took "
                  f"more than 30 days to repair, from {lo} to {hi} days.",
        value=float(late), unit="percent of reported street potholes", period=FY2015, kind="response_time",
        method="Read from the audit findings of Comptroller audit ME15-114A.",
        confidence="provisional", caveats=scope.strip()))
    goal = num(trk.get(r"DOT['’]s stated goal is to repair each reported pothole within (\d+) days", "DOT goal"))
    window = num(trk.get(r"Administrative Code §7-201\(c\)\(2\) states that the City is shielded from civil actions brought "
                         r"against it for pothole-related damages as long as potholes are repaired within (\d+) days",
                         "liability window"))
    trk.require(r"Revise its timeliness goal for pothole repairs from 30 to 15 days", "recommendation on the goal")
    trk.require(r"DOT agreed with three of our recommendations and disagreed with five", "DOT response")
    claims.append(led.base(
        trk_id, id="nyc-pothole-repair-goal-days-2016",
        statement=f"At the time of the Comptroller's 2016 audit, DOT's stated goal was to repair each reported pothole within "
                  f"{goal} days.",
        value=goal, unit="days", period="2016", kind="policy",
        method="Read from the executive summary of Comptroller audit ME15-114A.",
        confidence="provisional",
        caveats="The audit recommended cutting the goal to 15 days to match the liability window; DOT agreed with three of "
                "the audit's eight recommendations and disagreed with five. Whether the goal has changed since 2016 is not "
                "known from this source."))
    claims.append(led.base(
        trk_id, id="nyc-pothole-liability-window-days",
        statement=f"New York City Administrative Code §7-201(c)(2) shields the city from civil actions over pothole damage "
                  f"when a pothole is repaired within {window} days of a complaint, as the Comptroller's 2016 audit describes it.",
        value=window, unit="days", period="2016", kind="policy",
        method="Read from the executive summary of Comptroller audit ME15-114A.",
        confidence="provisional",
        caveats="The audit's paraphrase of the code; the code itself was not fetched."))

    # ---- Comptroller audit MJ02-119A, November 14, 2002: pothole repair program -----------------
    rep_id = "comptroller-pothole-repair-audit"
    rep = led.arc(rep_id)
    rep.require(r"Pothole Repair Program November 14, 2002 \| MJ02-119A", "audit title, date and number")
    fy02 = num(rep.get(r"For Fiscal Year 2002, the Mayor['’]s Management Report \(MMR\) reported that DOT repaired ([\d,]+) "
                       r"potholes citywide", "MMR FY2002 potholes repaired"))
    claims.append(led.base(
        rep_id, id="nyc-potholes-repaired-fy2002",
        statement=f"The Mayor's Management Report states that DOT repaired {fy02:,} potholes citywide in Fiscal Year 2002.",
        value=fy02, unit="potholes repaired", period="FY2002 (July 1, 2001 to June 30, 2002)", kind="program_output",
        method="Read from the executive summary of Comptroller audit MJ02-119A, which quotes the MMR.",
        confidence="provisional",
        caveats="The MMR's figure, as quoted by the audit. The audit found that FITS, the source of the figure, missed some "
                "completed repairs and closed some orders more than once, and so questioned the accuracy of the published "
                "figures. Not comparable with the FY2015 count without knowing whether the counting rules changed."))
    std = num(rep.get(r"DOT has an informal standard—to complete (\d+) percent of repair orders within 30 days", "informal standard"))
    claims.append(led.base(
        rep_id, id="nyc-pothole-informal-standard-2002",
        statement=f"In 2002 DOT's informal standard, used for reporting in the MMR, was to complete {std} percent of pothole "
                  "repair orders within 30 days.",
        value=std, unit="percent of repair orders", period="2002", kind="policy",
        method="Read from the executive summary of Comptroller audit MJ02-119A.",
        confidence="provisional",
        caveats="The auditors called the 30-day component arbitrary and noted that the standard said nothing of the other "
                "35 percent of orders. DOT generally agreed with the audit's eight recommendations but disagreed with this "
                "finding."))
    n, done, pct, days = rep.groups(
        r"we took a sample of ([\d,]+) pothole repair orders and concluded that DOT completed ([\d,]+) \((\d+)%\) of them in "
        r"(\d+) days on average", "sample result")
    lo2, hi2 = rep.groups(r"The number of days that the completed repair orders had been open ranged from (one|\d+) to "
                          r"([\d,]+) \(seven years\)", "sample range")
    rep.require(r"we reviewed 1,788 open pothole repair orders from December 2000, April 2001, and May 2001",
                "sample months")
    claims.append(led.base(
        rep_id, id="nyc-pothole-sample-avg-days-fy2001",
        statement=f"In a Comptroller's sample of {n} pothole repair orders open in Fiscal Year 2001, DOT completed {done} of "
                  f"them in an average of {days} days.",
        value=num(days), unit="days", period="FY2001 (December 2000, April 2001 and May 2001)", kind="response_time",
        method="Read from the executive summary of Comptroller audit MJ02-119A: a sample of open repair orders from three "
               "months of FY2001, followed until April 16, 2002.",
        confidence="provisional",
        caveats=f"An audit sample, not a citywide measure. The completed orders ({pct} percent of the sample) had been open "
                f"from {lo2} to {hi2.replace(',', '')} days; 14 orders were still open on April 16, 2002."))

    # ---- Street Pavement Ratings catalog page: the rating scale --------------------------------------
    pr_id = "nyc-street-pavement-rating"
    pr = led.arc(pr_id)
    pr.require(r"Street Pavement Ratings Published by data\.cityofnewyork\.us", "catalog title")
    good, fair_lo, fair_hi, poor_lo, poor_hi = pr.groups(
        r"Ratings are based on a scale from 1 to 10, and results are grouped in the following categories: - Good \(%\) - "
        r"ratings of (\d+)\.00 to 10 - Fair \(%\) - ratings of (\d+)\.00 to (\d+)\.00 \(except on local streets where a 7 "
        r"is good\) - Poor \(%\) - ratings of (\d+)\.00 to (\d+)\.00", "rating categories")
    if (int(fair_lo), int(fair_hi), int(poor_lo)) != (int(poor_hi) + 1, int(good) - 1, 1):
        raise ExtractError("pavement rating bands are not contiguous")
    pr.require(r"Inspectors rate roadway pavement conditions throughout the five boroughs", "rating method")
    scale = ("NYC DOT's catalog description of the Street Pavement Ratings dataset, as retrieved in 2026. Inspectors rate "
             "pavement on a 1 to 10 scale; fair is 4 to 7, except that on local streets a 7 counts as good. The catalog "
             "page gives no shares, no survey year and no share of streets rated.")
    for key, value, label in (("good-min", int(good), f"rates a street good from {good} to 10"),
                              ("poor-max", int(poor_hi), f"rates a street poor from 1 to {poor_hi}")):
        claims.append(led.base(
            pr_id, id=f"nyc-pavement-rating-{key}",
            statement=f"New York City's street pavement rating, a 1 to 10 scale set by inspectors, {label}, as the dataset's "
                      "2026 catalog description states.",
            value=value, unit="rating points (1 to 10 scale)", period="2026 (catalog description)", kind="policy",
            method="Read from the description on the data.gov catalog page for the Street Pavement Ratings dataset: Good 8.00 "
                   "to 10, Fair 4.00 to 7.00 (7 is good on local streets), Poor 1.00 to 3.00.",
            confidence="provisional", caveats=scale))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

#!/usr/bin/env python3
"""Extract behavior for Nairobi: derive claims from archived copies in sources/.

Nairobi is the pilot's sparse-data city, and only one archived source carries figures: Nairobi
City County's submitted 2024/25 budget estimates (April 2024). Its figures are in Kenya shillings,
which the publish check's kind_units test does not yet read as a currency (proposal
2026-12-13-001), so the shilling spending claims are built here and held back by extract_common:
they are printed as HELD and written once the check accepts the currency. What is written now is
the Mobility and Works vote's share of the county budget, printed in the same table as a
percentage, which needs no currency.

The other archived sources hold no figure that can be used. The two Auditor-General entries are
Parliament library item pages whose report PDFs were not archived; their pages give titles and
dates only. The Kenya Roads Board programmes, which may give road condition, could not be fetched,
and the urban roads authority's accounts returned 404. The two news stories are leads, not sources
of claims. See cities/nairobi/notes.md.

Run with: python3 -I scripts/extract_nairobi.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "nairobi"
BUDGET = "nairobi-budget-2024-25"
DOC = "Nairobi City County's 2024/25 revenue and expenditure estimates as submitted to the County Assembly"
FY = "2024/25 (fiscal year, July to June)"
KES = "Kenya shillings"
SUBMITTED = ("The budget as submitted to the County Assembly in April 2024; the approved budget and actual spending may "
             "differ, and neither was archived.")
SECTOR = ("The Mobility and Works vote covers roads and storm water drainage, electrical engineering, building works, "
          "transport and traffic management, not road maintenance alone. Roads that the Kenya Urban Roads Authority "
          "maintains in Nairobi are funded nationally and are not in the county budget.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []
    b = led.arc(BUDGET)
    b.require(r"2024/25FY NCCG SUBMITTED BUDGET", "submitted budget footer")
    b.require(r"2024/25 FY BUDGET SUMMARY BY VOTES", "summary by votes")

    # ---- Summary by votes: Mobility and Works, with its share of the county total ----------------------
    rec, dev, tot, s_rec, s_dev, s_tot = b.groups(
        r"5334000000 MOBILITY AND WORKS ([\d,]+) ([\d,]+) ([\d,]+) (\d+\.\d\d) (\d+\.\d\d) (\d+\.\d\d)", "Mobility and Works vote")
    rec, dev, tot = num(rec), num(dev), num(tot)
    if rec + dev != tot:
        raise ExtractError(f"Mobility and Works recurrent {rec} + development {dev} differ from total {tot}")
    c_rec, c_dev, c_tot = (num(x) for x in b.groups(
        r"5310000000 NAIROBI COUNTY 20 GOVERNMENT ([\d,]+) ([\d,]+) ([\d,]+) 100 100 100", "county total row"))
    for share, part, whole in ((s_dev, dev, c_dev), (s_tot, tot, c_tot)):
        if abs(round(100 * part / whole, 2) - float(share)) > 0.011:
            raise ExtractError(f"printed share {share} does not match {part} / {whole}")
    for key, share, label in (("total", s_tot, "total budget"), ("development", s_dev, "development budget")):
        claims.append(led.base(
            BUDGET, id=f"nbo-mobility-works-share-{key}-2024-25",
            statement=f"Nairobi City County's submitted 2024/25 budget allocates {float(share)} percent of its {label} to the "
                      "Mobility and Works vote, which includes roads.",
            value=float(share), unit=f"percent of the county {label}", period=FY, kind="policy",
            method=f"Read from the '% of total' columns of the budget summary by votes in {DOC}, row 5334000000 Mobility and "
                   f"Works ({'Total' if key == 'total' else 'Devt'} column); checked against the shilling figures in the same row "
                   "and the county total row.",
            confidence="provisional",
            caveats=SECTOR + " " + SUBMITTED + " A share of a planned budget, not money spent."))
    claims.append(led.base(
        BUDGET, id="nbo-mobility-works-budget-2024-25",
        statement=f"Nairobi City County's submitted 2024/25 budget allocates {tot:,} Kenya shillings to the Mobility and Works vote.",
        value=tot, unit=KES, period=FY, kind="spending",
        method=f"Read from the budget summary by votes in {DOC}, row 5334000000 Mobility and Works: recurrent {rec:,}, "
               f"development {dev:,}, total {tot:,}.",
        confidence="provisional", caveats=SECTOR + " " + SUBMITTED))

    # ---- Programmes and sub-programmes: the Roads delivery unit -----------------------------------------
    r_rec, r_dev, r_tot = (num(x) for x in b.groups(
        r"Sp19\.1 Road and storm water 5334000200 Roads ([\d,]+) ([\d,]+) ([\d,]+)", "Roads delivery unit"))
    if r_rec + r_dev != r_tot:
        raise ExtractError("Roads delivery unit recurrent and development do not sum to its total")
    claims.append(led.base(
        BUDGET, id="nbo-roads-unit-budget-2024-25",
        statement=f"Nairobi City County's submitted 2024/25 budget allocates {r_tot:,} Kenya shillings to its Roads delivery unit "
                  "(sub-programme 19.1, road and storm water drainage).",
        value=r_tot, unit=KES, period=FY, kind="spending",
        method=f"Read from the budget by programmes and sub-programmes in {DOC}: Sp19.1 Road and storm water drainage, delivery "
               f"unit 5334000200 Roads, recurrent {r_rec:,}, development {r_dev:,}, total {r_tot:,}.",
        confidence="provisional",
        caveats="Includes storm water drainage and new road construction and upgrading, not pothole repair alone. " + SUBMITTED))

    # ---- Road Maintenance Levy Fund: the fuel levy share passed to the county ---------------------------
    rmlf = num(b.get(r"11 Road Maintenance Levy Fund ([\d,]+)", "Road Maintenance Levy Fund revenue line"))
    rmf = num(b.get(r"RMF Projects 5334000200 Roads ([\d,]+)", "RMF projects line"))
    if rmf != rmlf:
        raise ExtractError(f"RMF projects {rmf} differ from the levy revenue line {rmlf}")
    claims.append(led.base(
        BUDGET, id="nbo-road-maintenance-levy-2024-25",
        statement=f"Nairobi City County's submitted 2024/25 budget expects {rmlf:,} Kenya shillings from the Road Maintenance Levy "
                  "Fund and budgets the same amount for RMF road projects.",
        value=rmlf, unit=KES, period=FY, kind="spending",
        method=f"Read from line 11 of the fiscal framework in {DOC} (Road Maintenance Levy Fund) and the 'RMF Projects' line of the "
               "list of development projects under 5334000200 Roads; the two agree.",
        confidence="provisional",
        caveats="The levy is a national fuel levy shared out by the Kenya Roads Board; the line is an expected receipt. " + SUBMITTED))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

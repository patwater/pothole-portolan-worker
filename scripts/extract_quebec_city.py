#!/usr/bin/env python3
"""Extract behavior for Quebec City: derive claims from archived copies in sources/.

All sources are in French and from the Ville de Québec. Four of them carry usable figures.

- The 2026 asset portrait (Portrait annuel des actifs 2026, published with the 2027 budget): the length of
  roadway (chaussée) in the inventory, its replacement value and its ten-year investment needs, each read from
  the portrait's tables and cross-checked between the summary table and the engineering department's table; and
  the stated interval of the periodic roadway inspections. The 2027 detailed budget repeats the roadway length
  for the 2025 infrastructure inventory, which is checked too.
- The 2027 detailed budget: the operating budget increase for more roadway paving and sidewalk repair.
- The 311 statistics page: the daily volume of telephone and email requests to 311, all subjects.

French numbers group thousands with a space and use a comma for decimals (5 092,5).

Not written: the pothole page and the street works hub describe reporting and repair in words, with no count;
the two pages of residents' requests by season and by neighbourhood link to dashboards that were not archived,
so they hold no pothole count; the spring 2026 satisfaction survey measures opinion, which is neither condition
nor requests; the city's pre-budget brief and the capital plan page give figures for all assets or all
investment, not roads; the auditor general's 2025 report and list of reports have no roads chapter.

Run with: python3 -I scripts/extract_quebec_city.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, run  # noqa: E402

SLUG = "quebec-city"
PORT = "quebec-city-budget-2027-portrait"
DET = "quebec-city-budget-2027-detaille"
REQ = "quebec-city-demandes-citoyens-saison"
FR = r"\d{1,3}(?: \d{3})*(?:,\d+)?"
MCAD = "million Canadian dollars"


def fr(s):
    if not re.fullmatch(FR, s):
        raise ExtractError(f"not a French number: {s!r}")
    s = s.replace(" ", "").replace(",", ".")
    return int(s) if re.fullmatch(r"\d+", s) else float(s)


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- 2026 asset portrait ----------------------------------------------------------------------------
    pt = led.arc(PORT)
    pt.require(r"Portrait annuel des actifs 2026", "title")
    km = fr(pt.get(rf"Infrastructures civiles Chaussée ({FR}) km", "roadway length, table 1"))
    det = led.arc(DET)
    km_det = fr(det.get(rf"Bilan des infrastructures pour l'année 2025 : SUPERFICIE › ({FR}) km", "budget repeat"))
    if km_det != km:
        raise ExtractError(f"roadway length {km} in the portrait, {km_det} in the budget")
    rv2, need2 = (fr(x) for x in pt.groups(rf"Infrastructures civiles Chaussée ({FR}) ({FR}) Dépôts à neige", "table 2"))
    rv6, need6 = (fr(x) for x in pt.groups(rf"\(10 ans\) Chaussée ({FR}) ({FR}) Lampadaires", "table 6"))
    if (rv2, need2) != (rv6, need6):
        raise ExtractError(f"table 2 {rv2, need2} differs from table 6 {rv6, need6}")
    pt.require(r"ont été majorées d'un facteur d'indexation de 2,9 %", "indexation to 2026")
    port = ("From the city's 2026 asset portrait, which updates its 2025 infrastructure inventory (bilan des "
            "infrastructures 2025).")
    claims.append(led.base(
        PORT, id="quebec-city-roadway-length-2026",
        statement=f"Quebec City's 2026 asset portrait lists {km} km of roadway (chaussée) among its civil "
                  "infrastructure.",
        value=km, unit="km of roadway", period="2026 portrait (2025 inventory)", kind="policy",
        method="Read from the Chaussée row of Table 1, the inventory by asset family; the 2027 detailed budget "
               "gives the same length for its 2025 inventory of road infrastructure.",
        confidence="provisional",
        caveats=port + " The portrait does not say whether the figure is centreline or lane length. Highways and "
                       "their ramps are maintained by the provincial transport ministry, according to the city's "
                       "pothole page."))
    claims.append(led.base(
        PORT, id="quebec-city-roadway-replacement-value-2026",
        statement=f"Quebec City's 2026 asset portrait puts the replacement value of its roadway at {rv2} million "
                  "Canadian dollars.",
        value=rv2, unit=MCAD, period="2026 portrait (2026 dollars)", kind="policy",
        method="Read from the Chaussée row of Table 2 (all asset families) and of Table 6 (the engineering "
               "department's assets), which agree.",
        confidence="provisional",
        caveats=port + " Estimated from a three-year moving average of industry unit costs and indexed by 2.9 "
                       "percent to 2026 costs. A valuation, not spending."))
    claims.append(led.base(
        PORT, id="quebec-city-roadway-investment-needs-10y",
        statement=f"Quebec City's 2026 asset portrait estimates the investment its roadway needs over ten years at "
                  f"{need2} million Canadian dollars.",
        value=need2, unit=MCAD, period="ten years from 2026", kind="backlog",
        method="Read from the Chaussée row of Table 2 and of Table 6, column 'Besoins en investissements (10 ans)', "
               "which agree.",
        confidence="provisional",
        caveats=port + " Combines two estimates the portrait defines: renewal of roadway reaching the end of its "
                       "life within ten years, projected from its present state on theoretical deterioration "
                       "curves, and the accumulated maintenance deficit on roadway that is already worn out. A "
                       "need estimate, not money budgeted or spent."))
    lo, hi = pt.groups(r"celui des chaussées, des trottoirs et du réseau cyclable repose sur des inspections "
                       r"périodiques réalisées tous les (trois) à (cinq) ans", "inspection interval")
    pt.require(r"Voirie • Taux de fissuration • Orniérage • Capacité structurale • Confort au roulement",
               "roadway criteria")
    claims.append(led.base(
        PORT, id="quebec-city-roadway-inspection-interval",
        statement="Quebec City's 2026 asset portrait says the condition of its roadway rests on periodic "
                  "inspections carried out every 3 to 5 years, rating cracking, rutting, structural capacity and "
                  "ride comfort.",
        value="3 to 5", unit="years between periodic roadway inspections", period="stated in the 2026 portrait",
        kind="policy",
        method=f"Read from 'inspections périodiques réalisées tous les {lo} à {hi} ans' and the roadway (Voirie) row "
               "of Table 7, the structural and functional criteria by asset type.",
        confidence="provisional",
        caveats="A statement of method. The portrait gives no condition index, score or share of roadway by "
                "condition, and does not name the index or say when the roadway was last inspected."))

    # ---- 2027 detailed budget: paving increase ----------------------------------------------------------
    det.require(r"Budget 2027", "budget title")
    inc = fr(det.get(rf"Hausse 2027 Assurer les déplacements des personnes et des biens Hausse des travaux de pavage "
                     rf"des chaussées et de réfection des trottoirs ({FR}) ", "paving increase"))
    det.require(r"Ajout de travaux de planage, de pavage des chaussées et de réfection des trottoirs",
                "public works narrative")
    claims.append(led.base(
        DET, id="quebec-city-paving-budget-increase-2027",
        statement=f"Quebec City's 2027 budget adds {inc:,} Canadian dollars to its operating budget for more roadway "
                  "paving and sidewalk repair.",
        value=inc, unit="Canadian dollars", period=2027, kind="spending",
        method="Read from the 'Hausse 2027' column of the table of budget increases under 'Assurer les déplacements "
               "des personnes et des biens'; the public works narrative lists added planing, paving and sidewalk "
               "work among its increases.",
        confidence="provisional",
        caveats="An increase over the previous budget, not the whole paving budget, which the archived pages do "
                "not give. A budget, not spending."))

    # ---- 311 statistics page ----------------------------------------------------------------------------
    rq = led.arc(REQ)
    phone, mail = rq.groups(rf"Chaque jour, la Ville de Québec reçoit, par l'entremise du 311, plus de ({FR}) demandes "
                            rf"téléphoniques et plus de ({FR}) demandes par courriel", "311 volume")
    phone, mail = fr(phone), fr(mail)
    claims.append(led.base(
        REQ, id="quebec-city-311-phone-requests-daily",
        statement=f"Quebec City's 311 service receives more than {phone:,} telephone requests and more than {mail} "
                  "email requests a day, on all subjects, according to the city's statistics page.",
        value=phone, unit="telephone requests a day (all subjects)", period="stated December 2026",
        kind="reported_demand",
        method=f"Read from 'plus de {phone:,} demandes téléphoniques et plus de {mail} demandes par courriel'.".replace(
            ",", " "),
        confidence="provisional",
        caveats="All subjects together; the page names potholes as one of them but gives no pothole count. Counts "
                "what residents ask for, not road condition. A rounded lower bound with no year."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

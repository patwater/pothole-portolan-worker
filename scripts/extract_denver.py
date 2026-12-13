#!/usr/bin/env python3
"""Extract behavior for Denver: derive claims from archived copies in sources/.

Two archived records carry numbers. The Department of Transportation and Infrastructure's resident level of
service page gives the goal, in business days, for each common request type, potholes among them. The
Colorado Asphalt Pavement Association's 2025 summary of local agency paving programs lists, for each agency
that answered its survey, paved lane miles, a year, the annual asphalt program budget, the budget per lane
mile and a PCI; Denver's row is read from it. That summary is a trade association's compilation of what the
agencies reported, so its figures stay provisional.

Not written: the auditor's 2025 audit of Denver 311 and the auditor's annual report describe how requests are
routed and resolved but give no pothole figures; the street maintenance and streets pages describe repair
practice in words; the data and maps page is a directory. No count of pothole requests was fetched.

Run with: python3 -I scripts/extract_denver.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "denver"
LOS = "denver-doti-level-of-service"
CAPA = "capa-infrastructure-2025"


def build(root):
    led = Ledger(root, SLUG)
    los = led.arc(LOS)
    los.require(r"All LOS goals are measured in business days and do not include weekends or City holidays",
                "business-day basis")
    days = int(los.get(r"Street Maintenance Pothole (\d+) Street Maintenance", "pothole LOS goal"))
    claims = [led.base(
        LOS, id="denver-pothole-los-goal",
        statement=f"Denver's Department of Transportation and Infrastructure sets a level of service goal of {days} "
                  "business days for pothole requests, according to its resident level of service page.",
        value=days, unit="business days (service goal for pothole requests)", period="stated December 2026",
        kind="policy",
        method="Read from the Street Maintenance row for Pothole in the department's table of level of service "
               "goals; the page says the goals are in business days.",
        confidence="provisional",
        caveats="A goal, not a measured repair time. The page says the goals reflect historical average completion "
                "times and that actual resolution times vary with staffing, fleet, weather and request volume.")]

    capa = led.arc(CAPA)
    capa.require(r"Funding and Performance of", "title")
    g = capa.groups(r"\bDenver (\d{4}) (20\d\d) \$([\d,]+) \$([\d,]+) (\d{2}) ", "Denver row")
    miles, year, budget, per_mile, pci = int(g[0]), g[1], num(g[2]), num(g[3]), int(g[4])
    if abs(budget / miles - per_mile) > 1:
        raise ExtractError(f"Denver row does not divide out: {g}")
    src = ("The figures are Denver's answers to the Colorado Asphalt Pavement Association's survey of local "
           "agencies, as compiled in the association's 2025 summary, not a city publication.")
    claims.append(led.base(
        CAPA, id="denver-pci-capa-2025",
        statement=f"Denver reported a Pavement Condition Index of {pci} for its {miles:,} paved lane miles, in the "
                  f"Colorado Asphalt Pavement Association's {year} summary of local agency paving programs.",
        value=pci, unit="PCI points", period=year, kind="measured_condition",
        condition_index=dict(name="Pavement Condition Index (PCI), as reported by the agency",
                             scale="not stated in the summary", survey_year="not stated (the row is dated " + year + ")",
                             network_share_surveyed="not stated", survey_method="not stated"),
        method="Read from Denver's row of the summary table (paved lane miles, year, annual asphalt program, "
               "dollars per lane mile, PCI); the budget divided by the lane miles reproduces the per-mile column.",
        confidence="provisional",
        caveats=src + " The summary does not say how or when Denver's index was surveyed, and agencies' indices "
                      "are not necessarily comparable."))
    claims.append(led.base(
        CAPA, id="denver-annual-asphalt-program-capa-2025",
        statement=f"Denver reported an annual asphalt program of ${budget:,} (mill and overlay, preventive "
                  f"treatment and crack seal), or ${per_mile:,} per paved lane mile, in the Colorado Asphalt "
                  f"Pavement Association's {year} summary.",
        value=budget, unit="USD", period=year, kind="spending",
        method="Read from Denver's row of the summary table; the per-lane-mile figure was checked against budget "
               "divided by lane miles.",
        confidence="provisional",
        caveats=src + " A budgeted program figure, not audited expenditure, and it covers paving treatments only, "
                      "not pothole patching."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

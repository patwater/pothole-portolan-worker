#!/usr/bin/env python3
"""Extract behavior for Cork: derive claims from archived copies in sources/.

Cork City Council's own archived records give no condition figure and no pothole count. What they give:

- The adopted budgets for 2026 and 2025: for each road maintenance and improvement line (national primary B01,
  regional B03, local B04) the length of road to be maintained, read from the 2026 book and checked against the
  2025 book, plus euro amounts for local road upkeep and local road surface restoration.
- Two Echo reports, each based on records released by the council under the Freedom of Information Act: pothole
  complaints to the council and public liability claims relating to potholes, January 2019 to June 2020.
- An Irish Examiner report of the council's invitation to tender for its 2026 resurfacing programme: the area to
  be resurfaced and the number of roads.

Euro amounts are built here but held by extract_common until the publish check accepts euros (proposal
2026-12-13-001). The Echo's 2025 report of over 14,000 pothole complaints combines Cork City Council and Cork
County Council, two separate authorities, so it is not used for the city. The national performance indicator
trend report for 2014 to 2019 describes the PSCI scale but gives national figures only; the 2024 audited annual
financial statement gives euro amounts only; the 2026 budget release and the annual reports page carry no road
figures.

Run with: python3 -I scripts/extract_cork.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "cork"
B26 = "cork-adopted-budget-2026"
B25 = "cork-adopted-budget-2025"
ECHO = "cork-echo-pothole-claims"
EXAM = "cork-examiner-resurfacing-2026"
EUR = "euros"
LINES = (("B01", "NP ROAD", "national primary", "cork-national-primary-road-length-2026"),
         ("B03", "REGIONAL ROAD", "regional", "cork-regional-road-length-2026"),
         ("B04", "LOCAL ROAD", "local", "cork-local-road-length-2026"))


def line_block(arc, code, name):
    pat = (rf"{code} {name} - MAINTENANCE & IMPROVEMENT Payroll € ([\d,]+) Overheads € ([\d,]+) Non Pay € ([\d,]+) "
           r"(\d+)km of Road to be maintained")
    g = arc.groups(pat, f"{code} block")
    return num(g[0]), num(g[1]), num(g[2]), int(g[3])


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Adopted budgets: road lengths to be maintained ----------------------------------------------------
    b26, b25 = led.arc(B26), led.arc(B25)
    b26.require(r"SERVICE DIVISION B ROAD TRANSPORT AND SAFETY", "division B")
    b26.require(r"Adopted Budget|ADOPTED BUDGET|Annual Budget|ANNUAL BUDGET", "budget book")
    for code, name, label, cid in LINES:
        pay, over, nonpay, km = line_block(b26, code, name)
        km25 = line_block(b25, code, name)[3]
        if km25 != km:
            raise ExtractError(f"{code}: {km} km in 2026 but {km25} km in 2025")
        claims.append(led.base(
            B26, id=cid,
            statement=f"Cork City Council's adopted budget for 2026 gives {km} km of {label} road to be maintained "
                      f"under its {label} road maintenance and improvement line ({code}).",
            value=km, unit=f"km of {label} road", period=2026, kind="policy",
            method=f"Read from the line '{km}km of Road to be maintained' under '{code} {name} - MAINTENANCE & "
                   "IMPROVEMENT' in the Service Division B pages of the 2026 budget; the 2025 adopted budget gives "
                   "the same length.",
            confidence="provisional",
            caveats="The length of road the line covers, not a measure of its condition. The budget does not say "
                    "whether the figure is road length or lane length, or when it was last counted; the same figure "
                    "in two budgets may be carried forward."
                    + (" National roads are funded by Transport Infrastructure Ireland." if code == "B01" else "")))
        if code == "B04":
            total = pay + over + nonpay
            row = num(b26.get(r"B04 Local Road - Maintenance & Improvement ([\d,]+) ", "B04 summary row"))
            if row != total:
                raise ExtractError(f"B04 block {total} differs from the summary row {row}")
            claims.append(led.base(
                B26, id="cork-local-road-maintenance-budget-2026",
                statement=f"Cork City Council's adopted budget for 2026 allocates {total:,} euros to local road "
                          "maintenance and improvement (B04).",
                value=total, unit=EUR, period=2026, kind="spending",
                method="Payroll, overheads and non-pay in the B04 block, which sum to the B04 row of the division "
                       "summary.",
                confidence="provisional", caveats="A budget, not spending."))
    surf = num(b26.get(r"B0402 Local Rd Surface Rest/Road Reconstruction/Overlay ([\d,]+) ", "B0402 row"))
    claims.append(led.base(
        B26, id="cork-local-road-surface-restoration-budget-2026",
        statement=f"Cork City Council's adopted budget for 2026 allocates {surf:,} euros to local road surface "
                  "restoration, reconstruction and overlay (B0402).",
        value=surf, unit=EUR, period=2026, kind="spending",
        method="Read from the first column of the B0402 row in the division's expenditure table.",
        confidence="provisional", caveats="A budget, not spending."))

    # ---- The Echo, September 2020: complaints and liability claims (FOI) -------------------------------------
    ec = led.arc(ECHO)
    ec.require(r"Tue, 29 Sep, 2020", "article date")
    comp = num(ec.get(r"between January 2019 and June 2020, ([\d,]+) complaints were made about potholes across Cork "
                      r"city", "complaints"))
    spent, nclaims = ec.groups(r"between January 2019 and June 2020, City Hall spent €([\d,]+\.\d\d) on (\d+) public "
                               r"liability claims made against the local authority\. These \d+ claims related to "
                               r"potholes", "claims")
    nclaims = int(nclaims)
    ec.require(rf"pays out €10k on {nclaims} pothole claims over 18 months", "headline repeats the count")
    echo = ("Reported by The Echo (Cork) on 29 September 2020 from records released by the council under the "
            "Freedom of Information Act; secondhand, and the council's own release was not archived.")
    claims.append(led.base(
        ECHO, id="cork-pothole-complaints-2019-to-mid-2020",
        statement=f"Cork City Council received {comp:,} complaints (reports or requests) about potholes between January 2019 "
                  "and June 2020, according to council records reported by The Echo.",
        value=comp, unit="complaints about potholes", period="January 2019 to June 2020", kind="reported_demand",
        method=f"Read from the article: 'between January 2019 and June 2020, {comp:,} complaints were made about "
               "potholes across Cork city'.",
        confidence="provisional",
        caveats="Counts what residents reported, not potholes or road condition. " + echo
                + " The period straddles the 2019 extension of the city boundary."))
    claims.append(led.base(
        ECHO, id="cork-pothole-liability-claims-2019-to-mid-2020",
        statement=f"Cork City Council recorded {nclaims} public liability claims, or requests for compensation, "
                  "relating to potholes between January 2019 and June 2020, according to council records reported "
                  "by The Echo.",
        value=nclaims, unit="public liability claims relating to potholes", period="January 2019 to June 2020",
        kind="reported_demand",
        method=f"Read from the article: '{nclaims} public liability claims made against the local authority. These "
               f"{nclaims} claims related to potholes'; the headline gives the same count.",
        confidence="provisional",
        caveats="Counts claims filed, not road condition. " + echo
                + " The article does not say whether the claims were made in the period or settled in it."))
    claims.append(led.base(
        ECHO, id="cork-pothole-claims-paid-2019-to-mid-2020",
        statement=f"Cork City Council spent {spent} euros on pothole-related public liability claims between "
                  "January 2019 and June 2020, according to council records reported by The Echo.",
        value=num(spent), unit=EUR, period="January 2019 to June 2020", kind="spending",
        method=f"Read from the article: 'City Hall spent €{spent} on {nclaims} public liability claims'.",
        confidence="provisional", caveats=echo))

    # ---- Irish Examiner, January 2026: the 2026 resurfacing tender -------------------------------------------
    ex = led.arc(EXAM)
    ex.require(r"Mon, 12 Jan, 2026", "article date")
    area = num(ex.get(r"In an invitation to tender, Cork City Council said the works will see resurfacing of more "
                      r"than ([\d,]+) sq m of roads in and around Cork City over the next year", "area"))
    roads = int(ex.get(r"with more than (\d+) earmarked by the local authority for upgrades", "roads"))
    exam = ("Reported by the Irish Examiner on 12 January 2026 from the council's invitation to tender; secondhand, "
            "and the tender itself was not archived.")
    claims.append(led.base(
        EXAM, id="cork-resurfacing-planned-area-2026",
        statement=f"Cork City Council's invitation to tender for 2026 plans resurfacing of more than {area:,} square "
                  f"metres of roads, on more than {roads} roads, according to the Irish Examiner.",
        value=area, unit="square metres of road (planned resurfacing)", period=2026, kind="program_output",
        method=f"Read from the article: 'resurfacing of more than {area:,} sq m of roads in and around Cork City over "
               f"the next year', with 'more than {roads}' roads earmarked.",
        confidence="provisional",
        caveats="Planned work in a tender, not work done, and a lower bound. A count of work, not a measure of "
                "condition. " + exam))
    up_to = ex.get(r"Up to €(\d+\.\d)m is set to be spent on resurfacing roads in Cork City", "tender value")
    claims.append(led.base(
        EXAM, id="cork-resurfacing-tender-value-2026",
        statement=f"Up to {up_to} million euros is set to be spent on resurfacing roads in Cork City in 2026, "
                  "according to the Irish Examiner.",
        value=num(up_to), unit="million euros", period=2026, kind="spending",
        method=f"Read from the article: 'Up to €{up_to}m is set to be spent on resurfacing roads in Cork City'.",
        confidence="provisional", caveats="A ceiling for a tender, not spending. " + exam))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

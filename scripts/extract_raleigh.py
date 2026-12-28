#!/usr/bin/env python3
"""Extract behavior for Raleigh: derive claims from archived copies in sources/.

Only two of the twelve listed sources were archived. Every raleighnc.gov page answered HTTP 403 and the UNC School
of Government benchmarking page answered HTTP 404.

- The North Carolina Department of Transportation's 2025 State Street-Aid (Powell Bill) allocation report gives,
  for each municipality, the estimated population, the population award, the certified non-system (locally
  maintained) street mileage, the mileage award, the total allocation and its October and January halves. Raleigh's
  row is read; the two awards are checked to add to the total and the two halves to equal it.
- The NC State and City of Raleigh smart cities project whitepaper proposes research on pavement condition mapping;
  it holds no measurement, target or figure about Raleigh's streets, so no claim is written from it.

Run with: python3 -I scripts/extract_raleigh.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "raleigh"
PB = "raleigh-ncdot-street-aid-2025"


def build(root):
    led = Ledger(root, SLUG)
    pb = led.arc(PB)
    pb.require(r"Powell Bill FY 2025/2026", "table title")
    pb.require(r"expended primarily for the purposes of resurfacing streets", "purpose of the funds")
    pb.require(r"Session Law 2023-134 Section 41\.5\(2\) specified the amount paid to municipalities with a population "
               r"of 400,000 or more", "large-municipality rule")
    g = pb.groups(r"Raleigh Durham/Wake (\d+) ([\d,]+) \$ ([\d,.]+) ([\d,.]+) \$ ([\d,.]+) \$ ([\d,.]+) \$ ([\d,.]+) "
                  r"\$ ([\d,.]+)", "Raleigh row")
    pop, pop_award, miles, mile_award, total, octo, jan = (num(x) for x in g[1:])
    if round(pop_award + mile_award, 2) != total or round(octo + jan, 2) != total:
        raise ExtractError(f"Raleigh row does not add up: {g}")
    if pop < 400000:
        raise ExtractError("Raleigh's population is under the session law's threshold")
    pb.require(r"Because the 2025-2026 budget has not passed as of this date, the Continuation Budget was used",
               "continuation budget")
    per_mile = num(pb.get(r"Per Mile Rate: \$ ([\d,.]+)", "per mile rate"))
    if abs(mile_award / miles - per_mile) < 1:
        raise ExtractError("Raleigh's mileage award follows the general rate; the session law note would be wrong")
    src = ("The state's allocation report, not a city publication; an allocation of state aid to the city, not the "
           "city's own spending, and the report says the funds are to be spent primarily on resurfacing streets but "
           "may also go to other street, bikeway, greenway and sidewalk work.")
    return [
        led.base(
            PB, id="raleigh-powell-bill-allocation-fy2026",
            statement=f"North Carolina allocated Raleigh ${total} in State Street-Aid (Powell Bill) funds for fiscal "
                      "year 2025/2026, according to the state transportation department's allocation report.",
            value=total, unit="USD (state street aid allocated to the city)", period="fiscal year 2025/2026",
            kind="spending",
            method=f"Read from Raleigh's row of the allocation table; the population award ({pop_award:,.2f}) and "
                   f"mileage award ({mile_award:,.2f}) add to the total, and the October and January halves "
                   f"({octo:,.2f} and {jan:,.2f}) equal it.",
            confidence="provisional",
            caveats=src + " Raleigh is above the 400,000 population threshold for which a 2023 session law sets the "
                          "amount, so its award does not follow the per capita and per mile rates that apply to "
                          "other municipalities. The report says the 2025-2026 state budget had not passed, so a "
                          "continuation budget set the amount available."),
        led.base(
            PB, id="raleigh-certified-street-miles-2025",
            statement=f"Raleigh certified {miles} miles of non-State System streets for the 2025 Powell Bill "
                      "allocation, according to the state transportation department's allocation report.",
            value=miles, unit="miles of locally maintained (non-State System) streets", period="2025 allocation",
            kind="policy",
            method="Read from the certified non-system mileage column of Raleigh's row in the allocation table.",
            confidence="provisional",
            caveats="The length of streets the city certifies as its own responsibility, which excludes state-system "
                    "roads inside the city. The report does not say whether these are centerline or lane miles. A "
                    "size of the network, not a measure of its condition or of work done."),
    ]


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

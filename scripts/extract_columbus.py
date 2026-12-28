#!/usr/bin/env python3
"""Extract behavior for Columbus (Ohio): derive claims from archived copies in sources/.

Four archived records carry numbers.

- The city's report-a-pothole page, which states the share of reported potholes filled within three days.
- The 2025 Capital Improvement Budget (dated July 28, 2025), whose Resurfacing Projects category total is
  checked against the sum of its six project totals.
- The FY2026 proposed operating budget (November 2025): the Department of Public Service's Infrastructure
  Management division, which carries the street maintenance crews who repair potholes, in the street
  construction, maintenance and repair fund (2024 actual and 2026 proposed, the latter checked against the
  division's expense breakdown), and the recurring resurfacing project's estimated 2026 cost.
- A WOSU report of April 15, 2014 relaying the city's count of potholes fixed that year, checked against the two
  period counts it gives.

Not written: the resurfacing projects page and the department FAQ give lane miles maintained (5,678 on one,
about 6,000 on the other, and 5,709 in the operating budget's city profile) and links to street lists but no
condition or output figures. The 2025-2030 Capital Improvements Program repeats the resurfacing line. No
pavement condition index was found in any archive.

Run with: python3 -I scripts/extract_columbus.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "columbus"
POT = "cbus-report-pothole"
CAP = "cbus-capital-budget-2025"
OP = "cbus-operating-budget-2026-proposed"
WOSU = "cbus-wosu-87000-potholes-2014"


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    pot = led.arc(POT)
    g = pot.groups(r"with an average of over (\d+)% being filled within (\d+) days of being reported", "fill rate")
    pct, days = int(g[0]), int(g[1])
    pot.require(r"deploys Street Maintenance Investigators to locate and report potholes", "proactive inspection")
    claims.append(led.base(
        POT, id="cbus-potholes-filled-within-3-days",
        statement=f"The City of Columbus says that, on average, over {pct} percent of reported potholes are filled "
                  f"within {days} days of being reported.",
        value=pct, unit=f"percent of reported potholes filled within {days} days (average, lower bound)",
        period="stated December 2026",
        kind="response_time",
        method="Read from the Pothole Patching Policy and Practice section of the city's report-a-pothole page "
               "(an average of over N% being filled within D days of being reported).",
        confidence="provisional",
        caveats="The city's own description, with no period, no count of potholes and no underlying data; a lower "
                "bound (over). Potholes are found both through 311 requests and by the department's own "
                "investigators, and the page does not say which reports the figure covers."))

    cap = led.arc(CAP)
    cap.require(r"2025 Capital Improvement Budget 7/28/2025", "budget date")
    m = cap.match(r"Resurfacing Projects 530282 - 100048(.*?)category total: ([\d,]+) 0 ([\d,]+)", "resurfacing category")
    total = num(m.group(3))
    parts = [num(x) for x in re.findall(r"project total: ([\d,]+) 0 [\d,]+", m.group(1))]
    if len(parts) != 6 or sum(parts) != total:
        raise ExtractError(f"resurfacing project totals {parts} do not add to {total}")
    claims.append(led.base(
        CAP, id="cbus-resurfacing-capital-budget-2025",
        statement=f"Columbus's 2025 Capital Improvement Budget carries ${total:,} in its Resurfacing Projects "
                  "category, including carryover from earlier years.",
        value=total, unit="USD (capital budget, revised)", period="2025",
        kind="spending",
        method="Read from the Resurfacing Projects category total in the Department of Public Service section of the "
               "2025 Capital Improvement Budget dated July 28, 2025; the six project totals add up to it.",
        confidence="provisional",
        caveats="A budget authority, not money spent, and it includes carryover from earlier years alongside new "
                "bond funding. It covers resurfacing, not pothole patching."))

    op = led.arc(OP)
    op.require(r"honored to present the 2026 City of Columbus Operating Budget", "budget title")
    op.require(r"funding for all current street maintenance employees who are responsible for providing pothole "
               r"repair, snow and ice removal, and street sweeping services", "division scope")
    row = op.groups(r"Street Construction, Maintenance, and Repair Fund Administration [\d, ]+ Traffic Management "
                    r"[\d, ]+ Infrastructure Management ([\d,]+) ([\d,]+) ([\d,]+) ([\d,]+) ([\d,]+)",
                    "SCMR fund Infrastructure Management row")
    a24, p26 = num(row[1]), num(row[4])
    br = op.groups(r"Infrastructure Management ([\d,]+) ([\d,]+) ([\d,]+) ([\d,]+) ([\d,]+) - - ([\d,]+) Design",
                   "expense breakdown")
    if sum(num(x) for x in br[:5]) != num(br[5]) or num(br[5]) != p26:
        raise ExtractError("Infrastructure Management expense breakdown does not add to the 2026 figure")
    note = ("The division also does snow and ice removal, street sweeping and other street work, so the figure is "
            "not a pothole budget; it is the division's spending in the street construction, maintenance and "
            "repair fund only.")
    claims.append(led.base(
        OP, id="cbus-infrastructure-management-actual-2024",
        statement=f"Columbus's Infrastructure Management division, whose crews repair potholes, spent ${a24:,} from "
                  "the street construction, maintenance and repair fund in 2024, according to the FY2026 proposed "
                  "operating budget.",
        value=a24, unit="USD (actual expenditure)", period="2024",
        kind="spending",
        method="Read from the 2024 Actual column of the Infrastructure Management row under the Street Construction, "
               "Maintenance, and Repair Fund in the Public Service financial summary by fund.",
        confidence="provisional", caveats=note))
    claims.append(led.base(
        OP, id="cbus-infrastructure-management-proposed-2026",
        statement=f"The FY2026 proposed operating budget gives Columbus's Infrastructure Management division ${p26:,} "
                  "in the street construction, maintenance and repair fund for 2026.",
        value=p26, unit="USD (proposed budget)", period="2026",
        kind="spending",
        method="Read from the 2026 Proposed column of the same row; the division's expense breakdown by category "
               "(personnel, materials, services, other, capital) adds up to it.",
        confidence="provisional", caveats="A proposed budget, not the adopted budget or money spent. " + note))

    res = num(op.get(r"Project Name: Resurfacing Type: Recurring Estimated 2026 Cost: \$([\d,]+)", "resurfacing 2026"))
    claims.append(led.base(
        OP, id="cbus-resurfacing-estimated-2026",
        statement=f"Columbus's capital program in the FY2026 proposed operating budget gives its recurring street "
                  f"resurfacing project an estimated 2026 cost of ${res:,}, funded by voted general obligation bonds.",
        value=res, unit="USD (estimated cost)", period="2026",
        kind="spending",
        method="Read from the Resurfacing project entry of the Capital Improvements Program section of the proposed "
               "operating budget (Type: Recurring; Estimated 2026 Cost).",
        confidence="provisional",
        caveats="An estimate in a proposed budget, not an appropriation or money spent. The work includes mill and "
                "resurface, pavement repairs, ramps, curbs and markings."))

    w = led.arc(WOSU)
    w.require(r"Published April 15, 2014", "article date")
    total14 = num(w.get(r"its road crews have fixed nearly ([\d,]+) potholes since the beginning of the year", "total"))
    late = num(w.get(r"([\d,]+) potholes were filled during an intensive month-long effort that began March 17", "spring"))
    early = num(w.get(r"saw ([\d,]+) potholes fixed on city streets between Jan\. 1 and March 16", "winter"))
    if not (0 < total14 - (late + early) < 500):
        raise ExtractError(f"period counts {early} + {late} do not approach {total14}")
    claims.append(led.base(
        WOSU, id="cbus-potholes-fixed-2014-ytd",
        statement=f"WOSU reported in April 2014 that Columbus road crews had fixed nearly {total14:,} potholes since "
                  f"the beginning of 2014, citing the city.",
        value=total14, unit="potholes fixed (approximate)", period="January 1 to mid-April 2014",
        kind="program_output",
        method=f"Read from the WOSU report published April 15, 2014; its two period counts ({early:,} from January 1 "
               f"to March 16 and {late:,} in the month from March 17) add to just under the total.",
        confidence="provisional",
        caveats="A press report of a city statement, twelve years old and after an unusually snowy winter. It counts "
                "repairs, not requests and not the state of the streets."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

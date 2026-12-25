#!/usr/bin/env python3
"""Extract behavior for Phoenix: derive claims from archived copies in sources/.

Three archived pages of the Street Transportation Department carry numbers: the pavement maintenance page
(where www.phoenix.gov/pavement now lands), the pavement preservation program page and the accelerated
pavement maintenance page. Between them they give the size of the street network, the programmed budget for
street repair and maintenance for fiscal years 2027 through 2031, the typical budget before the
Transportation 2050 sales tax, the Transportation 2050 allocation for arterial and major collector streets,
the $200 million accelerated program, the pavement condition index scale the department uses to rank
streets for overlay, and its target life for asphalt.

Cross-checks: the network size appears on all three pages and the budget paragraphs on both the pavement
page and the preservation page, and each must read the same on each page it appears on.

Not written: no page gives a network condition figure, a share of streets in any condition band, a count of
pothole requests or a repair time. The condition report, the 2017 fact sheet and the auditor's street
maintenance audit returned 404 when fetched.

Run with: python3 -I scripts/extract_phoenix.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "phoenix"
PAVE = "phx-pavement"
PRES = "phx-preservation-program"
ACC = "phx-accelerated-maintenance"
PAGE = "As the Street Transportation Department's page read when it was archived in December 2026. "


def build(root):
    led = Ledger(root, SLUG)
    pave, pres, acc = led.arc(PAVE), led.arc(PRES), led.arc(ACC)

    net_pat = r"Phoenix has a comprehensive roadway network of more than ([\d,]+) miles of public streets"
    nets = {sid: num(a.get(net_pat, f"network size on {sid}")) for sid, a in ((PAVE, pave), (PRES, pres), (ACC, acc))}
    if len(set(nets.values())) != 1:
        raise ExtractError(f"network size differs between pages: {nets}")
    miles = nets[PAVE]

    bud_pat = (r"street repair and maintenance program for fiscal years (\d{4}) through (\d{4}) is programmed to "
               r"include \$(\d+) million per year")
    pre_pat = (r"Prior to the voter.approved (\d+)-year Transportation 2050 sales tax, which became effective Jan\. 1, "
               r"(\d{4}), the annual budget for street repair and maintenance was typically between \$(\d+) - \$(\d+) million")
    t50_pat = r"Through T2050 nearly \$(\d+) billion from Transportation 2050 program funds will be allocated to maintain the city's arterial and major collector street network"
    got = {}
    for sid, a in ((PAVE, pave), (PRES, pres)):
        got[sid] = (a.groups(bud_pat, f"budget on {sid}"), a.groups(pre_pat, f"pre-T2050 budget on {sid}"),
                    a.get(t50_pat, f"T2050 allocation on {sid}"))
    if got[PAVE] != got[PRES]:
        raise ExtractError(f"budget paragraphs differ between pages: {got}")
    (fy0, fy1, per_year), (term, t50_start, lo, hi), t50 = got[PAVE]
    per_year, lo, hi, t50 = int(per_year), int(lo), int(hi), int(t50)
    if not lo < hi < per_year:
        raise ExtractError(f"budget figures out of order: {lo}, {hi}, {per_year}")

    claims = [led.base(
        PAVE, id="phx-street-network-miles",
        statement=f"Phoenix's Street Transportation Department describes a roadway network of more than {miles:,} miles "
                  "of public streets, as its pages read in 2026.",
        value=miles, unit="miles of public streets", period="stated December 2026", kind="policy",
        method="Read from the opening sentence of the pavement maintenance page; the pavement preservation and "
               "accelerated maintenance pages give the same figure.",
        confidence="provisional",
        caveats=PAGE + "A lower bound in centreline miles, not lane miles. It excludes private streets and state, "
                       "county and freeway roads maintained by other agencies.")]
    claims.append(led.base(
        PAVE, id="phx-street-maintenance-budget-fy2027-2031",
        statement=f"Phoenix's street repair and maintenance program is programmed to include {per_year} million dollars "
                  f"per year for fiscal years {fy0} through {fy1}.",
        value=per_year, unit="million dollars per year", period=f"FY{fy0}-FY{fy1}", kind="spending",
        method="Read from the Pavement program budget paragraph of the pavement maintenance page; the pavement "
               "preservation page repeats it word for word.",
        confidence="provisional",
        caveats=PAGE + "A programmed budget, not money spent. The page says it is funded from the Arizona highway "
                       "user gas tax and the Transportation 2050 sales tax, and it does not split pothole patching "
                       "from resurfacing."))
    claims.append(led.base(
        PAVE, id="phx-street-maintenance-budget-pre-t2050",
        statement=f"Before the Transportation 2050 sales tax took effect on January 1, {t50_start}, Phoenix's annual "
                  f"budget for street repair and maintenance was typically {lo} to {hi} million dollars, according to "
                  "the Street Transportation Department.",
        value=f"{lo} to {hi}", unit="million dollars per year", period=f"before {t50_start}", kind="spending",
        method="Read from the sentence 'the annual budget for street repair and maintenance was typically between "
               f"${lo} - ${hi} million' on the pavement maintenance page; the preservation page repeats it.",
        confidence="provisional",
        caveats=PAGE + "A typical range stated by the department, with no years or budget documents named."))
    claims.append(led.base(
        PAVE, id="phx-t2050-street-allocation",
        statement=f"Phoenix's Street Transportation Department says nearly {t50} billion dollars of Transportation 2050 "
                  f"funds will be allocated to maintain the city's arterial and major collector streets over the "
                  f"{term}-year sales tax that began in {t50_start}.",
        value=t50, unit="billion dollars", period=f"{term}-year program from {t50_start}", kind="spending",
        method="Read from the sentence 'Through T2050 nearly $1 billion from Transportation 2050 program funds will be "
               "allocated' on the pavement maintenance page; the term and start date are read from the sentence before it.",
        confidence="provisional",
        caveats=PAGE + "A rounded planned allocation over the life of the tax, not money spent, and for arterial and "
                       "major collector streets only."))

    amt = int(acc.get(r"The Phoenix City Council approved \$(\d+) million to accelerate pavement maintenance projects",
                      "accelerated program amount"))
    if int(acc.get(r"funded through \$(\d+) million borrowed from future Transportation 2050", "funding")) != amt:
        raise ExtractError("accelerated program amount differs within the page")
    f0, f1 = acc.groups(r"Those improvements will now be delivered between fiscal years (\d{4}) and (\d{4})", "delivery years")
    acc.require(r"original five-year work plan for 2019 through 2023", "original plan")
    if int(pave.get(r"This \$(\d+) million program includes pavement maintenance", "teaser on pavement page")) != amt:
        raise ExtractError("pavement page gives a different accelerated program amount")
    claims.append(led.base(
        ACC, id="phx-accelerated-program",
        statement=f"The Phoenix City Council approved {amt} million dollars to accelerate pavement maintenance that "
                  f"had been planned for 2019 through 2023, to be delivered in fiscal years {f0} and {f1}.",
        value=amt, unit="million dollars", period=f"FY{f0}-FY{f1}", kind="spending",
        method="Read from the accelerated pavement maintenance page ('approved $200 million to accelerate pavement "
               "maintenance projects'); the page's funding answer and the pavement maintenance page give the same amount.",
        confidence="provisional",
        caveats=PAGE + "An approved amount, borrowed from future Transportation 2050 street revenues, not a record of "
                       "money spent. The page gives no lane miles or streets completed."))

    scale = pave.groups(r"pavement condition index \(PCI\) rating, which is measured (\d+)-(\d+) \(worst to excellent\)",
                        "PCI scale")
    pave.require(r"Automated Road Analyzer \(ARAN\)", "ARAN")
    pres.require(r"pavement condition index \(PCI\) rating, which is measured 0-100 \(worst to excellent\)", "PCI scale repeat")
    claims.append(led.base(
        PAVE, id="phx-pci-scale",
        statement=f"Phoenix ranks streets for asphalt overlay by a pavement condition index rated from {scale[0]} to "
                  f"{scale[1]}, worst to excellent, from data collected by its Automated Road Analyzer van.",
        value=f"{scale[0]} to {scale[1]}", unit="PCI scale", period="stated December 2026", kind="policy",
        method="Read from the pavement management paragraph of the pavement maintenance page; the preservation page "
               "repeats it.",
        confidence="provisional",
        caveats=PAGE + "The scale and method only: the page gives no network average or distribution. It says the "
                       "van measures surface roughness, environmental stresses and structural condition, and that "
                       "the initial overlay list then goes through a coordination review."))
    life = pave.groups(r"extend the life cycle of asphalt (\d+)-(\d+) years and even up to (\d+) years", "asphalt life")
    claims.append(led.base(
        PAVE, id="phx-asphalt-life-target",
        statement=f"Phoenix's Street Transportation Department says its maintenance program strives to extend the life "
                  f"of asphalt to {life[0]} to {life[1]} years, and even up to {life[2]} years.",
        value=f"{life[0]} to {life[1]}", unit="years (target asphalt life)", period="stated December 2026", kind="policy",
        method="Read from the Pavement Life paragraph of the pavement maintenance page.",
        confidence="provisional",
        caveats=PAGE + "An aim, not a measured pavement age."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

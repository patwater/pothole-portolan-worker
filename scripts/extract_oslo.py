#!/usr/bin/env python3
"""Extract behavior for Oslo: derive claims from archived copies in sources/.

Eight of Oslo's twelve listed sources were archived; the two KS benchmarking pages and the two
Statens vegvesen backlog PDFs were refused by robots.txt. Every archive is an HTML page, and most are
landing pages whose reports sit behind links that were not fetched.

What is used:
- The planned resurfacing page (Planlagt asfaltering), Bymiljøetaten: how holes in the asphalt are
  handled.
- Kommunerevisjonen's report 10/2019 on winter operation of the road network, landing page: the
  number of contract areas in which road operation and maintenance is tendered, and the winter
  operation budget for 2018 and 2019 in kroner (held by extract_common.run until the publish check
  accepts the currency, proposal 2026-12-13-001).

Not written: the road works hub, the budget landing page and the annual reports index are link lists;
the 2020 audit of excavation coordination and the 2026 accessibility follow-up give findings in words
only; Statistics Norway's KOSTRA transport page gives national averages, not Oslo's figures, and says
that KOSTRA transport does not cover Oslo's districts.

Run with: python3 -I scripts/extract_oslo.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num_es, run  # noqa: E402

SLUG = "oslo"
ASFALT = "oslo-asfaltering"
WINTER = "oslo-krev-2019-10-vinterdrift"
WINTER_DOC = "the landing page of Kommunerevisjonen's report 10/2019, Vinterdrift av veinettet"


def names_oslo(arc, what):
    """Stop if an archive no longer names Oslo, so another place's figures are never filed here."""
    if "Oslo kommune" not in arc.flat:
        raise ExtractError(f"{what} does not name Oslo kommune")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    a = led.arc(ASFALT)
    names_oslo(a, "resurfacing page")
    a.require(r"Planlagt asfaltering av hele gater, fortau og sykkelfelt starter på våren", "page subject")
    a.require(r"Hva gjør vi med hull i asfalten\?", "pothole heading")
    a.require(r"Hull i asfaltdekket lappes fortløpende hvis forholdene gjør det mulig", "pothole practice")
    a.require(r"Meld inn hull som må lappes", "reporting link")
    claims.append(led.base(
        ASFALT, id="oslo-pothole-patching-practice",
        statement="Oslo's Bymiljøetaten says holes in the asphalt are patched continuously, when conditions allow, on "
                  "its planned resurfacing page, which links a form for reporting holes that need patching.",
        value="continuously, when conditions allow", unit="(the stated practice for patching holes in the asphalt)",
        period="stated November 2026", kind="policy",
        method="Read from the section 'Hva gjør vi med hull i asfalten?' of the page ('Hull i asfaltdekket lappes "
               "fortløpende hvis forholdene gjør det mulig').",
        confidence="provisional",
        caveats="A stated practice, not a target in days and not a measured repair time. The page also notes that "
                "many actors resurface municipal roads, including after excavation, and that Sporveien is responsible "
                "for tram tracks."))

    w = led.arc(WINTER)
    names_oslo(w, "winter audit page")
    w.require(r"Rapport 10/2019 Vinterdrift av veinettet", "report title")
    areas = w.groups(r"Driften og vedlikeholdet av Oslo kommunes veinett er konkurranseutsatt i (fire) kontraktsområder: "
                     r"(vest), (nord/øst), (sør/øst) og (sentrum)", "contract areas")
    n = {"fire": 4}[areas[0]]
    if len(areas[1:]) != n:
        raise ExtractError(f"named contract areas {areas[1:]} do not number {n}")
    claims.append(led.base(
        WINTER, id="oslo-road-maintenance-contract-areas",
        statement=f"Operation and maintenance of Oslo's municipal road network is tendered in {n} contract areas (west, "
                  f"north/east, south/east and the centre), with Bymiljøetaten responsible for following up the "
                  f"contractors, according to {WINTER_DOC}.",
        value=n, unit="contract areas", period="stated 2019", kind="policy",
        method="Read from the background section of the audit's landing page; the four areas it names were counted "
               "against the number written in words.",
        confidence="provisional",
        caveats="Stated in a 2019 audit; the contracts may have changed since. Covers the municipal road network, not "
                "state roads in Oslo."))
    b18 = num_es(w.get(r"budsjettet for vinterdriften i kalenderåret 2018 utgjorde ([\d,]+) millioner kroner", "2018 budget"))
    b19 = num_es(w.get(r"Budsjettet for 2019 utgjorde ([\d,]+) millioner kroner", "2019 budget"))
    for year, v in (("2018", b18), ("2019", b19)):
        claims.append(led.base(
            WINTER, id=f"oslo-winter-operation-budget-{year}",
            statement=f"Bymiljøetaten's budget for winter operation of Oslo's roads was NOK {v} million in {year}, "
                      f"excluding VAT, according to {WINTER_DOC}.",
            value=round(v * 1_000_000), unit="NOK", period=year, kind="spending",
            method="Read from the background section of the audit's landing page, which reports what Bymiljøetaten "
                   "told the auditors.",
            confidence="provisional",
            caveats="Winter operation (ploughing and gritting), not pothole repair or resurfacing; a budget, not spending."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

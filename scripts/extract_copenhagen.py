#!/usr/bin/env python3
"""Extract behavior for Copenhagen: derive claims from archived copies in sources/.

Copenhagen's archived sources are in Danish and carry few numbers.
- The administration's answer of 9 February 2024 to a council member's questions on holes in the road and
  the Giv et praj reporting app explains how a report is routed and when it leaves the app's public map,
  and how many days of reports the map shows.
- The council paper on road renewal, upkeep and inspection (Vejområdet, 9 December 2025) describes the
  road area's tasks in words and gives two figures on road works permits: the number of permits for
  digging and temporary use of road area, and the city's own share of the dig permits issued in the
  last twelve months.

Not written: the Giv et praj and report-a-fault pages describe how to report, with no figures; the TV2
Kosmopol article (January 2024) and the FDM article (June 2025) are journalism and leads only, and the
FDM article's backlog estimates are national, not Copenhagen's. The 2018 answer on hole repair returned
HTTP 404. No condition index, report count, repair time or krone figure for roads was found.

Run with: python3 -I scripts/extract_copenhagen.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, num_es, run  # noqa: E402

SLUG = "copenhagen"
SVAR = "cph-svar-huller-givetpraj-2024"
PAPER = "cph-genopretning-2025"
SVAR_DOC = ("the Technical and Environmental Administration's answer of 9 February 2024 to a council member's "
            "questions on holes in the road and the Giv et praj app")
PAPER_DOC = ("the council paper Vejområdet on road renewal, upkeep and inspection from the Climate, Environment and "
             "Technical Administration (9 December 2025)")


def names_copenhagen(arc, what):
    if "københavns kommune" not in arc.flat.lower():
        raise ExtractError(f"{what} does not name Københavns Kommune")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    def add(src, **kw):
        kw.setdefault("confidence", "provisional")
        claims.append(led.base(src, **kw))

    s = led.arc(SVAR)
    names_copenhagen(s, "2024 answer")
    s.require(r"Besvarelse vedrørende huller i belægning og app'en Giv et praj", "answer title")
    s.require(r"Sendt: 9\. februar 2024", "answer date")
    s.require(r"sagen allokeres til de relevante fagpersoner i Teknik- og Miljøforvaltningen baseret på prajets "
              r"kategori og geografiske placering", "routing")
    days = num(s.get(r"fremvise sager indrapporteret inden for de seneste (\d+) dage", "map window"))
    if days != num(s.get(r"så ligger indberetningen der i (\d+) dage", "map window in the question")):
        raise ExtractError("the answer and the question give different map windows")
    add(SVAR, id="cph-givetpraj-map-window",
        statement=f"Copenhagen's Giv et praj app shows other users' reports on its map for the last {days} days, "
                  "according to the city administration's answer of February 2024.",
        value=days, unit="days of reports shown on the app's public map", period="stated February 2024", kind="policy",
        method=f"Read from the answer to question 1b in {SVAR_DOC}; the council member's question gives the same "
               "number of days.",
        caveats="A display setting of the app, not a repair time or a target. The answer says a report also leaves the "
                "map when it is closed or rejected, for example because it concerns a private road, and stays while it "
                "is accepted or untreated.")

    p = led.arc(PAPER)
    names_copenhagen(p, "council paper")
    p.require(r"Vejområdet 09-12-2025", "paper date")
    p.require(r"Vejene i København er generelt nedslidte", "summary sentence")
    permits = num_es(p.get(r"Antallet af tilladelser er godt og vel ([\d.]+)\.", "permit count"))
    p.require(r"tilladelser, der er givet til gravninger og råden over vejareal", "permit scope")
    share = num(p.get(r"bygherre på knapt (\d+) % af de udstedte gravetilladelser inden for de seneste 12 måneder",
                      "city share of dig permits"))
    add(PAPER, id="cph-road-permits-count",
        statement=f"Copenhagen's administration handles and supervises just over {permits:,} permits for digging in "
                  "roads and for temporary use of road area, according to a council paper of December 2025.",
        value=permits, unit="permits for digging and use of road area", period="stated December 2025",
        kind="program_output",
        method=f"Read from {PAPER_DOC}, which says the number of permits is just over this figure.",
        caveats="The paper does not say over what period the permits are counted, and the count includes permits "
                "for containers, scaffolding and advertising on scaffolding as well as digging. A count of "
                "administrative work, not of potholes or of the pavement.")
    add(PAPER, id="cph-city-share-dig-permits",
        statement=f"The City of Copenhagen was itself the builder on just under {share} percent of the dig permits "
                  "issued in the twelve months before December 2025.",
        value=share, unit="percent of dig permits issued", period="12 months to December 2025",
        kind="program_output",
        method=f"Read from {PAPER_DOC}.",
        caveats="Most road digging is done by others, such as utilities and private developers, whose works the "
                "administration coordinates. A share of permits, not a measure of the pavement.")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

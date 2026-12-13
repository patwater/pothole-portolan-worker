#!/usr/bin/env python3
"""Extract behavior for Buenos Aires: derive claims from archived copies in sources/.

The city statistics office's 2017 report on street complaints (Reclamos en la vía pública. Año 2016) breaks
the year's complaints about the public way down by the service complained about; one category is pavement
and street (Pavimento/calle). The report warns that changes in complaint counts do not necessarily follow
the deterioration of services. That count is the only pavement figure in the fetched sources.

Not written: the 2012 statistics report gives yearly complaint totals with no pavement row; the city
auditor's audit of the open data portal and the internal audit report 58 on complaint handling give no
pavement figures; the two La Nación
articles are journalism and stay leads; the open data group page archived empty.

Run with: python3 -I scripts/extract_buenos_aires.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num_es, run  # noqa: E402

SLUG = "buenos-aires"
REP = "ba-estadistica-2017-1178"


def build(root):
    led = Ledger(root, SLUG)
    r = led.arc(REP)
    r.require(r"Reclamos en la vía pública\. Año 2016", "title")
    r.require(r"no se asocia necesariamente con el deterioro", "report's own warning")
    total, share_total = r.groups(r"Total\s+([\d.]+)\s+(100,0)", "table total")
    g = r.groups(r"Pavimento/calle\s+([\d.]+)\s+(\d+,\d)\s", "pavement row")
    pav, share = num_es(g[0]), float(g[1].replace(",", "."))
    tot = num_es(total)
    if round(100 * pav / tot, 1) != share:
        raise ExtractError(f"pavement share does not reproduce: {pav}/{tot} vs {share}")
    return [led.base(
        REP, id="ba-pavement-street-requests-2016",
        statement=f"Buenos Aires residents lodged {pav:,} requests about pavement and streets (Pavimento/calle) in "
                  "2016, according to the city statistics office's report on complaints about the public way.",
        value=pav, unit="requests about pavement and streets", period="2016", kind="reported_demand",
        method="Read from Cuadro 1 of the report (complaints about the public way by service, 2016), row "
               "'Pavimento/calle'; its share of the table total was recomputed and matches the stated percentage.",
        confidence="provisional",
        caveats=f"A count of complaints lodged through the city's single citizen service system, not a measure of "
                f"the streets; the report itself says changes in the count are not necessarily linked to "
                f"deterioration. Pavement and street made up {share} per cent of {tot:,} complaints about the public "
                "way that year. Potholes are not separated from other pavement complaints, and the report marks the "
                "data provisional.")]


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

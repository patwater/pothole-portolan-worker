#!/usr/bin/env python3
"""Extract behavior for Paris: derive claims from archived copies in sources/.

The city's annual activity report carries one page on Dans Ma Rue, the app residents use to report problems
in public space. The page for 2021 (archived under a file titled for a 2020 cycling page, but its chart and
text run to 2021) counts reports for the road services and splits them by category with counts; the page
for 2023 gives the year's count and the split as shares only. The roadway category (Chaussée) is the closest
the reports come to potholes.

Not written: the Cour des comptes report on road policy in Ile-de-France (September 2025) states the city's
road spending in euros, which is held until the publish check accepts a euro unit (proposal 2026-12-13-001),
and says the city has no complete diagnosis of the boulevard périphérique's roadway; that finding is used in
prose. The data.gouv.fr dataset pages and the road surface plan page give no aggregate figures; the record
level Dans Ma Rue file is not used (rule 7).

Run with: python3 -I scripts/extract_paris.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, run  # noqa: E402

SLUG = "paris"
P21 = "paris-cdn-2022-11"
P23 = "paris-ra2023-dansmarue"
SP = r"[\d   ]"


def n(s):
    return int(s.replace(" ", "").replace(" ", "").replace(" ", ""))


def build(root):
    led = Ledger(root, SLUG)
    a21, a23 = led.arc(P21), led.arc(P23)
    a21.require(r"Nombre d'anomalies signalées par les usagers entre 2014 et 2021", "2021 chart title")
    total21 = n(a21.get(rf"Tendance : (\d{{2}}{SP}\d{{3}}) anomalies, dont le traitement relève des services de voirie", "2021 total"))
    road21, pct21 = a21.groups(rf"Chaussée - (\d{SP}\d{{3}}) \((\d+) %\)", "2021 roadway row")
    road21 = n(road21)
    if round(100 * road21 / total21) != int(pct21):
        raise ExtractError(f"2021 roadway share does not reproduce: {road21}/{total21} vs {pct21}")
    a23.require(r"Nombre d'anomalies signalées par les usagers entre 2014 et 2023", "2023 chart title")
    total23 = n(a23.get(rf"Tendance : (\d{{2}}{SP}\d{{3}}) anomalies, dont le traitement relève des ser- ?vices de voirie", "2023 total"))
    share23 = float(a23.get(r"Chaussée \((\d+,\d) %\)", "2023 roadway share").replace(",", "."))
    note = ("Reports through Dans Ma Rue, the city's app for problems in public space, are counts of what residents "
            "reported, not a measure of the streets; the city's own page says raw counts should be weighed against "
            "each district's area and population.")
    return [
        led.base(P21, id="paris-roadway-requests-2021",
                 statement=f"Residents of Paris filed {road21:,} requests about the roadway (Chaussée) through the "
                           "Dans Ma Rue app in 2021, among reports handled by the road services.",
                 value=road21, unit="requests about the roadway", period="2021", kind="reported_demand",
                 method="Read from the category chart on the city's 2021 annual report page on Dans Ma Rue, row "
                        "'Chaussée'; its share of the road services' total on the same page was recomputed and "
                        "matches the rounded percentage shown.",
                 confidence="provisional",
                 caveats=f"{note} The roadway category covers any defect in the carriageway, not potholes alone. "
                         f"The total handled by the road services that year was {total21:,}. The archived file is "
                         "titled for a 2020 cycling page, though its contents are the 2021 Dans Ma Rue page."),
        led.base(P23, id="paris-road-services-requests-2023",
                 statement=f"Residents of Paris filed {total23:,} requests in 2023 through the Dans Ma Rue app "
                           "that fell to the road services or their partners.",
                 value=total23, unit="requests for the road services", period="2023", kind="reported_demand",
                 method="Read from the trend text on the city's 2023 annual report page on Dans Ma Rue, which "
                        "matches the last bar of the road services series in the chart.",
                 confidence="provisional",
                 caveats=f"{note} The count covers every road service category, from street furniture and "
                         "lighting to signs and works sites, not only the roadway."),
        led.base(P23, id="paris-roadway-share-2023",
                 statement=f"In 2023, {share23} per cent of Dans Ma Rue requests handled by the road services in "
                           "Paris were about the roadway (Chaussée).",
                 value=share23, unit="per cent of requests for the road services", period="2023",
                 kind="reported_demand",
                 method="Read from the category chart on the city's 2023 annual report page on Dans Ma Rue, row "
                        "'Chaussée'.",
                 confidence="provisional",
                 caveats=f"{note} The 2023 page gives shares only, not counts by category. The roadway category "
                         "covers any defect in the carriageway, not potholes alone."),
    ]


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

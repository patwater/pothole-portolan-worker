#!/usr/bin/env python3
"""Extract behavior for Cape Town: derive claims from archived copies in sources/.

What is used:
- The Mayor's Infrastructure Report 2025: the road network's maintenance backlog in rand, the length
  of road needing resurfacing, and the length of road resurfaced, rehabilitated or resealed in the
  2022/23 to 2024/25 mid-term review of the city's integrated development plan (IDP). Figures are
  written the South African way (R14,8 billion; 1 700 km).
- The Infrastructure Report 2023: its location-based analysis of Maitland, a study area near the city
  centre, gives the share of transport service requests there that concerned potholes and road and
  walkway defects, and the change in the last year; it also dates the C3 service request system. The
  report is laid out in two columns that pdftotext interleaves, so the passages are read from the
  layout text one column at a time (`column_text` below).
- The city's release of 1 August 2024 on service request volumes: all requests logged from 1 July
  2023 to 30 June 2024 and the share that concerned roads and stormwater.
- A statement by the GOOD party's secretary-general (19 July 2021) quoting a city Transport Department
  report: the pothole backlog, the earlier threshold for open pothole reports, and the length and share
  of the network needing preventative maintenance. The archive is stored gzip-compressed, so it is
  decompressed here before reading (`GzArchive`). These are a politician's figures, not the city's
  publication, and are attributed as such.

What is not used:
- The transport budget figures in the 2025 report (R7,7 billion total budget, R5,2 billion actual
  public transport spend) are rand spending figures, which extract_common.run holds back (proposal
  2026-12-13-001); one is written so the hold is logged. The share beside the road safety and
  maintenance programme (56%) is not defined in the text and is not used.
- The Auditor-General's 2025 audit report on the city: its performance audit covered water,
  sanitation, housing and electricity indicators, not roads, and gives no road figure.
- The open data portal page describes the portal and gives no figures.

Run with: python3 -I scripts/extract_cape_town.py [--root DIR]
"""
import gzip
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import Archive, ExtractError, Ledger, flat, html_text, run  # noqa: E402

SLUG = "cape-town"
M25 = "cpt-mayors-infra-report-2025"
M25_DOC = "the City of Cape Town's Mayor's Infrastructure Report 2025"
M23 = "cpt-mayors-infra-report-2023"
M23_DOC = "the City of Cape Town's Infrastructure Report 2023, location-based analysis of Maitland"
REL = "cpt-service-requests-news"
REL_DOC = "the City of Cape Town's release of 1 August 2024, City logging nearly 115 000 service requests per month"
GOOD = "cpt-forgood-potholes"
GOOD_DOC = ("the GOOD party's statement of 19 July 2021 by its secretary-general, Cape Town potholes grow from under 900 "
            "to more than 35000 in just four years")
GOOD_CAVEAT = ("A political party's statement quoting a city Transport Department report that is not archived; the figures "
               "are the party's reading of that report, not a city publication, and the report's date is not given.")
DEMAND = ("A count of service requests measures how much residents report, which depends on the channels people use and "
          "trust, not the state of the roads.")


def za(s):
    """A number written the South African way: a space groups thousands, a comma is the decimal mark."""
    s = s.replace("\u00a0", " ").replace(" ", "").replace(",", ".")
    return int(s) if re.fullmatch(r"-?\d+", s) else float(s)


class GzArchive(Archive):
    """An HTML archive stored as the gzip-compressed response body."""

    def __init__(self, root, entry):  # noqa: super().__init__ would read the compressed bytes as text
        self.entry = entry
        self.path = Path(root) / entry["archive"]
        self.raw = html_text(gzip.decompress(self.path.read_bytes()))
        self.flat = flat(self.raw)
        self.alt = self.flat


def column_text(arc, key, lines=16, width=70):
    """The text of the layout column that starts at `key`: the same character span of the next lines."""
    ls = arc.raw.split("\n")
    hits = [i for i, x in enumerate(ls) if key in x]
    if len(hits) != 1:
        raise ExtractError(f"{len(hits)} layout lines hold {key!r}")
    i = hits[0]
    col = ls[i].index(key)
    return flat(" ".join(x[col:col + width] for x in ls[i:i + lines]))


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Mayor's Infrastructure Report 2025 ------------------------------------------------------
    a = led.arc(M25)
    a.require(r"It is my privilege to present the City of Cape Town's 2025 Infrastructure Report", "report title")
    backlog_s, km_s = a.groups(r"The City's road network faces a maintenance backlog of approximately R(\d+,\d) billion, "
                               r"with over (\d[\d ]*\d) km of roads now requiring resurfacing", "backlog sentence")
    a.require(r"Ageing road network and R" + re.escape(backlog_s) + r" billion maintenance backlog", "backlog repeated")
    backlog, km = za(backlog_s), za(km_s)
    claims.append(led.base(
        M25, id="cpt-road-maintenance-backlog-2025",
        statement=f"Cape Town's 2025 infrastructure report puts the road network's maintenance backlog at about {backlog} "
                  "billion rand.",
        value=backlog, unit="billion South African rand", period="2025", kind="backlog",
        method=f"Read from the road rehabilitation programme page of {M25_DOC} (approximately R14,8 billion); the risks "
               "page repeats the figure. The source writes the decimal with a comma.",
        confidence="provisional",
        caveats="An approximate estimate of maintenance not yet funded, with no method or date of estimate given; it is "
                "not a survey of the pavement. In rand, with no conversion."))
    claims.append(led.base(
        M25, id="cpt-roads-requiring-resurfacing-km-2025",
        statement=f"Cape Town's 2025 infrastructure report says over {km:,} km of the city's roads now require resurfacing.",
        value=km, unit="kilometres of road", period="2025", kind="backlog",
        method=f"Read from the road rehabilitation programme page of {M25_DOC} (over 1 700 km of roads now requiring "
               "resurfacing).",
        confidence="provisional",
        caveats="A lower bound (over), with no survey, index or threshold given for what requires resurfacing, and no "
                "total network length to set it against."))
    a.require(r"The City's Annual Report has been used to extract this data, covering a three-year period from the "
              r"2022/23 to 2024/25 financial years\. actual spend R5,2 bn public transport investments", "transport page note")
    resurf = za(a.get(r"peak-period congestion (\d[\d ]*) km of roads resurfaced, rehabilitated or resealed IDP midway "
                      r"review ǀ 16", "km resurfaced"))
    claims.append(led.base(
        M25, id="cpt-roads-resurfaced-km-2022-23-to-2024-25",
        statement=f"Cape Town resurfaced, rehabilitated or resealed {resurf} km of roads over the 2022/23 to 2024/25 "
                  "financial years, according to its 2025 infrastructure report.",
        value=resurf, unit="kilometres of road", period="2022/23-2024/25", kind="program_output",
        method=f"Read from the transport page of the IDP midway review in {M25_DOC}; the page says its data come from "
               "the city's Annual Report over the three financial years 2022/23 to 2024/25.",
        confidence="provisional",
        caveats="The period is the one the page's note gives for its data; the figure itself is not dated. It counts work "
                "done and does not split resurfacing, rehabilitation and resealing."))
    transport = za(a.get(r"MID-TERM PROGRESS TRANSPORT R(\d+,\d) BILLION BRT expansion programme", "transport budget"))
    claims.append(led.base(
        M25, id="cpt-transport-capital-budget-2022-23-to-2024-25",
        statement=f"Cape Town's total transport capital budget over 2022/23 to 2024/25 was {transport} billion rand.",
        value=transport, unit="billion South African rand", period="2022/23-2024/25", kind="spending",
        method=f"Read from the transport page of the IDP midway review in {M25_DOC}.",
        confidence="provisional", caveats="Covers all transport programmes, not only roads. A budget, not money spent."))

    # ---- Infrastructure Report 2023, Maitland ----------------------------------------------------
    b = led.arc(M23)
    b.require(r"Infrastructure Report 2023", "report title")
    b.require(r"City of Cape Town", "names the city")
    period = column_text(b, "of service request data was also conducted for the", lines=4, width=58)
    if not re.search(r"Maitland study area27 for the four bulk services over three years from 2020 to 2022", period):
        raise ExtractError(f"Maitland study period not found: {period!r}")
    para = column_text(b, "Road maintenance issues consisting of potholes and")
    m = re.search(r"Road maintenance issues consisting of potholes and road and walkway/pavement defects are the most "
                  r"reported C3 service requests for the area, accounting for (\d+)% of all transport service requests "
                  r"\(see annexure G:4 for further details\)\. While the number of requests in the category have gradually "
                  r"declined \(decreased by (\d+)% in the last year\)", para)
    if not m:
        raise ExtractError(f"Maitland pothole passage not found: {para[:200]!r}")
    share, drop = int(m.group(1)), int(m.group(2))
    maitland = ("Maitland is one study area near the city centre, not the whole city. " + DEMAND)
    claims.append(led.base(
        M23, id="cpt-maitland-pothole-defect-share-2020-2022",
        statement=f"In Cape Town's Maitland study area, potholes and road and walkway defects made up {share} percent of "
                  "transport service requests logged over 2020 to 2022, the most reported kind.",
        value=share, unit="percent of transport service requests", period="2020-2022", kind="reported_demand",
        method=f"Read from {M23_DOC}, which analysed C3 service requests in the study area from 2020 to 2022; the text "
               "column is read on its own because the layout interleaves two columns.",
        confidence="provisional", caveats=maitland))
    claims.append(led.base(
        M23, id="cpt-maitland-pothole-defect-requests-change-2022",
        statement=f"Service requests about potholes and road and walkway defects in Cape Town's Maitland study area fell by "
                  f"{drop} percent in the last year of the 2020 to 2022 analysis.",
        value=drop, unit="percent decrease in requests", period="2022", kind="reported_demand",
        method=f"Read from {M23_DOC} (decreased by 17% in the last year); the last year is taken to be 2022, the end of the "
               "analysed period.",
        confidence="provisional",
        caveats=maitland + " The report does not give the counts behind the percentage; its annexure chart has no labels."))
    c3 = column_text(b, "The C3 service request system, established", lines=12, width=60)
    m = re.search(r"The C3 service request system, established in (\d{4}), is a system through which citizens", c3)
    if not m:
        raise ExtractError(f"C3 founding sentence not found: {c3!r}")
    year = int(m.group(1))
    claims.append(led.base(
        M23, id="cpt-c3-system-established",
        statement=f"Cape Town's C3 service request system, through which residents report problems such as potholes, was "
                  f"established in {year}.",
        value=year, unit="year established", period=str(year), kind="policy",
        method=f"Read from {M23_DOC}.",
        confidence="provisional",
        caveats="Residents can log requests by SMS, email, the web application and telephone; the request is tracked from "
                "logging to resolution."))

    # ---- City release, 1 August 2024 ---------------------------------------------------------------
    r = led.arc(REL)
    r.require(r"City logging nearly 115 000 service requests per month \| City of Cape Town", "release title")
    r.require(r"1 August 2024", "release date")
    total = za(r.get(r"From 1 July 2023 to 30 June 2024 a total of (\d{1,3}(?: \d{3})+) service requests were logged",
                     "total requests"))
    claims.append(led.base(
        REL, id="cpt-service-requests-2023-24",
        statement=f"Cape Town logged {total:,} service requests of all kinds from 1 July 2023 to 30 June 2024.",
        value=total, unit="service requests", period="2023/24", kind="reported_demand",
        method=f"Read from {REL_DOC}.",
        confidence="provisional",
        caveats="Covers every service, from electricity and water to accounts. " + DEMAND))
    roads = int(r.get(r"Roads and Stormwater, including blocked stormwater infrastructure and potholes: (\d+)%",
                      "roads and stormwater share"))
    elec = int(r.get(r"Electricity-related, such as power outages and defective streetlights: (\d+)%", "electricity share"))
    water = int(r.get(r"Water and Sanitation related, among which blocked sewers and water disruptions: (\d+)%", "water share"))
    claims.append(led.base(
        REL, id="cpt-roads-stormwater-request-share-2023-24",
        statement=f"Roads and stormwater, including potholes and blocked stormwater infrastructure, made up {roads} percent "
                  "of the top service requests Cape Town logged from 1 July 2023 to 30 June 2024.",
        value=roads, unit="percent of service requests", period="2023/24", kind="reported_demand",
        method=f"Read from {REL_DOC}, under the heading for the top 20 service requests of the period.",
        confidence="provisional",
        caveats=f"The release lists these shares under the top 20 requests without saying whether the base is all requests "
                f"or the top 20; electricity was {elec} percent and water and sanitation {water} percent. Potholes are not "
                "split from stormwater. " + DEMAND))

    # ---- GOOD party statement, 19 July 2021 --------------------------------------------------------
    g = GzArchive(root, led.sources[GOOD])
    if led.sources[GOOD].get("status") != "fetched":
        raise ExtractError("GOOD statement is not fetched")
    g.require(r"Cape Town potholes grow from under 900 to more than 35000 in just four years", "headline")
    g.require(r"Statement by Brett Herron, GOOD Secretary-General", "author")
    g.require(r"Data from a report prepared by the City of Cape Town's Transport Department", "attribution to a city report")
    if "2021-07-19" not in gzip.decompress(g.path.read_bytes()).decode("utf-8", "replace"):
        raise ExtractError("publication date 2021-07-19 not found")
    backlog_p = za(g.get(r"there was already a backlog of (\d{1,3}(?: \d{3})+) potholes in need of repair across the city",
                         "pothole backlog"))
    threshold = int(g.get(r"we set a threshold of trying to never have more than (\d+) reports of potholes in our system "
                          r"waiting to be repaired", "threshold"))
    pm_km, pm_share = g.groups(r"There are now more than [\d ]+ potholes needing to be fixed and (\d+) km, or (\d+)%, of the "
                               r"road network, is in need of immediate preventative maintenance", "preventative maintenance")
    claims.append(led.base(
        GOOD, id="cpt-pothole-backlog-2021-good",
        statement=f"A 2021 GOOD party statement said a city Transport Department report showed a backlog of {backlog_p:,} "
                  "potholes awaiting repair in Cape Town, before that winter's heavy rain.",
        value=backlog_p, unit="potholes awaiting repair", period="2021", kind="backlog",
        method=f"Read from {GOOD_DOC}.",
        confidence="provisional",
        caveats=GOOD_CAVEAT + " Whether the figure counts potholes or open pothole reports is not stated."))
    claims.append(led.base(
        GOOD, id="cpt-pothole-report-threshold-2018-good",
        statement=f"A 2021 GOOD party statement said that, while its author was the city's mayoral committee member for "
                  f"transport up to 2018, the city aimed never to have more than {threshold} pothole reports waiting for repair.",
        value=threshold, unit="open pothole reports", period="up to 2018", kind="policy",
        method=f"Read from {GOOD_DOC}; the statement says its author resigned from the city in October 2018.",
        confidence="provisional",
        caveats="A former official's account of an internal operating threshold; no city document setting it is archived."))
    pm_km, pm_share = int(pm_km), int(pm_share)
    claims.append(led.base(
        GOOD, id="cpt-roads-needing-preventative-maintenance-2021-good",
        statement=f"A 2021 GOOD party statement said {pm_km:,} km of Cape Town's roads, {pm_share} percent of the network, "
                  "needed immediate preventative maintenance, citing a city Transport Department report.",
        value=pm_km, unit="kilometres of road", period="2021", kind="backlog",
        method=f"Read from {GOOD_DOC} (7242 km, or 70%, of the road network).",
        confidence="provisional",
        caveats=GOOD_CAVEAT + " No condition index or survey method is named."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

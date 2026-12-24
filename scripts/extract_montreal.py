#!/usr/bin/env python3
"""Extract behavior for Montreal: derive claims from archived copies in sources/.

Montreal's figures in the archive are statements the city makes about its own programs; no dataset
values could be read. Four archives are used:

- The city's page on year-round road maintenance (updated 21 February 2023): how many potholes the
  city repairs each year on the arterial network, as a range, and the width below which a crack is
  sealed with an asphalt-rubber compound.
- The Données Québec catalog page for the pavement condition indicators: the number of survey
  campaigns it lists since 2010 (a count of program work) and, for the prose of the dossier, the
  index the city follows (PCI under ASTM D6433, with IRI under ASTM E1926 as an option). The page
  gives no index values, so no measured_condition claim is written.
- The Données Québec catalog page for the 311 requests: the annual average of calls and the number
  of requests they produce, across all request types (not potholes alone).
- The Données Québec catalog page for the mechanised pothole filling works: the month the program
  started is used in the prose only; the page holds no counts.

Every page is checked for the city's name before anything is read from it. The pages are in French;
methods are given in English.

Not written:
- The summary table (bilan) of the filling campaigns is an XLSX served from donnees.montreal.ca; the
  archived resource page holds only its description.
- Every download and every datastore schema read of the 311, survey and filling resources was refused
  under robots.txt (donnees.montreal.ca on 2026-12-13, donneesquebec.ca's datastore API on 2026-12-21).
- No spending figure is in the archive, so the currency hold in extract_common does not apply.

Run with: python3 -I scripts/extract_montreal.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, run  # noqa: E402

SLUG = "montreal"
PAGE = "mtl-road-maintenance"
CONDITION = "mtl-pavement-condition-indicators"
REQ311 = "mtl-311-dataset"
FILLING = "mtl-pothole-filling-works"


def fr(s):
    """A number written the French way: spaces (ordinary, no-break or narrow) group thousands, ',' is decimal."""
    s = re.sub(r"[\s\u00a0\u202f]", "", s).replace(",", ".")
    return int(s) if re.fullmatch(r"-?\d+", s) else float(s)


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Road maintenance page ----------------------------------------------------------------
    p = led.arc(PAGE)
    p.require(r"Entretenir les chaussées toute l'année \| Ville de Montréal", "page title naming Montreal")
    p.require(r"Mis à jour le 21 février 2023", "page date")
    g = p.groups(r"Chaque année, la Ville répare entre ([\d\s \xa0]+?) et ([\d\s \xa0]+?) nids-de-poule "
                 r"uniquement sur le réseau artériel", "pothole range")
    lo, hi = fr(g[0]), fr(g[1])
    claims.append(led.base(
        PAGE, id="mtl-potholes-repaired-arterial-yearly",
        statement=f"Montreal says it repairs between {lo:,} and {hi:,} potholes a year on its arterial network "
                  "alone, according to the city's road maintenance page (updated February 2023).",
        value=lo, unit=f"to {hi:,} potholes repaired a year on the arterial network (city's stated range)",
        period="stated February 2023", kind="program_output",
        method="Read from the road maintenance page: 'Chaque année, la Ville répare entre ... et ... nids-de-poule "
               "uniquement sur le réseau artériel.' The value is the low end of the stated range.",
        confidence="provisional",
        caveats="A range stated by the city, not a count for any one year, and limited to the arterial network; "
                "the boroughs' own repairs on local streets are not included."))
    p.require(r"L'hiver, nous utilisons de l'asphalte froid pour faire des réparations urgentes, mais temporaires",
              "winter cold-mix statement")
    crack = fr(p.get(r"Les petites fissures, d'une largeur inférieure à ([\d,]+) centimètre \(¾ pouce\), sont réparées "
                     r"avec un enduit composé d'asphalte et de caoutchouc", "crack width threshold"))
    claims.append(led.base(
        PAGE, id="mtl-crack-seal-width-threshold",
        statement=f"Montreal's road maintenance page (updated February 2023) says cracks narrower than {crack} "
                  "centimetres are sealed with an asphalt and rubber compound, and wider ones with cold asphalt mix.",
        value=crack, unit="centimetres of crack width", period="stated February 2023", kind="policy",
        method="Read from the crack sealing paragraph of the road maintenance page: 'Les petites fissures, d'une "
               "largeur inférieure à 1,9 centimètre (¾ pouce), sont réparées avec un enduit composé d'asphalte et de "
               "caoutchouc et les fissures plus grandes avec un mélange d'asphalte froid.'",
        confidence="provisional",
        caveats="A practice described by the city as preventive maintenance; the page gives no figure for how many "
                "kilometres of cracks are sealed each year."))

    # ---- Pavement condition indicators: catalog page --------------------------------------------
    c = led.arc(CONDITION)
    c.require(r"Indicateurs de condition des chaussées du réseau routier", "dataset title")
    c.require(r"La Ville de Montréal est responsable du développement, du maintien et de la gestion du réseau routier",
              "dataset names Montreal")
    c.require(r"L'indicateur de condition de la chaussée retenu par le MAMOT pour dresser le bilan de condition des "
              r"réseaux routiers est le Pavement Condition Index \(PCI\)", "index named")
    c.require(r"son calcul est encadré par la norme ASTM D-6433", "PCI standard")
    block = c.get(r"les campagnes d'auscultation du réseau des rues locales et du réseau artériel administratif de la "
                  r"Ville \(RAAV\) suivantes ont été réalisées : (.+?)\. Données et ressources", "list of campaigns")
    campaigns = re.findall(r"(\d{4}) - (Réseau [^;]+)", block)
    years = [int(y) for y, _ in campaigns]
    if years != sorted(years, reverse=True) or len(years) != len(block.split(";")):
        raise ExtractError(f"campaign list did not parse cleanly: {block!r}")
    first, last = min(years), max(years)
    claims.append(led.base(
        CONDITION, id="mtl-pavement-survey-campaigns-2010-2024",
        statement=f"Montreal's pavement condition dataset lists {len(campaigns)} survey campaigns by multifunction "
                  f"vehicle from {first} to {last}: two of the complete network, three of the arterial network and one "
                  "of the local network.",
        value=len(campaigns), unit="pavement survey campaigns", period=f"{first}-{last}", kind="program_output",
        method="Count of the campaigns listed in the description of the 'Indicateurs de condition des chaussées du "
               "réseau routier' dataset on Données Québec (2024 arterial, 2022 local, 2020 and 2018 arterial, 2015 and "
               "2010 complete network).",
        confidence="provisional",
        caveats="The page says campaigns are run from time to time ('ponctuellement') and lists those of recent "
                "years, so earlier campaigns may exist. It names the index (PCI under ASTM D6433, with IRI as an "
                "option) but gives no index values, scale cut-offs or share of the network surveyed."))
    networks = {n.strip() for _, n in campaigns}
    want = {"Réseau artériel (RAAV)", "Réseau local", "Réseau routier complet (local et RAAV)"}
    counts = {n: sum(1 for _, x in campaigns if x.strip() == n) for n in want}
    if networks != want or counts != {"Réseau artériel (RAAV)": 3, "Réseau local": 1,
                                      "Réseau routier complet (local et RAAV)": 2}:
        raise ExtractError(f"campaign networks differ from the statement: {counts}")

    # ---- 311 requests: catalog page --------------------------------------------------------------
    r = led.arc(REQ311)
    r.require(r"demandes de services soumises à la Ville de Montréal via le système d'appel 311", "dataset names Montreal")
    reqs = fr(r.get(r"Pour une moyenne annuelle d'un million d'appels, ([\d\s \xa0]+?) demandes sont créées",
                     "calls and requests"))
    r.require(r"la différence représentant des demandes d'informations générales pouvant être répondues immédiatement",
              "what the difference is")
    claims.append(led.base(
        REQ311, id="mtl-311-requests-created-yearly-all-types",
        statement=f"Montreal's 311 dataset description says that from an annual average of one million calls, {reqs:,} "
                  "requests of all types are created; the rest are general questions answered on the spot.",
        value=reqs, unit="311 requests a year (all request types)", period="dataset description as retrieved December 2026",
        kind="reported_demand",
        method="Read from the description of the 'Demandes de services citoyennes (Requêtes 311)' dataset on Données "
               "Québec: 'Pour une moyenne annuelle d'un million d'appels, 750 000 demandes sont créées.' No year is given "
               "for the average.",
        confidence="provisional",
        caveats="Covers every kind of 311 request, not potholes alone, and is given for the phone channel; the years behind "
                "the average are not stated. Boroughs record and process requests differently. It counts what "
                "residents ask for and does not measure road condition."))

    # ---- Mechanised filling works: catalog page (checked for the prose; no counts) ----------------
    f = led.arc(FILLING)
    f.require(r"Depuis décembre 2016, la Ville de Montréal procède au remplissage des nids-de-poule à l'aide d'équipements "
              r"mécanisés", "program start")
    f.require(r"Ces données n'inclusent pas les activités de réparation réalisées par les arrondissements",
              "borough repairs excluded")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

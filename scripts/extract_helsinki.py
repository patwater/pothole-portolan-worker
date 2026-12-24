#!/usr/bin/env python3
"""Extract behavior for Helsinki: derive claims from archived copies in sources/.

Four of Helsinki's nine listed sources were archived. The pavement condition dataset, its WFS API,
the Open311 dataset page and the maintenance survey dataset all sit on hri.fi, whose robots.txt
answered HTTP 403, and the developer site could not be reached, so no measured condition figure
and no Open311 count is available in this round.

What is used:
- Kaupunkiympäristön aineistoja 2022:5, "Sorakatujen rakentamisen priorisointijärjestys" (the
  construction priority order for unbuilt gravel streets, in Finnish). Its summary tables give the
  number and length of streets not yet built to their approved street plans in 1995, 2007 and 2021,
  and the 1 to 5 scale on which inspectors score each gravel street's surface. Its cost estimates
  are in euros (and 1995 markkas) and are held by extract_common.run (proposal 2026-12-13-001).
- The feedback statistics page: feedback volume, the Urban Environment Division's share and the
  2025 average response time, for all feedback, not potholes alone.
- The 2026 asphalting news item: the aim for each resurfacing site.

The Open311 API description holds no figure about streets; it is used in the dossier's prose only.

Run with: python3 -I scripts/extract_helsinki.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, num_es, run  # noqa: E402

SLUG = "helsinki"
GRAVEL = "hel-aineistoja-05-22"
GRAVEL_DOC = ("the City of Helsinki Urban Environment Division's 2022 report on the construction priority order of "
              "unbuilt gravel streets (Kaupunkiympäristön aineistoja 2022:5, in Finnish)")
FEEDBACK = "hel-feedback-statistics"
FEEDBACK_DOC = "the City of Helsinki page Statistics and utilization of feedback (updated 15 October 2026)"
UNBUILT = ("streets in Helsinki's local-plan areas not yet built to their approved street plans; most are gravel, some "
           "surface-dressed and a few paved")


def names_helsinki(arc, what):
    """Stop if an archive no longer names Helsinki, so another place's figures are never filed here."""
    if "Helsinki" not in arc.flat and "Helsingin" not in arc.flat:
        raise ExtractError(f"{what} does not name Helsinki")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Gravel street priority report, 2022 ----------------------------------------------------
    g = led.arc(GRAVEL)
    names_helsinki(g, "gravel street report")
    g.require(r"Kaupunkiympäristön aineistoja 2022:5", "series number")
    g.require(r"Sorakatujen rakentamisen priorisointijärjestys", "report title")
    g.require(r"Julkaisija \| Helsingin kaupunki / Kaupunkiympäristön toimiala", "publisher line")
    tables = {}
    for n, year in ((1, "1995"), (2, "2007"), (3, "2021")):
        count, km = g.groups(rf"Yhteensä (\d+) ([\d,]+) [\d,]+ [\d,]+ [\d,]+ Taulukko {n}\. Vuoden {year} selvityksen "
                             r"tulokset", f"table {n} totals")
        tables[year] = (num(count), num_es(km))
    # The text restates the 1995 and 2007 counts; a mismatch would mean the table was misread.
    c95, c07 = (num(x) for x in g.groups(r"Vuonna 1995 rakentamattomia sorakatuja oli (\d+) kappaletta ja vuonna 2007 "
                                          r"niitä oli enää (\d+) kappaletta", "1995 and 2007 counts in the text"))
    if (c95, c07) != (tables["1995"][0], tables["2007"][0]):
        raise ExtractError(f"text counts {c95}, {c07} differ from tables {tables['1995'][0]}, {tables['2007'][0]}")
    km95 = num_es(g.get(r"yhteensä 406 katua ja niiden kokonaispituus oli ([\d,]+) kilometriä", "1995 length in the text"))
    if km95 != tables["1995"][1]:
        raise ExtractError("1995 length in the text differs from table 1")
    # The district captions in chapter 6 must add up to the 2021 table.
    districts = [(num(n), num_es(k)) for n, k in
                 [g.groups(rf"Kuva {i}\. \w+ suurpiirin rakentamattomat sorakadut: (\d+) kpl; ([\d,]+) km yhteispituus",
                           f"figure {i} caption") for i in range(1, 7)]]
    if sum(n for n, _ in districts) != tables["2021"][0] or abs(sum(k for _, k in districts) - tables["2021"][1]) > 0.05:
        raise ExtractError("district captions do not add up to the 2021 totals")

    survey_note = {
        "1995": "From the city's first inventory of unbuilt streets, as summarised in the 2022 report.",
        "2007": "From the 2007 update of the inventory, as summarised in the 2022 report.",
        "2021": "The 2021 inventory excludes Östersundom, whose 17 gravel streets the report lists separately.",
    }
    for year, (count, km) in tables.items():
        n = {"1995": 1, "2007": 2, "2021": 3}[year]
        caveat = (f"These are {UNBUILT}. {survey_note[year]} Streets leave the list when built or removed by a plan "
                  "change, so the count is a construction backlog, not a measure of pavement condition.")
        claims.append(led.base(
            GRAVEL, id=f"hel-unbuilt-gravel-streets-{year}",
            statement=f"Helsinki's inventory counted {count} unbuilt, mostly gravel streets in {year}.",
            value=count, unit="streets", period=year, kind="backlog",
            method=f"Read from the total row of table {n} in {GRAVEL_DOC}"
                   + (", checked against the counts in section 1.2." if year != "2021" else
                      ", checked against the six district captions in chapter 6, which sum to it."),
            confidence="provisional", caveats=caveat))
        claims.append(led.base(
            GRAVEL, id=f"hel-unbuilt-gravel-streets-km-{year}",
            statement=f"The unbuilt, mostly gravel streets in Helsinki's {year} inventory were {km} kilometres long in all.",
            value=km, unit="kilometres of street", period=year, kind="backlog",
            method=f"Read from the total row of table {n} in {GRAVEL_DOC}; the decimal comma is read as a point.",
            confidence="provisional", caveats=caveat))

    # The euro cost estimates are spending in a currency the kind_units check does not read yet; run() holds them.
    cost21 = num_es(g.get(r"Yhteensä 212 [\d,]+ [\d,]+ [\d,]+ ([\d,]+) Taulukko 3", "2021 cost total"))
    claims.append(led.base(
        GRAVEL, id="hel-unbuilt-gravel-streets-cost-2021",
        statement=f"Helsinki estimated in 2022 that building its 2021 list of unbuilt streets would cost {cost21} million euros.",
        value=cost21, unit="million euros", period="2021", kind="spending",
        method=f"Read from the total row of table 3 in {GRAVEL_DOC}.", confidence="provisional",
        caveats="A rough estimate from street length and area, including storm sewers."))
    low, high = (num(x) for x in g.groups(r"käytettäisiin vuosina 2007-2025 vuosittain (\d) - (\d) miljoonaa euroa",
                                          "annual funding the 2025 goal needed"))
    claims.append(led.base(
        GRAVEL, id="hel-gravel-goal-annual-funding-needed",
        statement=f"Helsinki's goal of building all gravel streets by 2025 needed {low} to {high} million euros a year.",
        value=f"{low}-{high}", unit="million euros a year", period="2007-2025", kind="spending",
        method=f"Read from section 1.1 of {GRAVEL_DOC}.", confidence="provisional",
        caveats="Funding the report says would have been needed, not money spent."))

    lo, hi = (num(x) for x in g.groups(r"Kadut arvostellaan tasaisuuden, kiinteyden sekä pölyävyyden mukaan asteikolla (\d)-(\d)",
                                       "surface condition scale"))
    g.require(r"Tiehallinto 2008", "guideline reference")
    g.require(r"5 pistettä Erittäin huonokuntoinen", "worst score label")
    g.require(r"1 piste Hyvä", "best score label")
    claims.append(led.base(
        GRAVEL, id="hel-gravel-surface-condition-scale",
        statement=f"Helsinki's 2022 gravel street study scores each street's surface from {lo} (good) to {hi} (very poor) by "
                  "evenness, firmness and dustiness.",
        value=hi, unit="points, the worst score on the scale", period="2022", kind="policy",
        method=f"Read from section 4.2.3 of {GRAVEL_DOC}, which follows the Finnish Road Administration's 2008 guideline "
               "on gravel road surface condition (Tiehallinto 2008).",
        confidence="provisional",
        caveats="The three sub-scores are averaged and rounded to a whole number. The report publishes only each street's "
                "combined priority score, not its surface score, so no condition distribution can be read from it."))

    # ---- Feedback statistics page ---------------------------------------------------------------
    f = led.arc(FEEDBACK)
    names_helsinki(f, "feedback statistics page")
    f.require(r"Statistics and utilization of feedback \| City of Helsinki", "page title")
    f.require(r"Updated: 15\.10\.2026", "page date")
    volume = num(f.get(r"We receive approximately ([\d,]+) pieces of feedback annually through the feedback channel",
                       "feedback volume"))
    share = num(f.get(r"Most of the feedback, about (\d+)%, concerns the Urban Environment Division", "urban environment share"))
    f.require(r"The most common topics in this feedback are street maintenance, snow removal, and improperly parked "
              r"vehicles", "common topics")
    f.require(r"The statistics start from April 2023, when the city implemented the new feedback service", "series start")
    scope = ("Feedback on every city service, not potholes alone; the city names street maintenance, snow removal and "
             "improperly parked vehicles as the commonest Urban Environment topics but gives no count for streets. "
             "Statistics start in April 2023, when the new feedback service began. Counts of reports measure how much "
             "residents report, not road condition.")
    claims.append(led.base(
        FEEDBACK, id="hel-feedback-per-year",
        statement=f"Helsinki says, on its feedback statistics page as updated in 2026, that it receives about {volume:,} "
                  "pieces of feedback a year, resident reports and requests on all topics.",
        value=volume, unit="feedback reports a year", period="2026", kind="reported_demand",
        method=f"Read from {FEEDBACK_DOC}.", confidence="provisional", caveats="An approximate figure. " + scope))
    claims.append(led.base(
        FEEDBACK, id="hel-feedback-urban-environment-share",
        statement=f"About {share} percent of the feedback reports and requests Helsinki receives concern its Urban "
                  "Environment Division, according to the page as updated in 2026.",
        value=share, unit="percent of feedback reports", period="2026", kind="reported_demand",
        method=f"Read from {FEEDBACK_DOC}.", confidence="provisional", caveats="An approximate share. " + scope))
    rt = num(f.get(r"In 2025, the average response time to feedback was ([\d.]+) days", "2025 average response time"))
    f.require(r"shorten the response time from over two weeks to about one and a half weeks", "response time trend")
    claims.append(led.base(
        FEEDBACK, id="hel-feedback-response-time-2025",
        statement=f"Helsinki's average response time to feedback was {rt} days in 2025.",
        value=rt, unit="days", period="2025", kind="response_time",
        method=f"Read from {FEEDBACK_DOC}.", confidence="provisional",
        caveats="The time to answer a feedback item where the sender asked for a reply, across all city services; it is "
                "not the time taken to repair a pothole. The page says response times fell from over two weeks after the "
                "new service began to about one and a half weeks."))
    days = f.get(r"We will do our best to respond within (five|\d+) working days", "response aim")
    days_n = {"five": 5}.get(days) or num(days)
    claims.append(led.base(
        FEEDBACK, id="hel-feedback-response-aim-days",
        statement=f"Helsinki's feedback page, as updated in 2026, says the city aims to respond within {days_n} working days.",
        value=days_n, unit="working days", period="2026", kind="policy",
        method=f"Read from {FEEDBACK_DOC} (the text says five).", confidence="provisional",
        caveats="An aim for answering feedback, not for repairing streets. Elsewhere the page says the city strives to "
                "respond within a week where the sender wants a reply."))

    # ---- Asphalting news item, April 2026 -------------------------------------------------------
    a = led.arc("hel-asphalting-news")
    names_helsinki(a, "asphalting news item")
    a.require(r"Asphalting of streets begins . see worksites in Helsinki Map Service", "news title")
    a.require(r"Published 20\.4\.2026", "publication date")
    a.require(r"The City commissions street condition surveys every year", "condition survey sentence")
    weeks = a.get(r"The aim is to complete the work in each location within around (two|\d+) weeks", "site duration aim")
    weeks_n = {"two": 2}.get(weeks) or num(weeks)
    claims.append(led.base(
        "hel-asphalting-news", id="hel-resurfacing-site-weeks-2026",
        statement=f"For its 2026 resurfacing programme, Helsinki aims to finish the work at each site within about {weeks_n} weeks.",
        value=weeks_n, unit="weeks", period="2026", kind="policy",
        method="Read from the City of Helsinki news item Asphalting of streets begins, published 20 April 2026 (the text "
               "says two).",
        confidence="provisional",
        caveats="An aim the city says weather and machine breakdowns may extend. The programme runs from April to autumn on "
                "the main and collector street network; the item gives no count of streets or kilometres."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

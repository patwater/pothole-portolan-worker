#!/usr/bin/env python3
"""Extract behavior for Stockholm: derive claims from archived copies in sources/.

Eight of Stockholm's nine listed sources were archived; the executive board's 2026 budget proposal
answered 404. Stockholms stad is the scope, not the county or the region.

What is used, all from Stadsrevisionen, the city audit office:
- Annual report 2021 on the traffic committee (trafiknämnden), dated 23 March 2022: its review of
  street and bridge maintenance found the operation and maintenance strategy unrevised since 2010 and
  made seven recommendations; its review of customer cases found no targets for handling times.
- Annual report 2022, dated 22 March 2023: its follow-up table marks each of the seven
  recommendations as still open; street maintenance costs ran over budget (kronor, held).
- Annual report 2023, dated 25 March 2024: its follow-up review found that streets, unlike bridges,
  get no annual condition assessment, and made three further recommendations; the committee's net
  costs (kronor, held).

Kronor amounts are written as spending claims and held by extract_common.run until the publish check
accepts the currency (proposal 2026-12-13-001).

Not written: the auditors' 2024 statement and the 2025 city-wide audit reports give no street figures;
the city's 2025 annual report gives no street maintenance indicator; the traffic office page describes
responsibilities and the Tyck till app for fault reports, with no figures.

Run with: python3 -I scripts/extract_stockholm.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num_es, run  # noqa: E402

SLUG = "stockholm"
A21 = "sthlm-audit-trafiknamnden-2021"
A22 = "sthlm-audit-trafiknamnden-2022"
A23 = "sthlm-audit-trafiknamnden-2023"
DOC = {A21: "Stadsrevisionen's annual report 2021 on Stockholm's traffic committee (dated 23 March 2022)",
       A22: "Stadsrevisionen's annual report 2022 on Stockholm's traffic committee (dated 22 March 2023)",
       A23: "Stadsrevisionen's annual report 2023 on Stockholm's traffic committee (dated 25 March 2024)"}
AUDIT_CAVEAT = "An audit office's finding about the traffic committee's management, not a measure of street condition."


def names_stockholm(arc, what):
    """Stop if an archive no longer names the city's traffic committee, so another body's figures are never filed here."""
    if "Trafiknämnden" not in arc.flat or "Stadsrevisionen" not in arc.flat:
        raise ExtractError(f"{what} does not name Stadsrevisionen and Trafiknämnden")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- 2021 annual report ------------------------------------------------------------------------
    a = led.arc(A21)
    names_stockholm(a, "2021 report")
    a.require(r"Årsrapport 2021 Trafiknämnden", "title")
    a.require(r"Revisorsgrupp 2 2022-03-23", "date")
    year = a.get(r"Det mest centrala styrdokumentet, drift- och underhållstrategin, är inte reviderad sedan år (\d{4})",
                 "strategy last revised")
    claims.append(led.base(
        A21, id="sthlm-maintenance-strategy-last-revised",
        statement=f"Stockholm's operation and maintenance strategy for streets and bridges, the traffic committee's "
                  f"central governing document, had not been revised since {year}, according to {DOC[A21]}.",
        value=int(year), unit="(the year the operation and maintenance strategy was last revised)", period="2021",
        kind="policy",
        method="Read from the audit office's overall assessment in the 2021 annual report ('inte reviderad sedan år').",
        confidence="provisional",
        caveats=AUDIT_CAVEAT + " The 2022 report says a revised strategy was being completed; whether it was adopted "
                               "is not known from the sources."))
    recs = a.get(r"Revisionskontoret rekommenderar nämnden att: (.*?) Trafiknämndens hantering av kundärenden",
                 "street and bridge recommendations")
    # Each recommendation opens with a capitalised verb; "Vid behov se till att" inside the first is lower case.
    n21 = len(re.findall(r"Säkerställa att|Identifiera nyckeltal|Låta genomföra|Se till att|Ta fram", recs))
    if n21 != 7:
        raise ExtractError(f"expected seven recommendations in the 2021 street and bridge review, found {n21}")
    a.require(r"Den samlade bedömningen är att trafiknämnden inte helt säker- ?ställer en ändamålsenlig styrning och "
              r"kontroll avseende under- ?håll/reinvesteringar i gator och broar", "2021 verdict")
    a.require(r"Det finns inga mål för handläggningstider för dessa ärenden", "no handling time targets")
    a.require(r"Med kundärenden menas felanmälan, klagomål, fråga, idé och beröm", "what customer cases are")
    claims.append(led.base(
        A21, id="sthlm-customer-case-handling-time-target-2021",
        statement=f"Stockholm's traffic office had no target for handling times of customer cases, which include fault "
                  f"reports, complaints and questions, according to {DOC[A21]}.",
        value="no target", unit="(for handling times of customer cases, including fault reports)", period="2021",
        kind="policy",
        method="Read from the review of customer cases in the 2021 annual report ('Det finns inga mål för "
               "handläggningstider för dessa ärenden').",
        confidence="provisional",
        caveats=AUDIT_CAVEAT + " Customer cases cover all of the traffic office's work, not potholes alone; the "
                               "finding is from 2021 and the office was implementing a new case system in 2023."))

    # ---- 2022 annual report: follow-up -------------------------------------------------------------
    b = led.arc(A22)
    names_stockholm(b, "2022 report")
    b.require(r"Årsrapport 2022 Trafiknämnden", "title")
    b.require(r"Revisorsgrupp 2 2023-03-22", "date")
    i = b.alt.find("ÅR 2021 Underhållsarbete avseende gator och broar")
    j = b.alt.find("Trafiknämndens hantering av synpunkter", i)
    if i < 0 or j < 0:
        raise ExtractError("follow-up row for the street and bridge review not found")
    row = b.alt[i:j]
    numbered = re.findall(r"\b([1-7])\. (?:Säkerställa|Se till)", row)
    open_n = row.count("Rekommendation kvarstår")
    if numbered != [str(k) for k in range(1, 8)] or open_n != n21:
        raise ExtractError(f"follow-up row: numbered {numbered}, still open {open_n}, expected {n21}")
    claims.append(led.base(
        A22, id="sthlm-street-maintenance-recommendations-open-2022",
        statement=f"All {open_n} of the city audit office's 2021 recommendations on the traffic committee's street and "
                  f"bridge maintenance were still open at the 2022 follow-up, according to {DOC[A22]}.",
        value=open_n, unit="recommendations on street and bridge maintenance still open", period="2022",
        kind="policy",
        method="Counted the recommendations marked 'Rekommendation kvarstår' in the follow-up table's row for the 2021 "
               "review of street and bridge maintenance (read in reading order), numbered 1 to 7, against the seven "
               "recommendations in the 2021 report.",
        confidence="provisional",
        caveats=AUDIT_CAVEAT + " The table marks the measures taken as 'Delvis' (partly) and lists work in progress on "
                               "each recommendation."))
    over = num_es(b.get(r"gator och trafikanordningar \(kostnader överstiger budget med ([\d,]+) mnkr\)", "2022 overrun"))
    b.require(r"vilket beror på ökade kostnader för gatuunderhåll", "overrun reason")
    claims.append(led.base(
        A22, id="sthlm-streets-cost-overrun-2022",
        statement=f"Costs for streets and traffic installations at Stockholm's traffic committee exceeded budget by SEK "
                  f"{over} million in 2022, because of higher street maintenance costs, according to {DOC[A22]}.",
        value=round(over * 1_000_000), unit="SEK", period="2022", kind="spending",
        method="Read from section 2.2 of the 2022 annual report.",
        confidence="provisional", caveats="An overrun against budget, not total street maintenance spending."))

    # ---- 2023 annual report: follow-up review ------------------------------------------------------
    c = led.arc(A23)
    names_stockholm(c, "2023 report")
    c.require(r"Årsrapport 2023 Trafiknämnden", "title")
    c.require(r"Revisorsgrupp 2 2024-03-25", "date")
    c.require(r"Nämnden genomför årligen statusbedömningar av broar enligt ett in- ?spektionsprogram, men däremot sker "
              r"inte motsvarande årliga statusbe- ?dömning av gator", "no annual street assessment")
    c.require(r"Statusbedömningar har dock inkluderats i det på- ?gående utvecklingsprojektet avseende scanning och analys "
              r"av gator", "scanning project")
    c.require(r"För gator saknas dock en stadsövergri- ?pande underhållsplan", "no citywide street plan")
    claims.append(led.base(
        A23, id="sthlm-annual-street-condition-assessment-2023",
        statement=f"An annual condition assessment of Stockholm's streets is not carried out, unlike the annual "
                  f"inspection of bridges, and there is no city-wide maintenance plan for streets, according to the "
                  f"follow-up review in {DOC[A23]}.",
        value="not carried out", unit="(annual condition assessment of streets)", period="2023", kind="policy",
        method="Read from the follow-up review of street and bridge maintenance in the 2023 annual report.",
        confidence="provisional",
        caveats=AUDIT_CAVEAT + " The report says condition assessment of streets had been included in a development "
                               "project for scanning and analysing streets, which would allow maintenance plans."))
    rec = c.get(r"Uppföljande granskning av underhåll avseende gator och broar En uppföljande granskning.*?"
                r"Trafiknämnden rekommenderas att: (.*?) Behörighet och attest", "2023 recommendations")
    n23 = len(re.findall(r"Säkerställa att", rec))
    if n23 != 3:
        raise ExtractError(f"expected three recommendations in the 2023 follow-up, found {n23}")
    claims.append(led.base(
        A23, id="sthlm-street-maintenance-followup-recommendations-2023",
        statement=f"The city audit office made {n23} further recommendations on street and bridge maintenance to "
                  f"Stockholm's traffic committee in its 2023 follow-up review, finding that the committee had not "
                  f"fully taken sufficient measures, according to {DOC[A23]}.",
        value=n23, unit="recommendations", period="2023", kind="policy",
        method="Counted the recommendations after 'Trafiknämnden rekommenderas att' in the follow-up review.",
        confidence="provisional",
        caveats=AUDIT_CAVEAT + " The three cover completing a maintenance strategy with key figures, completing a "
                               "planning system, and having maintenance plans for all the city's streets."))
    g = c.groups(r"Verksamhetens (\d+, ?\d) (\d+, ?\d) - ?(\d+, ?\d) [\d,]+ % \d+ ?% nettokostnader", "2023 net costs")
    budget, net, dev = (num_es(x.replace(" ", "")) for x in g)
    if abs(budget - net + dev) > 0.05:
        raise ExtractError(f"net cost row does not balance: budget {budget}, outcome {net}, deviation -{dev}")
    claims.append(led.base(
        A23, id="sthlm-traffic-committee-net-costs-2023",
        statement=f"The net operating costs of Stockholm's traffic committee were SEK {net} million in 2023, according "
                  f"to {DOC[A23]}.",
        value=round(net * 1_000_000), unit="SEK", period="2023", kind="spending",
        method="Read from the operating table in section 2.2.1 of the 2023 annual report.",
        confidence="provisional",
        caveats="All of the committee's operations, including winter road maintenance, parking and cleaning, not street "
                "maintenance alone."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

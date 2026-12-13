#!/usr/bin/env python3
"""Extract behavior for São Paulo: derive claims from archived copies in sources/.

São Paulo publishes no pavement condition survey among the archived sources. What it does publish
is reported demand and repair output. The Ouvidoria Geral do Município's monthly executive
summaries count the complaints and requests it receives under the subject "Buraco e Pavimentação"
(potholes and paving), and compare each month with the same month a year earlier. A 2019 city news
release on a pothole drive gives the open backlog of SP156 pothole requests, the potholes repaired
in 2018 and the drive's daily goal. A 2022 release on the SP156 call centre gives its daily volume
and names pothole repair among the most requested services. A 2023 Folhapress report, republished
by Jornal de Brasília, describes a Tribunal de Contas do Município inspection of pothole repairs
and the mayor's resurfacing goal. The Secretaria Municipal das Subprefeituras' final 2025 accounts
give one set of paving budget lines, in Brazilian reais, which are held until the publish check
accepts that currency (queue/proposals/2026-12-13-001-currency-units-beyond-usd.md).

The TCM judgement of 2026 (ACO-UTR-265/2026) rejected a challenge to the 2024 road maintenance
tender and reports no road or pothole figure. The two audit pages list no audit of paving in the
current year. Neither yields a claim; see cities/sao-paulo/notes.md.

All source text is in Portuguese. Numbers are written the Brazilian way, with '.' grouping
thousands and ',' marking decimals.

Run with: python3 -I scripts/extract_sao_paulo.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num_es, run  # noqa: E402

SLUG = "sao-paulo"
SUBJECT = '"Buraco e Pavimentação"'
OGM_SCOPE = ("Counts manifestations (complaints, requests, suggestions and praise, excluding whistleblower reports) "
             "that the Ouvidoria Geral do Município classed under the subject \"Buraco e Pavimentação\", which the "
             "report defines as paving of unpaved streets, repairs to bridges, viaducts and tunnels, and pothole "
             "repair. They are manifestations to the city's ombudsman, not the SP156 service requests, which these "
             "reports do not count by subject. A count of reports measures how much residents complain, not the "
             "state of the roads.")
BRL = "million Brazilian reais"


def ogm(led, source_id, month_pt, this_year, last_year, label, pair, ranking):
    """One Ouvidoria report: the month's count for the subject and the same month a year earlier.

    `pair` reads both figures from the year-on-year comparison chart (last year first); `ranking` reads
    this year's figure from the month's own ranking chart, and the two must agree. The charts are laid
    out differently from month to month, so each report gets its own patterns.
    """
    a = led.arc(source_id)
    a.require(r"RELATÓRIO MENSAL RESUMO EXECUTIVO " + month_pt, f"{label} report title")
    a.require(r"Ouvidoria Geral do Município de São Paulo", "issuing body")
    a.require(r"excetuando-se denúncias", "denúncias excluded")
    prev, cur = (int(x) for x in a.groups(pair, f"{label} year-on-year pair"))
    if int(a.get(ranking, f"{label} {this_year} ranking chart")) != cur:
        raise ExtractError(f"{label} {this_year}: comparison chart and ranking chart disagree")
    claims = []
    for y, v in ((last_year, prev), (this_year, cur)):
        claims.append(led.base(
            source_id, id=f"sp-ouvidoria-buraco-{y}-{label}",
            statement=f"São Paulo's Ouvidoria Geral recorded {v} complaints and requests under {SUBJECT} (potholes "
                      f"and paving) in {month_name(label)} {y}.",
            value=v, unit="complaints and requests", period=f"{y}-{month_num(label)}", kind="reported_demand",
            method=f"Read from the chart comparing the most requested subjects in {month_name(label)} {last_year} and "
                   f"{month_name(label)} {this_year} in the Ouvidoria Geral's executive summary for "
                   f"{month_name(label)} {this_year}, and checked against that month's ranking chart.",
            confidence="provisional", caveats=OGM_SCOPE))
    return claims, a


MONTHS = {"aug": ("August", "08"), "sep": ("September", "09"), "mar": ("March", "03")}


def month_name(label):
    return MONTHS[label][0]


def month_num(label):
    return MONTHS[label][1]


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Ouvidoria Geral monthly executive summaries ------------------------------------------
    aug, a = ogm(led, "sp-ouvidoria-ago25", "AGOSTO DE 2025", 2025, 2024, "aug",
                 r"Buraco e Pavimentação Processo Administrativo \d+ (\d+) (\d+) Cadastro",
                 r"Buraco e Pavimentação (\d+) Estabelecimentos comerciais")
    a.require(r"Comparação entre os Assuntos mais solicitados \(Ago/24 X Ago/25\)", "August comparison heading")
    claims += aug

    sep, s = ogm(led, "sp-ouvidoria-set", "Setembro de 2026", 2026, 2025, "sep",
                 r"Buraco e Pavimentação (\d+) (\d+) \"Fora da Competência",
                 r"Buraco e Pavimentação (\d+) Ônibus \d+ Processo Administrativo")
    s.require(r"Comparação entre os Assuntos mais solicitados \(Set/25 X Set/26\)", "September comparison heading")
    s.require(r"\"Buraco e Pavimentação\" com aumento 24,3%", "largest monthly rise")
    s.require(r"\"Buraco e Pavimentação\" \(\+60,9%\)", "year-on-year rise")
    claims += sep

    mar, m = ogm(led, "sp-ouvidoria-mar26", "MARÇO DE 2026", 2026, 2025, "mar",
                 r"Buraco e Pavimentação (\d+) (\d+) \*\* Em fevereiro de 2026",
                 r"Buraco e Pavimentação (\d+) Qualidade de atendimento")
    m.require(r"Comparação entre os Assuntos mais solicitados \(Mar/25 X Mar/26\)", "March comparison heading")
    m.require(r"\"Buraco e Pavimentação\" com aumento 115,69%", "largest monthly rise")
    claims += mar

    # ---- SP156 call centre, 2022 ------------------------------------------------------------
    c = led.arc("sp-156-volume")
    c.require(r"Central SP 156 atende cerca de 30 mil solicitações por dia", "headline")
    c.require(r"Os serviços mais solicitados no primeiro trimestre de 2022 foram tapa-buraco, poda e bilhete único",
              "most requested services")
    calls = int(c.get(r"atendendo cerca de (\d+) mil ligações e \d+ mil mensagens por dia", "daily calls")) * 1000
    claims.append(led.base(
        "sp-156-volume", id="sp-156-calls-per-day-2022",
        statement=f"São Paulo's SP156 central answered about {calls:,} phone calls a day with residents' requests in "
                  "2022, across all services, and the city named pothole repair (tapa-buraco) as the most requested "
                  "service in the first quarter of 2022.",
        value=calls, unit="phone calls per day", period="2022", kind="reported_demand",
        method="Read from a city news release of 30 March 2022 on the SP156 central (\"cerca de 30 mil ligações e 15 "
               "mil mensagens por dia\").",
        confidence="provisional",
        caveats="Covers every service, not potholes alone; the release gives no pothole count. It also cites about "
                "15,000 messages a day. A count of requests measures how much residents report, not road condition."))

    # ---- 2019 pothole drive (mutirão tapa-buraco) -------------------------------------------
    t = led.arc("sp-mutirao-tapa-buraco")
    t.require(r"Prefeitura faz mutirão de tapa-buraco com asfalto melhor e mais durável", "headline")
    t.require(r"Sexta-feira, 12 de Abril de 2019", "release date")
    pending = int(t.get(r"possui o registro de (\d+) mil solicitações de tapa-buracos", "open SP156 requests")) * 1000
    t.require(r"tapar todos os buracos registrados na central SP156 nos próximos 40 dias", "drive scope")
    claims.append(led.base(
        "sp-mutirao-tapa-buraco", id="sp-pothole-requests-open-2019",
        statement=f"In April 2019 São Paulo had about {pending:,} pothole repair requests open in its SP156 system.",
        value=pending, unit="open pothole repair requests", period="2019", kind="backlog",
        method="Read from a city news release of 12 April 2019 (\"38 mil solicitações de tapa-buracos\").",
        confidence="provisional",
        caveats="A rounded figure from a news release. The city launched a 40-day drive to clear every pothole "
                "registered with SP156. Open requests count what residents reported and the city had not yet "
                "repaired; they do not measure road condition."))
    per_day = 1000 if t.match(r"A expectativa é que mil buracos sejam tapados por dia", "daily goal") else None
    claims.append(led.base(
        "sp-mutirao-tapa-buraco", id="sp-pothole-drive-goal-per-day-2019",
        statement=f"São Paulo's April 2019 pothole drive aimed to fill {per_day:,} potholes a day.",
        value=per_day, unit="potholes per day", period="2019", kind="policy",
        method="Read from a city news release of 12 April 2019 (\"mil buracos sejam tapados por dia\").",
        confidence="provisional",
        caveats="A goal stated at launch, run by the Secretaria Municipal das Subprefeituras with about 80 crews across "
                "the 32 subprefectures; the release gives no result."))
    q1 = num_es(t.get(r"No primeiro trimestre deste ano, a Prefeitura realizou ([\d.]+) operações tapa-buracos",
                      "first-quarter operations"))
    claims.append(led.base(
        "sp-mutirao-tapa-buraco", id="sp-pothole-operations-2019-q1",
        statement=f"São Paulo carried out {q1:,} pothole repair operations in the first quarter of 2019.",
        value=q1, unit="pothole repair operations", period="2019-Q1", kind="program_output",
        method="Read from a city news release of 12 April 2019 (\"26.407 operações tapa-buracos\").",
        confidence="provisional",
        caveats="An operation is the city's count of repair jobs; the release does not say whether one operation is "
                "one pothole. It counts crew work, not road condition."))
    y2018 = num_es(t.get(r"Em 2018, foram sanados ([\d.]+) buracos em toda a cidade", "potholes repaired in 2018"))
    claims.append(led.base(
        "sp-mutirao-tapa-buraco", id="sp-potholes-repaired-2018",
        statement=f"São Paulo repaired {y2018:,} potholes across the city in 2018.",
        value=y2018, unit="potholes repaired", period="2018", kind="program_output",
        method="Read from a city news release of 12 April 2019 (\"Em 2018, foram sanados 230.568 buracos\").",
        confidence="provisional",
        caveats="A count of repairs reported by the city in a news release. It counts crew work, not road condition "
                "or resident demand."))

    # ---- 2023 press report on the TCM inspection and the resurfacing goal --------------------
    p = led.arc("sp-tcm-recapeamento-press")
    p.require(r"TCM aponta falhas em recapeamento na cidade de São Paulo", "headline")
    p.require(r"01/09/2023", "date")
    auditors, sites = (int(x) for x in p.groups(r"(\d+) auditores do TCM visitaram mais de (\d+) buracos",
                                                "inspection size"))
    p.require(r"alto grau de degradação", "finding on degradation")
    p.require(r"as empresas são remuneradas pela quantidade de massa asfáltica aplicada", "finding on payment basis")
    claims.append(led.base(
        "sp-tcm-recapeamento-press", id="sp-tcm-pothole-sites-inspected-2023",
        statement=f"In late August 2023, {auditors} auditors from São Paulo's municipal court of accounts (TCM) visited "
                  f"more than {sites} pothole repair sites and reported faults in the work.",
        value=sites, unit="pothole repair sites inspected (more than)", period="2023", kind="program_output",
        method="Read from a Folhapress report republished by Jornal de Brasília on 1 September 2023.",
        confidence="provisional",
        caveats="A press report, not the TCM's own document; the report says the auditors would write up their "
                "findings afterwards. It counts what the auditors did. They cited a high degree of degradation, poor "
                "preparation before new asphalt, and cut areas larger than the pothole, which raises costs because the "
                "contractors are paid by the quantity of asphalt applied. The city replied that faulty work is redone "
                "without payment."))
    goal, network = (int(x) for x in p.groups(
        r"Até o final de 2024, Nunes pretende entregar (\d+) milhões de metros quadrados\. Toda a malha viária da "
        r"capital paulista é de (\d+) milhões de metros quadrados", "resurfacing goal and network area"))
    claims.append(led.base(
        "sp-tcm-recapeamento-press", id="sp-resurfacing-goal-2024",
        statement=f"São Paulo's mayor aimed to resurface {goal} million square metres of road by the end of 2024.",
        value=goal, unit="million square metres", period="2024", kind="policy",
        method="Read from a Folhapress report republished by Jornal de Brasília on 1 September 2023.",
        confidence="provisional",
        caveats=f"Reported by the press, which puts the city's whole road network at {network} million square metres. "
                "The report gives no result against the goal."))
    moved = num_es(p.get(r"retirou R\$ ([\d,]+) milhões do orçamento que estava previsto para a construção de "
                         r"terminais de ônibus", "budget moved to Tapa Buraco"))
    claims.append(led.base(
        "sp-tcm-recapeamento-press", id="sp-tapa-buraco-budget-transfer-2023",
        statement=f"In July 2023 São Paulo moved {moved} {BRL} from bus terminal construction to its Tapa Buraco "
                  "operation.",
        value=moved, unit=BRL, period="2023", kind="spending",
        method="Read from a Folhapress report republished by Jornal de Brasília on 1 September 2023.",
        confidence="provisional",
        caveats="A press report of a budget transfer published in the Diário Oficial, not money spent."))

    # ---- Subprefeituras final accounts, 2025 -------------------------------------------------
    sm = led.arc("sp-smsub-pc2025")
    sm.require(r"PRESTAÇÃO DE CONTAS FINAL 2025 SECRETARIA MUNICIPAL DAS SUBPREFEITURAS \(SMSUB\)", "title")
    rows = [sm.groups(r"1137\s+Pavimentação e Recapeamento de Vias " + tag
                      + r"\s+R\$([\d.,]+)\s+R\$[\d.,]+\s+R\$[\d.,]+\s+R\$[\d.,]+\s+R\$([\d.,]+)", f"line 1137 {tag}")
            for tag in (r"\[MOB\]", r"\[LIVRE\]\[BP\]", r"\[LIVRE\](?!\[)")]
    approved = round(sum(num_es(r[0]) for r in rows) / 1e6, 3)
    paid = round(sum(num_es(r[1]) for r in rows) / 1e6, 3)
    note = ("Sums the three lines of budget item 1137, Pavimentação e Recapeamento de Vias, in the summary table of "
            "the Subprefeituras' final 2025 accounts, divided by one million and rounded to three decimals.")
    scope = ("The document does not name the fund these lines belong to, and it sits among the city's licensing "
             "documents; it is one set of paving lines, not the city's whole paving budget.")
    claims.append(led.base(
        "sp-smsub-pc2025", id="sp-smsub-paving-approved-2025",
        statement=f"São Paulo's Subprefeituras accounts show {approved} {BRL} approved for street paving and "
                  "resurfacing in 2025.",
        value=approved, unit=BRL, period="2025", kind="spending", method=note + " Column: valor aprovado 2025.",
        confidence="provisional", caveats=scope))
    claims.append(led.base(
        "sp-smsub-pc2025", id="sp-smsub-paving-paid-2025",
        statement=f"São Paulo's Subprefeituras accounts show {paid} {BRL} paid for street paving and resurfacing by "
                  "31 December 2025.",
        value=paid, unit=BRL, period="2025", kind="spending", method=note + " Column: valor pago até 31/12/2025.",
        confidence="provisional", caveats=scope + " Further sums were committed and left to be paid later."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

#!/usr/bin/env python3
"""Extract behavior for Lima: derive claims from archived copies in sources/.

Lima's archives are thin. Seven of ten listed sources were fetched; three returned 404 (two Congress
documents and the PLANMET plan), and one fetched archive, the Mesa de Concertación spending analysis,
is a bot-verification page with no content. Of the rest:

- The state news agency Andina reports a Contraloría compliance audit of a 2018 pavement service that
  EMAPE contracted for metropolitan roads: the contract amount, the loss the audit found, and the number
  of interventions the contract covered. The count of interventions is written; the two sol amounts are
  spending in PEN, which the kind_units check does not yet accept, so extract_common holds them.
- Caretas reports the Metropolitan Council's 2026 transfer to EMAPE for maintenance of the Panamericana
  Norte, Panamericana Sur and the Ramiro Prialé expressway; also PEN, also held.

Not written: the Defensoría del Pueblo press note of April 2025 names damaged metropolitan roads in Lima
Norte but gives no count; the Expreso article quotes engineers and gives no official figure; the two
Lima Cómo Vamos surveys report residents' satisfaction with the state of streets and plazas, which is
perception, neither a count of requests nor a measure of the pavement, and the ledger has no kind for it
(see notes.md).

Run with: python3 -I scripts/extract_lima.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "lima"
ANDINA = "lima-andina-emape-contraloria"
CARETAS = "lima-caretas-emape-134m"
JOURNALISM = "Reported by a news outlet, not read from the audit report or council record itself."


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    a = led.arc(ANDINA)
    a.require(r"La auditoría de cumplimiento de la Contraloría comprendió .{0,300}correspondiente al período enero a "
              r"diciembre del 2018", "audit scope 2018")
    a.require(r"Informe de la Auditoría de Cumplimiento N° 044-2019-2-0434-AC", "report number")
    n = int(a.get(r"se efectuó en (\d+) intervenciones que comprenden vías metropolitanas", "interventions"))
    claims.append(led.base(
        ANDINA, id="lima-emape-2018-pavement-interventions",
        statement=f"A 2018 pavement service contracted by EMAPE for metropolitan roads in Lima was carried out in {n} "
                  "interventions, according to the state news agency's report of a Contraloría compliance audit "
                  "covering 2018.",
        value=n, unit="interventions on metropolitan roads", period="2018", kind="program_output",
        method="Read from the Andina report: 'se efectuó en ... intervenciones que comprenden vías metropolitanas'. The "
               "report names the audit as Informe de Auditoría de Cumplimiento N° 044-2019-2-0434-AC.",
        confidence="provisional",
        caveats=JOURNALISM + " One contract of one year, not EMAPE's whole programme. The audit found that the "
                             "contractor skipped quality tests and used materials outside the specification, and that "
                             "interventions in two districts showed structural failures."))

    m = a.groups(r"perjuicio económico por 1 millón ([\d,]+) soles", "loss")
    loss = 1_000_000 + num(m[0])
    c = a.groups(r"cuyo monto contractual asciende a 7 millones ([\d,]+\.\d+) soles", "contract amount")
    contract = round(7_000_000 + num(c[0]), 2)
    if not loss < contract:
        raise ExtractError(f"loss {loss} is not below the contract amount {contract}")
    for cid, v, what in (("lima-emape-2018-pavement-contract", contract, "the contract amount of the 2018 pavement service"),
                         ("lima-emape-2018-audit-loss", loss, "the economic loss the Contraloría found in that service")):
        claims.append(led.base(
            ANDINA, id=cid,
            statement=f"Andina reports {what} contracted by EMAPE as {v:,} soles (2018).",
            value=v, unit="PEN", period="2018", kind="spending",
            method="Read from the Andina report, written in words and figures ('7 millones 469,499.83 soles', "
                   "'1 millón 535,908 soles').",
            confidence="provisional", caveats=JOURNALISM))

    k = led.arc(CARETAS)
    k.require(r"Sesión Ordinaria de Concejo N\.º 3-2026", "council session")
    mil = k.groups(r"transferencia financiera de S/(\d+) millones (\d+) mil a la Empresa Municipal", "transfer")
    amount = int(mil[0]) * 1_000_000 + int(mil[1]) * 1000
    if int(k.get(r"aprobó la transferencia de más de S/(\d+) millones a Emape", "headline amount")) != int(mil[0]):
        raise ExtractError("transfer amounts disagree within the Caretas item")
    claims.append(led.base(
        CARETAS, id="lima-emape-transfer-2026",
        statement=f"Caretas reports that Lima's Metropolitan Council approved a transfer of {amount:,} soles to EMAPE in "
                  "2026 for maintenance of the Panamericana Norte, Panamericana Sur and the Ramiro Prialé expressway.",
        value=amount, unit="PEN", period="2026", kind="spending",
        method="Read from 'transferencia financiera de S/... millones ... mil' in the Caretas item.",
        confidence="provisional",
        caveats=JOURNALISM + " The mayor is quoted saying the money is the performance bond of the former toll-road "
                             "concessionaire, not the ordinary municipal budget."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

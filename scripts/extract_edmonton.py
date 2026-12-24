#!/usr/bin/env python3
"""Extract behavior for Edmonton: derive claims from archived copies in sources/.

Edmonton's figures come from the city's own pages:

- "New tool in the battle against Edmonton's potholes", a City of Edmonton story on its Transforming
  Edmonton site (posted May 21, 2025): the year's asphalt road maintenance budget, potholes filled in
  2024, 311 pothole reports in 2024 and the share that were duplicates, the 2025 counts of pothole
  notifications and potholes repaired up to May 4, and the length of paved streets and alleys the
  inspectors cover.
- The pothole damage claims page: potholes filled in 2019 (a lower bound), the share of 2018 damage
  claims found valid (an upper bound) and the notice period for a claim.
- The types of roadway repairs page: the service level for inspecting and repairing gravel roads
  after a notification.
- The 311 open data page: the number of inquiries 311 answers a year, across all services.

Each page is checked for the City of Edmonton's name before anything is read from it. The story's
"this year" is read as 2025 from its posting date, which the script checks; the page also shows a
later date (October 28, 2026), taken to be an update, so the year is recorded in each caveat.

Not written:
- The open data portal page describes the portal and lists no pothole or road figures.
- The two CTV News stories are journalism, and their archived copies hold only headlines and photo
  captions (the article bodies are drawn by script): "more than 30,000 potholes ... filled so far this
  year" (March 31, 2026) and "more than 200% increase in pothole fills" (April 15, 2025). Leads only.
- The CBC story on neighbourhood complaints was not retrieved.
- The story's count of ten district inspectors and the six years of data behind the app's predictions
  describe staffing and method, not the pavement or the repair program, and are left to the prose.

Run with: python3 -I scripts/extract_edmonton.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "edmonton"
STORY = "edm-new-pothole-tool"
CLAIMS_PAGE = "edm-pothole-damage-claims"
REPAIRS = "edm-roadway-repair-types"
OPEN311 = "edm-311-open-data"
STORY_DOC = "the City of Edmonton story 'New tool in the battle against Edmonton's potholes' (posted May 21, 2025)"
CAD = "million Canadian dollars"


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- City story, Transforming Edmonton, May 21, 2025 ------------------------------------------
    s = led.arc(STORY)
    s.require(r"new tool in the battle against Edmonton's potholes by City of Edmonton \| Posted on May 21, 2025",
              "story title, publisher and date")
    year_note = ("'This year' is read as 2025 from the story's posting date (May 21, 2025); the page also shows "
                 "October 28, 2026, taken to be a later update.")
    budget = float(s.get(r"The City budget is \$([\d.]+) million this year for asphalt road maintenance", "budget"))
    claims.append(led.base(
        STORY, id="edm-asphalt-road-maintenance-budget-2025",
        statement=f"The City of Edmonton's budget for asphalt road maintenance is {budget} million Canadian dollars in "
                  "2025, according to a city story posted in May 2025.",
        value=budget, unit=CAD, period="2025", kind="spending",
        method=f"Read from {STORY_DOC}: 'The City budget is $11.7 million this year for asphalt road maintenance.'",
        confidence="provisional",
        caveats="A budget, not money spent, and the story does not say which activities asphalt road maintenance "
                "covers beyond pothole repair. " + year_note))
    filled = num(s.get(r'"City crews filled ([\d,]+) potholes in 2024,"', "potholes filled 2024"))
    claims.append(led.base(
        STORY, id="edm-potholes-filled-2024",
        statement=f"City of Edmonton crews filled {filled:,} potholes in 2024, according to a city district inspector "
                  "quoted in a city story.",
        value=filled, unit="potholes filled", period="2024", kind="program_output",
        method=f"Read from {STORY_DOC}, which quotes a district inspector with the city's Infrastructure Maintenance team.",
        confidence="provisional",
        caveats="A count of crew work, quoted from a city staff member in a city story rather than from a report. It "
                "measures what crews did, not the pavement and not what residents reported."))
    reports = num(s.get(r"In 2024, the City received ([\d,]+) reports of potholes", "311 reports 2024"))
    s.require(r"inspectors also rely on Edmontonians to report roadway issues to 311", "reports come through 311")
    demand_caveat = ("It counts what residents reported, which depends on 311 use, trust and demographics; it does not "
                     "measure road condition and must not be used to compare cities.")
    claims.append(led.base(
        STORY, id="edm-311-pothole-reports-2024",
        statement=f"The City of Edmonton received {reports:,} reports of potholes, as 311 requests, in 2024.",
        value=reports, unit="pothole reports (311 requests)", period="2024", kind="reported_demand",
        method=f"Read from {STORY_DOC}: 'In 2024, the City received 7,544 reports of potholes.' The story says residents "
               "report roadway issues to 311 by app, phone, in person or online.",
        confidence="provisional",
        caveats="The story gives the figure before removing duplicates, which it puts at a fifth of reports. "
                + demand_caveat))
    dup = num(s.get(r"reports of potholes\. (Twenty|\d+) per cent were duplicates", "duplicate share", 1)
              .replace("Twenty", "20"))
    s.require(r"If 20 per cent were duplicates last year", "duplicate share repeated")
    claims.append(led.base(
        STORY, id="edm-311-pothole-reports-duplicate-share-2024",
        statement=f"{dup} percent of the pothole reports (311 requests) the City of Edmonton received in 2024 were "
                  "duplicates, according to a city story.",
        value=dup, unit="percent of pothole reports", period="2024", kind="reported_demand",
        method=f"Read from {STORY_DOC}, which says twenty per cent were duplicates and repeats it as 20 per cent in a quote.",
        confidence="provisional",
        caveats="The story says the city's new Repair app filters out duplicate reports automatically. " + demand_caveat))
    notes, repaired = (num(x) for x in s.groups(
        r"This year, 311 has received ([\d,]+) pothole notifications and repaired ([\d,]+) potholes as of May 4",
        "2025 to date"))
    claims.append(led.base(
        STORY, id="edm-311-pothole-notifications-2025-to-may-4",
        statement=f"Edmonton's 311 had received {notes:,} pothole notifications (requests) in 2025 as of May 4, "
                  "according to a city story.",
        value=notes, unit="pothole notifications (311 requests)", period="2025, to May 4", kind="reported_demand",
        method=f"Read from {STORY_DOC}: 'This year, 311 has received 9,772 pothole notifications ... as of May 4.'",
        confidence="provisional",
        caveats="A count for part of a year, and whether duplicates are removed is not stated. " + year_note + " "
                + demand_caveat))
    claims.append(led.base(
        STORY, id="edm-potholes-repaired-2025-to-may-4",
        statement=f"Edmonton had repaired {repaired:,} potholes in 2025 as of May 4, according to a city story.",
        value=repaired, unit="potholes repaired", period="2025, to May 4", kind="program_output",
        method=f"Read from {STORY_DOC}: '... and repaired 115,869 potholes as of May 4.' The sentence's subject is 311, "
               "but repairs are done by city crews.",
        confidence="provisional",
        caveats="A count of crew work for part of a year. " + year_note))
    km = num(s.get(r"assessing Edmonton's ([\d,]+) kilometres of paved streets and alleys", "paved network"))
    claims.append(led.base(
        STORY, id="edm-paved-streets-alleys-km",
        statement=f"Edmonton's district inspectors assess {km:,} kilometres of paved streets and alleys, according to a "
                  "city story posted in May 2025.",
        value=km, unit="kilometres of paved streets and alleys", period="stated May 2025", kind="policy",
        method=f"Read from {STORY_DOC}.",
        confidence="provisional",
        caveats="A round figure for the network the inspectors cover; whether it counts centreline or lane length is "
                "not stated. The story also gives 500 kilometres of sidewalks."))

    # ---- Pothole damage claims page -----------------------------------------------------------------
    c = led.arc(CLAIMS_PAGE)
    c.require(r"Potholes are an unavoidable occurrence on Edmonton streets", "page names Edmonton")
    c.require(r"© 2026 City of Edmonton", "page footer")
    f19 = num(c.get(r"City crews filled over ([\d,]+) potholes in 2019", "potholes filled 2019"))
    claims.append(led.base(
        CLAIMS_PAGE, id="edm-potholes-filled-2019",
        statement=f"City of Edmonton crews filled over {f19:,} potholes in 2019, according to the city's pothole damage "
                  "claims page.",
        value=f19, unit="potholes filled (lower bound)", period="2019", kind="program_output",
        method="Read from the City of Edmonton pothole damage claims page: 'City crews filled over 500,000 potholes in "
               "2019.' The value is the stated lower bound.",
        confidence="provisional",
        caveats="A rounded lower bound ('over'), not an exact count. It measures crew work, not the pavement."))
    valid = num(c.get(r"less than (\d+)% of submitted claims in 2018 met these legal criteria and were determined to be "
                      r"valid claims", "valid claims share"))
    claims.append(led.base(
        CLAIMS_PAGE, id="edm-damage-claims-valid-share-2018",
        statement=f"Less than {valid} percent of the pothole damage claims submitted to the City of Edmonton in 2018 "
                  "met the legal criteria and were found valid, according to the city's claims page.",
        value=valid, unit="percent of submitted pothole damage claims (upper bound)", period="2018", kind="program_output",
        method="Read from the City of Edmonton pothole damage claims page: 'less than 10% of submitted claims in 2018 met "
               "these legal criteria and were determined to be valid claims.' The value is the stated upper bound.",
        confidence="provisional",
        caveats="An upper bound; the number of claims submitted is not given. Under provincial law the city is liable "
                "only when, among other criteria, the road was outside a reasonable state of repair and the city knew or "
                "ought to have known of it."))
    notice = num(c.get(r"Written notice of the incident is provided to the City within thirty \((\d+)\) days of the "
                       r"occurrence", "notice period"))
    claims.append(led.base(
        CLAIMS_PAGE, id="edm-damage-claim-notice-days",
        statement=f"The City of Edmonton considers a pothole damage claim only if written notice reaches it within "
                  f"{notice} days of the incident, as its claims page stated when retrieved in 2026.",
        value=notice, unit="days", period="2026", kind="policy",
        method="Read from the criteria list on the City of Edmonton pothole damage claims page.",
        confidence="provisional",
        caveats="One of five criteria that must all be met under provincial law. Provincial highways within the city, "
                "such as Anthony Henday Drive, are the province's responsibility."))

    # ---- Types of roadway repairs page ---------------------------------------------------------------
    r = led.arc(REPAIRS)
    r.require(r"Types of Roadway Repairs", "page title")
    r.require(r"© 2026 City of Edmonton", "page footer naming Edmonton")
    lo, hi = (num(x) for x in r.groups(
        r"The City currently has a service level of (\d+)-(\d+) days following a notification to inspect and repair "
        r"gravel roads", "gravel road service level"))
    claims.append(led.base(
        REPAIRS, id="edm-gravel-road-repair-service-level-days",
        statement=f"The City of Edmonton's service level is {lo} to {hi} days after a notification to inspect and repair "
                  "gravel roads, as its roadway repairs page stated when retrieved in 2026.",
        value=lo, unit=f"to {hi} days after a notification (city's stated range)", period="2026", kind="policy",
        method="Read from the service levels section of the City of Edmonton types of roadway repairs page. The value is "
               "the low end of the stated range.",
        confidence="provisional",
        caveats="Applies to gravel and oiled roads only, not to potholes on paved streets; the page says the window lets "
                "roads dry and stabilize before repair. No achieved figure is given."))

    # ---- 311 open data page -------------------------------------------------------------------------
    o = led.arc(OPEN311)
    o.require(r"311 Open Data is part of the Open City initiative which guides the development of innovative solutions "
              r"to connect Edmontonians", "page names Edmonton")
    inq = num(o.get(r"311 responds to approximately ([\d,]+) inquiries a year", "311 inquiries a year"))
    claims.append(led.base(
        OPEN311, id="edm-311-inquiries-yearly-all-types",
        statement=f"Edmonton's 311 responds to approximately {inq:,} inquiries a year, counting every type of service and "
                  "information request, according to its open data page.",
        value=inq, unit="311 inquiries a year (all request types)", period="page as retrieved December 2026",
        kind="reported_demand",
        method="Read from the City of Edmonton 311 open data page: '311 responds to approximately 900,000 inquiries a "
               "year.' No year is given.",
        confidence="provisional",
        caveats="An approximate, undated figure covering every service and information request, not potholes alone. "
                + demand_caveat))
    if len({c["id"] for c in claims}) != len(claims):
        raise ExtractError("duplicate claim ids")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

#!/usr/bin/env python3
"""Extract behavior for Dublin: derive claims from archived copies in sources/.

Dublin City Council's figures come from two of its own reports:

- The Annual Report and Accounts 2024, which carries the council's National Oversight and Audit
  Commission (NOAC) performance indicators for 2024. The roads indicators give the share of each
  local road class rated on the Pavement Surface Condition Index (PSCI) and the share of each
  class's length in each PSCI band, kilometres strengthened and resealed, and the works narrative
  (roads maintained, defects made safe, critical defects within 24 hours).
- The Annual Service Delivery Plan 2025 end of year report: roads service requests recorded and
  resolved, defects repaired or made safe, and Priority 1 requests made safe within 24 hours, by
  half year, plus the 2025 works programme target.

The PSCI bands are percentages of each class's whole length, so for each class they sum to the share
rated; the script checks that. Euro amounts are written as spending claims and held back by
extract_common.run until the publish check accepts euros (proposal 2026-12-13-001).

The LGMA trend report for 2014-2019 describes the PSCI scale but reports national figures only;
the LASNTG regional road survey and TII's network indicators are national; the council's
maintaining-roads page has no figure. None gives a Dublin City number.

Run with: python3 -I scripts/extract_dublin.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "dublin"
AR = "dcc-annual-report-2024"
AR_DOC = "the NOAC performance indicator report for 2024 in Dublin City Council's Annual Report and Accounts 2024"
AR_NARR = "the roads maintenance highlights in Dublin City Council's Annual Report and Accounts 2024"
SD = "dcc-service-delivery-progress-2025"
SD_DOC = "the roads and public realm indicators in Dublin City Council's Annual Service Delivery Plan 2025 end of year report"
EUR = "euros"

CLASSES = (("b", "primary", "Local Primary", "24"), ("c", "secondary", "Local Secondary", "24"),
           ("d", "tertiary", "Local Tertiary", "60"))
BANDS = (("1", "1-4", "some to severe structural distress"), ("2", "5-6", "surface defects and localised distress"),
         ("3", "7-8", "surface defects"), ("4", "9-10", "no defects or less than 10 percent defective"))


def psci(rated):
    return {"name": "Pavement Surface Condition Index (PSCI)",
            "scale": "1 to 10, reported in four bands (1-4, 5-6, 7-8, 9-10); the national trend report on these "
                     "indicators describes 10 as excellent and 1 as failed",
            "survey_year": "rated in the 24 months (60 for local tertiary roads) to 31 December 2024",
            "network_share_surveyed": rated,
            "survey_method": "visual rating of the road surface on the national PSCI scale; the council's survey "
                             "method and dates within the period are not stated"}


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Annual Report and Accounts 2024: NOAC indicators -------------------------------------------
    a = led.arc(AR)
    a.require(r"NOAC Performance Indicator Report 01 January 2024", "NOAC indicator report heading")
    a.require(r"B\. \(a\.1\) The percentage length of Regional roads that received a PSCI rating of 1-4 in the 24 month "
              r"period pr[io]+r to 31/12/2024 -", "regional roads not reported")
    for letter, key, label, months in CLASSES:
        rated = num(a.get(rf"A\. \({letter}\) The percentage of {label} roads that received a PSCI rating in the {months} "
                          rf"month period prior to 31/12/2024 ([\d.]+) %", f"{label} share rated"))
        bands = []
        for i, band, meaning in BANDS:
            v = num(a.get(rf"B\. \({letter}\.{i}\) The percentage length of {label} roads that received a PSCI rating of "
                          rf"{band} in the {months} month period prior to 31/12/2024 ([\d.]+) %", f"{label} band {band}"))
            bands.append((i, band, meaning, v))
        if abs(sum(b[3] for b in bands) - rated) > 0.011:
            raise ExtractError(f"{label} bands sum to {sum(b[3] for b in bands)}, not the share rated {rated}")
        claims.append(led.base(
            AR, id=f"dub-local-{key}-psci-rated-2024",
            statement=f"Dublin City Council rated {rated} percent of its {label} roads on the Pavement Surface Condition "
                      f"Index in the {months} months to 31 December 2024.",
            value=rated, unit=f"percent of {label.lower()} roads", period=f"{months} months to 31 December 2024",
            kind="policy",
            method=f"Read from indicator R1 A.({letter}) of {AR_DOC}.",
            confidence="provisional",
            caveats="The share of the class's length that received a rating in the period; it measures how much of the "
                    "network was surveyed, not the condition of the roads."))
        for i, band, meaning, v in bands:
            claims.append(led.base(
                AR, id=f"dub-local-{key}-psci-{band.replace('-', 'to')}-2024",
                statement=f"Dublin City Council reports that {v} percent of the length of its {label} roads received a "
                          f"Pavement Surface Condition Index rating of {band} in the {months} months to 31 December 2024.",
                value=v, unit=f"percent of {label.lower()} road length", period=f"{months} months to 31 December 2024",
                kind="measured_condition",
                method=f"Read from indicator R1 B.({letter}.{i}) of {AR_DOC}; the four bands for the class sum to the "
                       f"share rated ({rated} percent).",
                confidence="provisional",
                caveats=f"A share of the class's whole length, not of the length rated; {round(100 - rated, 2)} percent of "
                        f"{label} roads had no rating in the period. Band {band} is described nationally as {meaning}.",
                condition_index=psci(rated)))

    for key, label, what in (("regional", "regional", "A"), ("local", "local", "C")):
        km = num(a.get(rf"{what}\.1 Kilometres of {label} road strengthened during 2024 ([\d.]+) km", f"{label} strengthened"))
        spend = a.get(rf"{what}\.2 The amount expended on {label} roads? strengthening work during 2024 €([\d,.]+)",
                      f"{label} strengthening spend")
        claims.append(led.base(
            AR, id=f"dub-{key}-road-strengthened-km-2024",
            statement=f"Dublin City Council strengthened {km} km of {label} road in 2024.",
            value=km, unit="kilometres of road", period="2024", kind="program_output",
            method=f"Read from indicator R2 {what}.1 of {AR_DOC}.", confidence="provisional",
            caveats="Under the NOAC guidance, strengthening is a structural overlay or inlay and includes reconstruction."))
        claims.append(led.base(
            AR, id=f"dub-{key}-road-strengthening-spend-2024",
            statement=f"Dublin City Council spent {num(spend)} euros on {label} road strengthening in 2024.",
            value=num(spend), unit=EUR, period="2024", kind="spending",
            method=f"Read from indicator R2 {what}.2 of {AR_DOC}.", confidence="provisional",
            caveats="Money spent on strengthening works only, not all road maintenance."))
    for key, label, what in (("regional", "regional", "B"), ("local", "local", "D")):
        km = num(a.get(rf"{what}\.1 Kilometres of {label} road resealed during 2024 ([\d.]+) km", f"{label} resealed"))
        claims.append(led.base(
            AR, id=f"dub-{key}-road-resealed-km-2024",
            statement=f"Dublin City Council reports {km} km of {label} road resealed in 2024.",
            value=km, unit="kilometres of road", period="2024", kind="program_output",
            method=f"Read from indicator R2 {what}.1 of {AR_DOC}.", confidence="provisional",
            caveats="Resealing is a surface dressing; the council reports none in 2024, and the reported spending on it "
                    "is also zero."))

    enq, defects = (num(x) for x in a.groups(
        r"over ([\d,]+) customer enquiries and service requests were resolved and over ([\d,]+) defects and hazards on the "
        r"road network were repaired and/or made safe", "2024 requests and defects"))
    crit = num(a.get(r"on average ([\d.]+)% of critical defects and hazards were repaired and/or made safe within 24 hours of "
                     r"being recorded", "critical defects within 24 hours"))
    spend, cw, fp = (num(x) for x in a.groups(
        r"Annual Works Programme to the value of approximately €([\d.]+) Million in 2024\. This enabled the upgrading of "
        r"approximately (\d+)km of carriageway and (\d+)km of footpaths", "2024 works programme"))
    claims.append(led.base(
        AR, id="dub-requests-resolved-2024",
        statement=f"Dublin City Council's road maintenance services resolved over {enq:,} customer enquiries and service "
                  "requests in 2024.",
        value=enq, unit="enquiries and requests resolved", period="2024", kind="program_output",
        method=f"Read from {AR_NARR}.", confidence="provisional",
        caveats="A count of requests the council closed, stated as a lower bound ('over'). It mixes enquiries with service "
                "requests, covers roads and footpaths, and counts council work, not the number of requests made."))
    claims.append(led.base(
        AR, id="dub-defects-made-safe-2024",
        statement=f"Dublin City Council repaired or made safe over {defects:,} defects and hazards on its road network in "
                  "2024.",
        value=defects, unit="defects and hazards repaired or made safe", period="2024", kind="program_output",
        method=f"Read from {AR_NARR}.", confidence="provisional",
        caveats="Stated as a lower bound. Defects include potholes among other hazards; the pothole share is not given, "
                "and making safe can be a temporary repair."))
    claims.append(led.base(
        AR, id="dub-critical-defects-24h-2024",
        statement=f"Dublin City Council repaired or made safe on average {crit} percent of critical defects and hazards within "
                  "24 hours of their being recorded in 2024.",
        value=crit, unit="percent of critical defects", period="2024", kind="response_time",
        method=f"Read from {AR_NARR}.", confidence="provisional",
        caveats="An average over the year; critical defects are not defined in the report, and no target is stated."))
    for key, label, v in (("carriageway", "carriageway", cw), ("footpath", "footpaths", fp)):
        claims.append(led.base(
            AR, id=f"dub-{key}-upgraded-km-2024",
            statement=f"Dublin City Council's 2024 annual works programme upgraded approximately {v} km of {label}.",
            value=v, unit="kilometres", period="2024", kind="program_output",
            method=f"Read from {AR_NARR}.", confidence="provisional",
            caveats="Approximate. A progress update earlier in the same report expected about 35 km of carriageway "
                    "resurfacing or reconstruction from a 20 million euro programme in 2024."))
    claims.append(led.base(
        AR, id="dub-works-programme-spend-2024",
        statement=f"Dublin City Council delivered a road maintenance annual works programme worth approximately {spend} "
                  "million euros in 2024.",
        value=spend, unit="million euros", period="2024", kind="spending",
        method=f"Read from {AR_NARR}.", confidence="provisional",
        caveats="Approximate; the same report's progress update expected a 20 million euro programme."))
    plan_eur, plan_km = (num(x) for x in a.groups(
        r"on target to deliver a €(\d+) million Annual Works Programme in 2024\. This will achieve approximately (\d+)km of "
        r"carriageway resurfacing", "2024 works programme expectation"))
    claims.append(led.base(
        AR, id="dub-carriageway-planned-km-2024",
        statement=f"Dublin City Council expected its 2024 annual works programme to achieve approximately {plan_km} km of "
                  "carriageway resurfacing or reconstruction.",
        value=plan_km, unit="kilometres of carriageway", period="2024", kind="policy",
        method="Read from the corporate plan progress table (objective 4.5.1) in Dublin City Council's Annual Report and "
               "Accounts 2024.", confidence="provisional",
        caveats=f"An expectation tied to a {plan_eur} million euro programme; the year-end highlights report about 13 km of "
                "carriageway upgraded from a programme of about 12.5 million euros. The report does not explain the "
                "difference."))

    # ---- Annual Service Delivery Plan 2025, end of year report ----------------------------------------
    s = led.arc(SD)
    s.require(r"ANNUAL SERVICE DELIVERY PLAN 2025 » END OF YEAR REPORT", "report title")
    s.require(r"Roads & Public Realm Service Objectives 2025", "roads section")

    def halves(label, pattern):
        h1, h2, tot = (num(x) for x in s.groups(pattern, label))
        if h1 + h2 != tot:
            raise ExtractError(f"{label}: halves {h1} + {h2} do not sum to {tot}")
        return h1, h2, tot

    rec = halves("service requests recorded",
                 r"Total number of service requests recorded ([\d,]+) ([\d,]+) Total for 2025: ([\d,]+)")
    res = halves("service requests resolved",
                 r"Total number of service requests resolved ([\d,]+) ([\d,]+) Total for 2025: ([\d,]+)")
    fix = halves("defects repaired", r"Total number of defects repaired and/or ([\d,]+) ([\d,]+) Total for 2025: ([\d,]+) "
                                     r"made safe")
    claims.append(led.base(
        SD, id="dub-roads-service-requests-recorded-2025",
        statement=f"Dublin City Council recorded {rec[2]:,} roads service requests in 2025.",
        value=rec[2], unit="service requests", period="2025", kind="reported_demand",
        method=f"Read from {SD_DOC}; the two half-year figures ({rec[0]:,} and {rec[1]:,}) sum to the total.",
        confidence="provisional",
        caveats="A count of requests made to the roads service, covering every kind of request it handles, not potholes "
                "alone. It measures how much people report, which depends on awareness and ease of reporting, and it "
                "does not measure the roads."))
    claims.append(led.base(
        SD, id="dub-roads-service-requests-resolved-2025",
        statement=f"Dublin City Council resolved {res[2]:,} roads service requests in 2025.",
        value=res[2], unit="service requests resolved", period="2025", kind="program_output",
        method=f"Read from {SD_DOC}; the two half-year figures ({res[0]:,} and {res[1]:,}) sum to the total.",
        confidence="provisional",
        caveats="Requests resolved in the year, which need not be the same requests as those recorded in it."))
    claims.append(led.base(
        SD, id="dub-defects-made-safe-2025",
        statement=f"Dublin City Council repaired or made safe {fix[2]:,} road defects in 2025.",
        value=fix[2], unit="defects repaired or made safe", period="2025", kind="program_output",
        method=f"Read from {SD_DOC}; the two half-year figures ({fix[0]:,} and {fix[1]:,}) sum to the total.",
        confidence="provisional",
        caveats="Defects include potholes among other hazards; the pothole share is not given, and making safe can be a "
                "temporary repair. The same table records 4,903 defects in the year."))
    p1, p2 = (num(x) for x in s.groups(r"Percentage of Priority 1 service requests \(all ([\d.]+)% ([\d.]+)% critical "
                                       r"defects\) made safe and/or repaired within 24hrs", "Priority 1 within 24 hours"))
    for key, label, v in (("2025-h1", "January to June 2025", p1), ("2025-h2", "July to December 2025", p2)):
        claims.append(led.base(
            SD, id=f"dub-priority-1-within-24h-{key}",
            statement=f"Dublin City Council made safe or repaired {v} percent of Priority 1 roads service requests (all "
                      f"critical defects) within 24 hours in {label}.",
            value=v, unit="percent of Priority 1 requests", period=label, kind="response_time",
            method=f"Read from {SD_DOC}.", confidence="provisional",
            caveats="No target is stated in the table, and no figure for the whole year is given."))
    eur, ckm, fkm = (num(x) for x in s.groups(r"Investment of €([\d.]+) Million to [\d.]+% [\d.]+% upgrade c\. (\d+)km of "
                                              r"carriageways and (\d+)km of footpaths", "2025 works programme target"))
    claims.append(led.base(
        SD, id="dub-carriageway-target-km-2025",
        statement=f"Dublin City Council's 2025 target was to upgrade about {ckm} km of carriageways through its planned road "
                  "maintenance work programme.",
        value=ckm, unit="kilometres of carriageway", period="2025", kind="policy",
        method=f"Read from the target column of {SD_DOC}.", confidence="provisional",
        caveats=f"A target tied to an investment of {eur} million euros, with about {fkm} km of footpaths; the report gives "
                "progress as percentages whose basis it does not explain, not kilometres achieved."))
    claims.append(led.base(
        SD, id="dub-works-programme-target-2025",
        statement=f"Dublin City Council's 2025 target was an investment of {eur} million euros in its planned road "
                  "maintenance work programme.",
        value=eur, unit="million euros", period="2025", kind="spending",
        method=f"Read from the target column of {SD_DOC}.", confidence="provisional",
        caveats="A target, not money spent."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

#!/usr/bin/env python3
"""Extract behavior for New Orleans: derive claims from archived copies in sources/.

Two archived pages carry numbers. The Department of Public Works' potholes page gives the potholes its
Maintenance Division filled in each year from 2011 to 2016 and a running total since May 2010. The
Office of Inspector General's page for its March 2022 inspection of NOLA 311 pothole repairs says that a
pavement analysis the City published in 2016 showed 65 percent of the city's streets in poor or very
poor condition; that figure is the Inspector General's account of a city analysis that was not itself
fetched, so it stays provisional.

The yearly counts are cross-checked against the running total: the six years from 2011 to 2016 sum to
just over the stated "over 360,000" since May 2010, which is consistent. The page does not say when the
total was counted.

Not written: the NOLA 311 page and the public infrastructure page describe channels and programmes in
words; the data.gov catalog record of the 311 OPCD calls dataset gives the dataset's identifiers and
dates but no counts. The inspection report, its brief and the 311 dataset itself were not archived; they
are leads for version 2 in notes.md.

Run with: python3 -I scripts/extract_new_orleans.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "new-orleans"
DPW = "nola-potholes"
OIG = "nola-oig-311-potholes"
FILLED = ("A count of potholes the Department of Public Works filled, as the department states it. It measures "
          "repair work, not road condition or residents' requests. The page does not say whether the years are "
          "calendar or fiscal years, nor whether potholes on state roads or those referred to utilities are "
          "included. It was last updated in October 2026 but gives no year after 2016.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    p = led.arc(DPW)
    p.require(r"The Department of Public Works' Maintenance Division is responsible for filling potholes", "who fills")
    total = num(p.get(r"Since May 2010, the City has filled over ([\d,]+) potholes", "running total"))
    years = {}
    for y in range(2011, 2017):
        years[y] = num(p.get(rf"In {y}[.,] DPW filled ([\d,]+) potholes", f"potholes filled {y}"))
    s = sum(years.values())
    if not total <= s < total * 1.2:
        raise ExtractError(f"yearly counts {s} do not fit the running total of over {total}")
    for y, v in years.items():
        claims.append(led.base(
            DPW, id=f"nola-potholes-filled-{y}",
            statement=f"New Orleans' Department of Public Works filled {v:,} potholes in {y}, according to the "
                      "department's potholes page.",
            value=v, unit="potholes filled", period=str(y), kind="program_output",
            method=f"Read from the line for {y} in the list of yearly totals on the department's potholes page.",
            confidence="provisional", caveats=FILLED))
    claims.append(led.base(
        DPW, id="nola-potholes-filled-since-may-2010",
        statement=f"New Orleans had filled over {total:,} potholes since May 2010, according to the Department of "
                  "Public Works' potholes page.",
        value=total, unit="potholes filled (running total, stated as over)", period="May 2010 to an unstated date",
        kind="program_output",
        method="Read from the opening paragraph of the department's potholes page and compared with the sum of "
               f"the yearly figures for 2011 to 2016 ({s:,}).",
        confidence="provisional",
        caveats=FILLED + f" A lower bound as stated. The six yearly figures for 2011 to 2016 sum to {s:,}, which is "
                "consistent with it; the page does not say when the total was counted."))

    o = led.arc(OIG)
    o.require(r"Inspection of NOLA 311 Call Center Pothole Repairs Request", "title")
    o.require(r"March 10, 2022", "date")
    o.require(r"street repair via RoadworkNola, a joint effort between the Department of Public Works \(DPW\) and "
              r"the Sewerage and Water Board", "RoadworkNola")
    share = int(o.get(r"In 2016 the City published a pavement analysis which showed (\d+) percent of the city's "
                      r"streets were in poor or very poor condition", "2016 pavement analysis"))
    claims.append(led.base(
        OIG, id="nola-streets-poor-or-very-poor-2016",
        statement=f"A pavement analysis the City of New Orleans published in 2016 showed {share} percent of the "
                  "city's streets in poor or very poor condition, according to the Office of Inspector General's "
                  "March 2022 inspection of 311 pothole repairs.",
        value=share, unit="per cent of streets rated poor or very poor", period="2016", kind="measured_condition",
        condition_index=dict(
            name="not stated (a pavement analysis published by the City in 2016, as the Inspector General cites it)",
            scale="not stated; the ratings include poor and very poor",
            survey_year="not stated (the analysis was published in 2016)",
            network_share_surveyed="not stated", survey_method="not stated"),
        method="Read from the summary paragraph of the Inspector General's page for the inspection.",
        confidence="provisional",
        caveats="Secondhand: the Inspector General's one-line account of a city analysis that was not fetched. The "
                "index, its rating bands, whether shares are of street miles or segments, and how the streets "
                "were surveyed are not stated. A 2016 figure; the page says the City has since "
                "repaired streets through RoadworkNola, a joint programme of Public Works and the Sewerage and "
                "Water Board, so it may not describe the streets now."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

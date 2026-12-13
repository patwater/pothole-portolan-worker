#!/usr/bin/env python3
"""Extract behavior for Singapore: derive claims from archived copies in sources/.

The Land Transport Authority (LTA) maintains all of Singapore's public roads and publishes no condition index.
What it says about potholes comes through the Ministry of Transport's replies to parliamentary questions:

- The oral reply of 1 February 2021 (Dr Amy Khor) on weather-induced problems: inspection intervals, the
  January 2021 count of potholes identified, the 24-hour repair practice and the share repaired by month end.
- The written reply of 4 February 2025 (Chee Hong Tat) on inspection frequency: the split of 2024's
  potholes between LTA inspections and public feedback, and the fall in potholes detected from 2021 to 2024.
- The written reply of 6 August 2018 (Khaw Boon Wan) on road quality, which repeats the inspection
  intervals and repair practice and is used here only as a cross-check.

The other replies (2021 long-term solutions, 2022 resurfacing coordination, 2023 prevalence, 2025 complete
versus spot resurfacing) carry no figure that is not already above. The LTA road length table stops at 2014
and the data.gov.sg page is a dataset description, so the network denominator is not written as a claim. The
2023/24 sustainability report gives no pothole count. The 2021 news story repeats the ministry's figure and
is not used.

Run with: python3 -I scripts/extract_singapore.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import Ledger, num, run  # noqa: E402

SLUG = "singapore"

DETECTED = ("A count of potholes the LTA found, through its own inspections and through public feedback. It is "
            "neither a measure of pavement condition nor a count of residents' requests, and the ministry gives no "
            "series to set it against beyond its own comparisons.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Oral reply, 1 February 2021 -------------------------------------------------------------------
    oral = led.arc("mot-oral-weather-induced")
    oral.require(r"1 February 2021", "reply date")
    oral.require(r"Reply by Senior Minister of State for Transport Dr Amy Khor", "speaker")
    lane_km = num(oral.get(r"LTA conducts frequent inspections of over ([\d,]+) lane-kilometres of roads",
                           "lane-km inspected"))
    oral.require(r"Expressways are inspected weekly, major roads fortnightly, and all other roads once every two "
                 r"months\.", "inspection intervals")
    claims.append(led.base(
        "mot-oral-weather-induced", id="sg-road-inspection-intervals",
        statement="The Land Transport Authority inspects Singapore's expressways weekly, its major roads "
                  "fortnightly and all other roads once every two months, the Senior Minister of State for "
                  "Transport told Parliament in February 2021.",
        value="weekly", unit="on expressways", period="stated February 2021", kind="policy",
        method="Read from paragraph 1 of the oral reply of 1 February 2021.",
        confidence="provisional",
        caveats=f"The inspections cover more than {lane_km:,} lane-kilometres of road. Major roads are inspected "
                "fortnightly and other roads once every two months. The 2018 written reply gives the same three "
                "intervals (weekly, every two weeks, every eight weeks)."))

    jan = num(oral.get(r"From 1 to 31 January 2021, LTA identified ([\d,]+) potholes on our roads, the highest "
                       r"ever number of potholes recorded in a single month, and more than double the number of a "
                       r"typical wet season month\.", "January 2021 count"))
    claims.append(led.base(
        "mot-oral-weather-induced", id="sg-potholes-identified-jan-2021",
        statement=f"The Land Transport Authority identified {jan:,} potholes on Singapore's roads from 1 to 31 "
                  "January 2021, the most it had recorded in a single month and more than double a typical wet "
                  "season month, the Senior Minister of State for Transport told Parliament.",
        value=jan, unit="potholes identified", period="January 2021", kind="program_output",
        method="Read from paragraph 2 of the oral reply of 1 February 2021.",
        confidence="provisional",
        caveats=DETECTED + " January 2021 was exceptionally wet; the reply ties the count to heavy, prolonged "
                "rainfall."))

    oral.require(r"When a pothole is identified, LTA typically tries to repair it within 24 hours\.", "24 hours")
    claims.append(led.base(
        "mot-oral-weather-induced", id="sg-pothole-repair-practice",
        statement="When a pothole is identified, the Land Transport Authority typically tries to repair it within "
                  "24 hours, the Senior Minister of State for Transport told Parliament in February 2021.",
        value=24, unit="hours", period="stated February 2021", kind="policy",
        method="Read from paragraph 3 of the oral reply of 1 February 2021.",
        confidence="provisional",
        caveats="A stated practice, not a published service standard with results. The 2018 written reply says "
                "defects such as potholes are typically repaired within 24 hours of discovery. No figure for how "
                "often the 24 hours is met is published."))

    share = int(oral.get(r"As of 31 January 2021, about (\d+)% of the potholes have been repaired\.",
                         "share repaired"))
    claims.append(led.base(
        "mot-oral-weather-induced", id="sg-potholes-repaired-share-jan-2021",
        statement=f"About {share} per cent of the potholes identified in January 2021 had been repaired by 31 "
                  "January 2021, the Senior Minister of State for Transport told Parliament.",
        value=share, unit="per cent repaired by month end", period="January 2021", kind="program_output",
        method="Read from paragraph 3 of the oral reply of 1 February 2021.",
        confidence="provisional",
        caveats="The reply says heavy rain hampered patching, that the LTA tripled its road repair manpower that "
                "month and that safety-critical potholes were prioritised."))

    # ---- Written reply, 4 February 2025 ----------------------------------------------------------------
    wr = led.arc("mot-pq-inspection-frequency")
    wr.require(r"4 February 2025", "reply date")
    wr.require(r"Reply by Minister for Transport Chee Hong Tat", "speaker")
    pub, insp = wr.groups(r"Last year, these public feedback channels enabled LTA to detect around (\d+)% of "
                          r"potholes\. The remaining (\d+)% were detected via LTA's inspections\.", "detection split")
    claims.append(led.base(
        "mot-pq-inspection-frequency", id="sg-potholes-detected-by-inspection-2024",
        statement=f"In 2024, {insp} per cent of the potholes the Land Transport Authority detected were found by "
                  f"its own inspections and around {pub} per cent through public feedback channels, the Minister "
                  "for Transport told Parliament.",
        value=int(insp), unit="per cent found by LTA inspections", period=2024, kind="program_output",
        method="Read from paragraph 1 of the written reply of 4 February 2025, where \"last year\" is 2024.",
        confidence="provisional",
        caveats=DETECTED + " The year is read from the reply's date, since the reply says \"last year\"."))

    fall = int(wr.get(r"the total number of potholes detected each year has dropped by almost (\d+)% from 2021 to "
                      r"2024\.", "fall 2021 to 2024"))
    claims.append(led.base(
        "mot-pq-inspection-frequency", id="sg-potholes-detected-fall-2021-2024",
        statement=f"The number of potholes the Land Transport Authority detected each year fell by almost {fall} "
                  "per cent from 2021 to 2024, the Minister for Transport told Parliament.",
        value=fall, unit="per cent fall in potholes detected a year", period="2021 to 2024",
        kind="program_output",
        method="Read from paragraph 3 of the written reply of 4 February 2025.",
        confidence="provisional",
        caveats=DETECTED + " The yearly totals behind the percentage are not published. 2021 began with the "
                "record wet January, so the base year was high; the reply credits preventive resurfacing."))

    # ---- Written reply, 6 August 2018 (cross-check only) -----------------------------------------------
    old = led.arc("mot-pq-reviewing-quality")
    old.require(r"6 August 2018", "reply date")
    old.require(r"once a week for expressways to once every two weeks for major roads to once every eight weeks "
                r"for minor roads", "2018 intervals")
    old.require(r"Defects such as potholes are typically repaired within 24 hours upon discovery", "2018 repair")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

#!/usr/bin/env python3
"""Extract behavior for Nashville: derive claims from archived copies in sources/.

Metro Nashville and Davidson County is a consolidated city and county government, so the figures below
cover the county's Metro roads unless a source says otherwise.

Four Metro pages carry numbers. The Nashville Department of Transportation and Multimodal Infrastructure
(NDOT) road paving page gives the centerline miles it maintains, describes its Overall Condition Index
(OCI), says one-half of the network is re-evaluated each year, and says a milled street should not stay
milled for more than 14 days in most cases. The Mayor's Office release of October 4, 2024 gives hubNashville
request totals since 2017, pothole requests among them. The Department of Emergency Communications release
of October 3, 2025 gives a later total of all requests. NDOT's release of March 5, 2025 gives potholes
repaired since January 1 of that year, the number of repair crews, and the mayor's statements on a usual
48-hour fill and on potholes filled the year before.

One news report (NewsChannel 5, August 19, 2024) gives potholes filled in 2024 through mid-August and
repeats the 48-hour statement. It is journalism quoting the mayor, so it stays provisional and is used as a
cross-check where it overlaps the Metro releases.

Not written: the NashView page describes a map viewer with no figures; the WPLN article of January 14, 2019
gives all-request volumes and says pothole reports were "almost as many" as traffic light reports without a
number. No OCI value, no spending figure and no measured repair time was archived.

Run with: python3 -I scripts/extract_nashville.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "nashville"
PAVING = "nash-road-paving"
HUB7 = "nash-hub-7-years"
HUB8 = "nash-hub-8-years"
NDOT = "nash-ndot-potholes"
NC5 = "nash-nc5-25000-potholes"
HALF = {"one-half": 50, "one-third": 33, "one-quarter": 25}
MAYOR = "A statement by the mayor quoted in an NDOT release, not a figure from a published dataset or report."


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- NDOT road paving page: network, condition index method, survey cycle, milling ----
    pav = led.arc(PAVING)
    pav.require(r"Last updated: June 23, 2026", "page date")
    miles = num(pav.get(r"maintains ([\d,]+) centerline miles of roadway within Metro Nashville and Davidson County",
                        "centerline miles"))
    claims.append(led.base(
        PAVING, id="nash-ndot-centerline-miles",
        statement=f"The Nashville Department of Transportation and Multimodal Infrastructure maintains {miles:,} "
                  "centerline miles of roadway within Metro Nashville and Davidson County, according to its road "
                  "paving page.",
        value=miles, unit="centerline miles of roadway", period="stated on a page last updated June 23, 2026",
        kind="policy",
        method=f"Read from the road paving page: 'NDOT maintains {miles:,} centerline miles of roadway within Metro "
               "Nashville and Davidson County.'",
        confidence="provisional",
        caveats="The size of the network NDOT maintains, not a measure of its condition. Centerline miles count each "
                "road once whatever its number of lanes; state routes and interstates maintained by TDOT are not "
                "described here."))

    pav.require(r"Pavement Management System to generate an Overall Condition Index \(OCI\) for every section of road "
                r"in Davidson County", "OCI")
    pav.require(r"Roughness, rutting, and distress \(cracking\) are collected on all Metro streets", "OCI inputs")
    share_word = pav.get(r"In order to maintain quality data on Metro roads, (one-\w+) of the roadway network is "
                         r"re-evaluated each year", "re-evaluation share")
    if share_word not in HALF:
        raise ExtractError(f"re-evaluation share not understood: {share_word!r}")
    share = HALF[share_word]
    claims.append(led.base(
        PAVING, id="nash-oci-network-reevaluated-yearly",
        statement=f"NDOT says it re-evaluates one-half, or {share} percent, of Metro's roadway network each year for its "
                  "pavement management system, which generates an Overall Condition Index (OCI) for every section of "
                  "road in Davidson County from roughness, rutting and cracking.",
        value=share, unit="percent of the roadway network re-evaluated each year",
        period="stated on a page last updated June 23, 2026", kind="policy",
        method=f"Read from the road paving page's questions: '{share_word} of the roadway network is re-evaluated each "
               f"year to keep our data current'; {share_word} is written here as {share} percent. The same page says "
               "roughness, rutting and distress are collected on all Metro streets and used to generate the OCI.",
        confidence="provisional",
        caveats="Describes how condition is surveyed, not what the survey found: the page gives no OCI value, scale, "
                "distribution or survey year. It refers to Chapter 3 of a Long Range Strategic Plan for detail; that "
                "plan was not archived."))

    days = int(pav.get(r"In most cases, the surface should not remain milled for more than (\d+) days", "milling"))
    claims.append(led.base(
        PAVING, id="nash-milled-street-max-days",
        statement=f"NDOT says that in most cases a street it has milled for resurfacing should not remain milled for "
                  f"more than {days} days before it is paved.",
        value=days, unit="days (longest a milled street should usually wait for paving)",
        period="stated on a page last updated June 23, 2026", kind="policy",
        method=f"Read from the road paving page: 'In most cases, the surface should not remain milled for more than "
               f"{days} days.'",
        confidence="provisional",
        caveats="A stated expectation with an 'in most cases' qualifier, not a measured result. It concerns resurfacing, "
                "not pothole repair."))

    # ---- hubNashville releases: requests received ----
    h7 = led.arc(HUB7)
    h7.require(r"October 4, 2024", "release date")
    h7.require(r"hubNashville launched on October 5, 2017", "launch date")
    total7 = num(h7.get(r"In total, people have submitted more than ([\d.]+) million requests since 2017", "total"))
    total7 = int(round(total7 * 1_000_000))
    pothole = num(h7.get(r"Seven Years of hubNashville by the numbers .*? ([\d,]+) pothole requests", "pothole requests"))
    if not pothole < total7:
        raise ExtractError("pothole requests exceed all requests")
    seven = "from the launch of hubNashville on October 5, 2017 to the release of October 4, 2024"
    claims.append(led.base(
        HUB7, id="nash-hub-pothole-requests-2017-2024",
        statement=f"hubNashville received {pothole:,} pothole requests in its first seven years, from its launch in "
                  "October 2017 to October 2024, according to a Mayor's Office release.",
        value=pothole, unit="pothole requests", period=seven, kind="reported_demand",
        method=f"Read from the release's list 'Seven Years of hubNashville by the numbers': '{pothole:,} pothole "
               "requests'. The same release puts all requests since 2017 at more than 1.6 million.",
        confidence="provisional",
        caveats="Counts requests residents submitted, not potholes and not road condition; it depends on how readily "
                "people use hubNashville. The release does not say whether duplicates are removed or how a request is "
                "classed as a pothole request. A cumulative count over seven years, not a yearly figure."))
    claims.append(led.base(
        HUB7, id="nash-hub-all-requests-2017-2024",
        statement=f"People submitted more than {total7:,} hubNashville requests of all types from 2017 to October 2024 "
                  "(more than 1.6 million), according to a Mayor's Office release.",
        value=total7, unit="requests of all types (lower bound)", period=seven, kind="reported_demand",
        method="Read from 'In total, people have submitted more than 1.6 million requests since 2017.'; 1.6 million "
               f"is written here as {total7:,}.",
        confidence="provisional",
        caveats="A rounded lower bound for requests of every type, not pothole requests alone and not a measure of "
                "any service's condition."))

    h8 = led.arc(HUB8)
    h8.require(r"October 3, 2025", "release date")
    total8 = num(h8.get(r"([\d,]+)\+ requests received since hub implementation", "eight-year total"))
    h8.require(r"processed nearly 2 million requests", "eight-year total in words")
    if not total7 < total8 < 2_000_000:
        raise ExtractError(f"eight-year total {total8} does not sit between the seven-year total and 2 million")
    claims.append(led.base(
        HUB8, id="nash-hub-all-requests-2017-2025",
        statement=f"hubNashville received more than {total8:,} requests of all types from its launch in 2017 to "
                  "October 2025, according to a Department of Emergency Communications release.",
        value=total8, unit="requests of all types (lower bound)",
        period="from the launch of hubNashville in 2017 to the release of October 3, 2025", kind="reported_demand",
        method=f"Read from the release's list 'hubNashville by the Numbers': '{total8:,}+ requests received since hub "
               "implementation'. The release's text says nearly 2 million, and the figure is above the more than 1.6 "
               "million given a year earlier.",
        confidence="provisional",
        caveats="Requests of every type; the release gives no pothole count. A lower bound, rounded to the thousand."))

    # ---- NDOT pothole release, March 5, 2025, cross-checked with NewsChannel 5 where they overlap ----
    nd = led.arc(NDOT)
    nd.require(r"March 5, 2025", "release date")
    nc5 = led.arc(NC5)
    pub = re.search(rb'"datePublished":"(\d{4}-\d\d-\d\d)', nc5.path.read_bytes())
    if not pub or pub.group(1) != b"2024-08-19":
        raise ExtractError("NewsChannel 5 publication date not found or changed")

    crews, perweek = (int(x) for x in nd.groups(r"(\d+) repair crews are working at least (\d+) days per week",
                                                "repair crews"))
    nc5.require(r"Funding comes from the city's capital spending plan to make sure at least four crews are out filling "
                r"potholes all the time", "crews in the 2024 report")
    if crews != 4:
        raise ExtractError(f"NDOT crews ({crews}) differ from the four in the 2024 report")
    claims.append(led.base(
        NDOT, id="nash-pothole-repair-crews-2025",
        statement=f"NDOT had {crews} pothole repair crews working at least {perweek} days a week in early 2025, "
                  "according to its release of March 5, 2025.",
        value=crews, unit="pothole repair crews", period="early 2025 (release of March 5, 2025)", kind="policy",
        method=f"Read from the release: 'NDOT inspectors are out identifying potholes and {crews} repair crews are working "
               f"at least {perweek} days per week.' A NewsChannel 5 report of August 19, 2024 says the city's capital "
               "spending plan funds at least four crews filling potholes at all times.",
        confidence="provisional",
        caveats="Staffing at one moment, not a count of work done. The capital funding behind the crews is from a news "
                "report, not a budget document."))

    ytd = num(nd.get(r"Since January 1 of this year, crews have repaired over ([\d,]+) potholes", "repaired since January"))
    claims.append(led.base(
        NDOT, id="nash-potholes-repaired-2025-to-march",
        statement=f"NDOT crews repaired over {ytd:,} potholes from January 1 to early March 2025, according to NDOT's "
                  "release of March 5, 2025.",
        value=ytd, unit="potholes repaired (lower bound)", period="January 1 to March 5, 2025", kind="program_output",
        method=f"Read from the release: 'Since January 1 of this year, crews have repaired over {ytd:,} potholes.'",
        confidence="provisional",
        caveats="A count of crew work, not of requests or road condition. The release links the rise in potholes to "
                "fluctuating temperatures, heavy rain and winter storms, so a winter count is not a yearly rate."))

    q = nd.match(r'"When a Nashvillian reports a pothole via hubNashville, our crews have usually filled that within (\d+) '
                 r'hours and found another to patch along the way,?" said Nashville Mayor Freddie O\'Connell\. "I\'m proud '
                 r'that when you report a pothole, we are on it\. We deserve safe streets, and that\'s why last year, we '
                 r'filled more than ([\d,]+) potholes\."', "mayor's statement")
    hours, last_year = int(q.group(1)), num(q.group(2))
    hours_nc5 = int(nc5.get(r"The mayor said most of the requests are filled within (\d+) hours", "48 hours in 2024"))
    if hours_nc5 != hours:
        raise ExtractError(f"hours differ: {hours} and {hours_nc5}")
    aug = num(nc5.get(r"Since January, Mayor Freddie O'Connell said more than ([\d,]+) potholes have been filled on Metro "
                      r"roads", "filled since January 2024"))
    nc5.require(r"NDOT crews fill " + f"{aug:,}" + r" potholes since January", "headline")
    if not aug < last_year:
        raise ExtractError(f"filled by August 2024 ({aug}) is not below the 2024 total ({last_year})")
    claims.append(led.base(
        NDOT, id="nash-pothole-fill-time-usual",
        statement=f"Nashville's mayor said in March 2025 that when a resident reports a pothole through hubNashville, "
                  f"crews have usually filled it within {hours} hours.",
        value=hours, unit="hours (usual time to fill a reported pothole, as stated by the mayor)",
        period="stated March 5, 2025", kind="response_time",
        method=f"Read from the mayor's statement quoted in NDOT's release of March 5, 2025 ('usually filled that within "
               f"{hours} hours'). A NewsChannel 5 report of August 19, 2024 also says the mayor said most requests are "
               f"filled within {hours_nc5} hours.",
        confidence="provisional",
        caveats=MAYOR + " No measured distribution of repair times, share met or counting rule was archived."))
    claims.append(led.base(
        NDOT, id="nash-potholes-filled-2024",
        statement=f"Nashville's mayor said Metro crews filled more than {last_year:,} potholes in 2024, in a statement "
                  "quoted in NDOT's release of March 5, 2025.",
        value=last_year, unit="potholes filled (lower bound)", period=2024, kind="program_output",
        method=f"Read from the mayor's statement in the release: 'last year, we filled more than {last_year:,} potholes', "
               "the release being dated March 5, 2025. NewsChannel 5 reported more than "
               f"{aug:,} filled from January to mid-August 2024, which is consistent with it.",
        confidence="provisional",
        caveats=MAYOR + " A count of crew work, not of requests or road condition."))
    claims.append(led.base(
        NC5, id="nash-potholes-filled-2024-to-august",
        statement=f"NewsChannel 5 reported on August 19, 2024 that more than {aug:,} potholes had been filled on Metro "
                  "roads since January 2024, citing the mayor.",
        value=aug, unit="potholes filled (lower bound)", period="January to mid-August 2024", kind="program_output",
        method=f"Read from the report: 'Since January, Mayor Freddie O'Connell said more than {aug:,} potholes have been "
               "filled on Metro roads.' The publication date is the page's datePublished field.",
        confidence="provisional",
        caveats="Journalism reporting the mayor's figure, not a city publication. A count of crew work, not of "
                "requests or road condition."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

#!/usr/bin/env python3
"""Extract behavior for Tucson: derive claims from archived copies in sources/.

Seven archived records carry numbers.
- The Department of Transportation and Mobility's April 2024 Proposition 411 update (slides hosted by WTS
  International) gives the share of neighborhood streets in very poor condition on the Overall Condition Index,
  the projected Proposition 411 collections and their split (which sum), annual budgets for neighborhood and
  collector streets, taxes collected to March 2024 and neighborhood projects completed.
- The department's August 2017 Better Streets presentation defines the Overall Condition Index and gives the
  estimated need for local streets; the Bond Oversight Commission's July 2018 annual report gives the same need,
  a larger estimate for all streets, the 2012 road bond's size and lane miles improved by July 2018.
- The Independent Oversight and Accountability Commission's 2025 annual report (city document 42049) gives
  Proposition 411 lane miles repaved and the share of residential streets resurfaced.
- The department's January 2024 State of the Streets slides (hosted by WTS International) give square yards
  resurfaced in 2023.
- The University of Arizona MAP Dashboard reports federal roughness data for principal arterials in the Tucson
  urban area in 2015; secondhand and urban-area wide.
- A March 2024 KOLD News report quotes the department on potholes filled per day; press, last resort.

Not written: the Street Maintenance and Report a Concern pages list concerns and reporting routes (311, the
Tucson 311 app, the web portal) with no figures or targets; the FY 2026 budget book page is a landing page with
no figures; the 2016 Bond Oversight Commission report repeats bond figures and adds package costs, kept for
prose. The commission's 2025 report lists "Prop 411 Impact on Pothole Claims" as a presentation topic but gives
no figure, and its condition snapshot and financial pages are images without text.

Run with: python3 -I scripts/extract_tucson.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num, run  # noqa: E402

SLUG = "tucson"
U411 = "tuc-prop-411-update-2024"
BS17 = "tuc-better-streets-2017"
BOC18 = "tuc-boc-annual-2018"
IOAC = "tuc-bcc-42049"
SOS = "tuc-state-of-streets-2024"
MAPAZ = "tuc-mapaz-road-conditions"
KOLD = "tuc-kold-pothole-patrol-2024"

HOSTED = ("The slides are the department's own (its name and director appear on them) but the archived copy is "
          "hosted by WTS International, a professional association, not on the city's site.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Better Streets 2017: OCI definition and local need ----
    bs = led.arc(BS17)
    bs.require(r"OCI is a numerical index, ranging from 0 for a failed pavement to 100 for a pavement in excellent "
               r"condition\. Calculation of OCI is based on the results of a visual condition survey", "OCI definition")
    need17 = num(bs.get(r"Tucson Delivers [–-] Local Streets \$(\d+) Million \(Estimated Need\)", "local need 2017"))

    # ---- Prop 411 update, April 2024 ----
    u = led.arc(U411)
    u.require(r"Proposition 411 Update April 11, 2024", "date")
    vp, lo, hi = (num(x) for x in u.groups(
        r"(\d+)% of the City's neighborhood streets are in a very poor condition, with OCI's between (\d+)-(\d+)",
        "very poor share"))
    claims.append(led.base(
        U411, id="tuc-neighborhood-very-poor-share-2024",
        statement=f"The Department of Transportation and Mobility's April 2024 Proposition 411 update says {vp} percent "
                  f"of Tucson's neighborhood streets are in very poor condition, with Overall Condition Index scores "
                  f"between {lo} and {hi}.",
        value=vp, unit="percent of neighborhood streets", period="stated April 2024", kind="measured_condition",
        condition_index=dict(
            name="Overall Condition Index (OCI)",
            scale="0 for a failed pavement to 100 for a pavement in excellent condition (the department's 2017 "
                  f"presentation); this slide calls {lo}-{hi} very poor",
            survey_year="not stated (slide dated April 2024)", network_share_surveyed=NOT_STATED,
            survey_method="visual condition survey (the department's 2017 presentation)"),
        method="Read from the 'Current Pavement Conditions' slide. The index's scale and survey basis are read from "
               "the department's August 2017 Better Streets presentation, which defines it.",
        confidence="provisional",
        caveats=HOSTED + " The slide does not say whether the share is by streets, lane miles or area, nor when the "
                         "streets were rated. Arterial and collector streets are not covered."))
    tot, bs_m, ss_m = (num(x) for x in u.groups(
        r"Projected Tax Collection: \$(\d+) million Breakdown: 80%, or \$(\d+) million \| Better Streets and 20%, "
        r"or \$(\d+) million \| Safe Streets", "411 projection"))
    if bs_m + ss_m != tot:
        raise ExtractError(f"411 split {bs_m}+{ss_m} != {tot}")
    claims.append(led.base(
        U411, id="tuc-prop411-better-streets-projected",
        statement=f"Proposition 411, a half-cent sales tax for ten years approved in May 2022, is projected to collect "
                  f"${tot} million, of which ${bs_m} million is for Better Streets (street repair) and the rest for "
                  "safety projects, according to the department's April 2024 update.",
        value=bs_m, unit="million USD (projected over ten years)", period="2022-2032 (projected)", kind="spending",
        method=f"Read from the Proposition 411 summary slide; the Better Streets (${bs_m} million) and Safe Streets "
               f"(${ss_m} million) shares sum to the ${tot} million total.",
        confidence="provisional",
        caveats=HOSTED + " A projection of tax revenue, not spending to date."))
    nb, col = (num(x) for x in u.groups(r"\$(\d+)M per year Collector Streets on Major Streets & Routes Plan "
                                        r"\$(\d+)M per year Neighborhood Streets Projects", "annual budgets"))
    claims.append(led.base(
        U411, id="tuc-prop411-neighborhood-annual-budget",
        statement=f"The April 2024 Proposition 411 update gives a budget of ${col} million a year for neighborhood "
                  f"street projects and ${nb} million a year for collector streets.",
        value=col, unit="million USD per year", period="Proposition 411, stated April 2024", kind="spending",
        method="Read from the 'Neighborhood Streets Funding' slide, which lists the two annual budgets.",
        confidence="provisional",
        caveats=HOSTED + " A planned annual budget, not spending."))
    coll = num(u.get(r"Projected Tax Collection: \$590 million Actual Taxes Collected: \$([\d,]+) \[3/6/2024\]",
                     "collected"))
    claims.append(led.base(
        U411, id="tuc-prop411-collected-march-2024",
        statement=f"By March 6, 2024, Proposition 411 had collected ${coll:,} in taxes for Better Streets, according to "
                  "the department's April 2024 update.",
        value=coll, unit="USD", period="through 2024-03-06", kind="spending",
        method="Read from the Better Streets slide ('Actual Taxes Collected', dated 3/6/2024).",
        confidence="provisional",
        caveats=HOSTED + " Revenue collected, not money spent; the same slide gives projects under contract "
                         "separately."))
    done, cl = (num(x) for x in u.groups(r"(\d+) Neighborhood Projects Completed \((\d+) centerline miles\)",
                                         "neighborhoods completed"))
    claims.append(led.base(
        U411, id="tuc-prop411-neighborhoods-completed-2024",
        statement=f"By April 2024, {done} Proposition 411 neighborhood projects covering {cl} centerline miles had been "
                  "completed, according to the department's update.",
        value=done, unit="neighborhood projects completed", period="through April 2024", kind="program_output",
        method="Read from the 'Current Status' slide of the Better Streets section.",
        confidence="provisional", caveats=HOSTED))

    # ---- Bond Oversight Commission 2018 ----
    b = led.arc(BOC18)
    b.require(r"ANNUAL REPORT BOND OVERSIGHT COMMISSION", "title")
    bond = num(b.get(r"the City of Tucson would expend \$(\d+) million over five consecutive years", "bond size"))
    art_m, loc_m = (num(x) for x in b.groups(r"approved spending \$(\d+) million on a package of specified arterial "
                                             r"roadways to be improved and \$(\d+) million on residential streets",
                                             "bond split"))
    if art_m + loc_m != bond:
        raise ExtractError(f"bond split {art_m}+{loc_m} != {bond}")
    claims.append(led.base(
        BOC18, id="tuc-prop409-road-bond",
        statement=f"Proposition 409, approved by voters in 2012, promised ${bond} million of road repair over five years: "
                  f"${art_m} million for specified arterial roads and ${loc_m} million for residential streets, according "
                  "to the Bond Oversight Commission's July 2018 report.",
        value=bond, unit="million USD", period="2013-2018 (five years from the 2012 vote)", kind="spending",
        method="Read from the report's executive summary; the arterial and residential amounts sum to the total.",
        confidence="provisional",
        caveats="An authorised programme, not audited spending. The department's 2017 presentation splits the same "
                "bond as $82 million for major and $18 million for local streets; the two sources do not agree on "
                "the split."))
    art_lm, loc_lm = (num(x) for x in b.groups(
        r"As of July 2018, the Road Recovery Program has improved ([\d.]+) lane miles of arterial roadway "
        r"\([\d.]+ centerline miles\) and ([\d.]+) lane miles of local streets", "lane miles improved"))
    for cls, v in (("arterial", art_lm), ("local", loc_lm)):
        claims.append(led.base(
            BOC18, id=f"tuc-road-recovery-{cls}-lane-miles-2018",
            statement=f"As of July 2018, the bond-funded Road Recovery Program had improved {v} lane miles of "
                      f"{'arterial roadway' if cls == 'arterial' else 'local streets'}, according to the Bond Oversight "
                      "Commission's annual report.",
            value=v, unit="lane miles improved", period="2013 to July 2018", kind="program_output",
            method="Read from the report's executive summary.",
            confidence="provisional",
            caveats="Improvements range from preservation seals to reconstruction; the figure does not separate them."))
    need18 = num(b.get(r"a small part of the estimated \$(\d+) million in improvements that are needed to bring local "
                       r"Tucson streets up to standards", "local need 2018"))
    if need18 != need17:
        raise ExtractError(f"local need differs: 2017 {need17}, 2018 {need18}")
    claims.append(led.base(
        BOC18, id="tuc-local-streets-need",
        statement=f"The department estimated that ${need18} million of improvements were needed to bring Tucson's local "
                  "streets up to standard, as recorded in the Bond Oversight Commission's July 2018 report.",
        value=need18, unit="million USD", period="estimate cited 2017-2018", kind="backlog",
        method="Read from the commission's meeting highlights; the department's August 2017 presentation gives the "
               "same estimated need for local streets.",
        confidence="provisional",
        caveats="Recorded as a remark in meeting highlights; neither source shows how it was computed or in which "
                "year's dollars."))
    all_need = num(b.get(r"more than \$(\d+) million cost estimate for fix-? ?ing all of Tucson's streets", "all need"))
    b.require(r"estimated cost to bring all Tucson streets to very good condition", "all need meaning")
    claims.append(led.base(
        BOC18, id="tuc-all-streets-need",
        statement=f"A department official told the Bond Oversight Commission that more than ${all_need} million was the "
                  "estimated cost to bring all Tucson streets to very good condition, as recorded in its July 2018 "
                  "report.",
        value=all_need, unit="million USD (more than)", period="estimate cited 2017-2018", kind="backlog",
        method="Read from the commission's meeting highlights.",
        confidence="provisional",
        caveats="A lower bound recorded as a remark in meeting highlights, with no method or dollar year."))

    # ---- IOAC 2025 annual report ----
    io = led.arc(IOAC)
    io.require(r"INDEPENDENT OVERSIGHT AND ACCOUNTABILITY COMMISSION", "title")
    g = io.groups(r"PROJECT STATUS (\d+) lane miles ([\d.]+)% of residential streets under contract of residential "
                  r"streets resurfaced ([\d.]+) lane miles (\d+) lane miles of collector street resurfaced of road "
                  r"repaved", "project status")
    uc, share, coll_lm, repaved = num(g[0]), num(g[1]), num(g[2]), num(g[3])
    io_cav = ("From the commission's 2025 annual report (city document 42049); the page gives no as-of date, and "
              "the report covers meetings through December 2025. The page's two-column layout pairs each figure "
              "with its label.")
    claims.append(led.base(
        IOAC, id="tuc-prop411-lane-miles-repaved-2025",
        statement=f"Proposition 411 had repaved {repaved} lane miles of road, according to the Independent Oversight and "
                  "Accountability Commission's 2025 annual report.",
        value=repaved, unit="lane miles repaved", period="2023 to the 2025 report", kind="program_output",
        method="Read from the 'Prop 411 Project Status' page.",
        confidence="provisional", caveats=io_cav))
    claims.append(led.base(
        IOAC, id="tuc-prop411-residential-share-resurfaced-2025",
        statement=f"The Independent Oversight and Accountability Commission's 2025 annual report says {share} percent of "
                  f"Tucson's residential streets had been resurfaced under Proposition 411, with {uc} more lane miles "
                  "under contract.",
        value=share, unit="percent of residential streets resurfaced", period="2023 to the 2025 report",
        kind="program_output",
        method="Read from the 'Prop 411 Project Status' page.",
        confidence="provisional",
        caveats=io_cav + " The page does not say whether the share is by lane miles or by area."))
    claims.append(led.base(
        IOAC, id="tuc-prop411-collector-lane-miles-2025",
        statement=f"Proposition 411 had resurfaced {coll_lm} lane miles of collector streets, according to the "
                  "Independent Oversight and Accountability Commission's 2025 annual report.",
        value=coll_lm, unit="lane miles resurfaced", period="2023 to the 2025 report", kind="program_output",
        method="Read from the 'Prop 411 Project Status' page.",
        confidence="provisional", caveats=io_cav))

    # ---- State of the Streets, January 2024 ----
    so = led.arc(SOS)
    so.require(r"WTS State of the Streets [–-] January 18, 2024", "date")
    sy, nh = (num(x) for x in so.groups(r"2023 COMPLETED PROJECTS Over ([\d,]+) square yards of roads resurfaced in "
                                        r"(\d+) neighborhoods", "2023 resurfacing"))
    claims.append(led.base(
        SOS, id="tuc-prop411-square-yards-2023",
        statement=f"In 2023 Proposition 411 projects resurfaced over {sy:,} square yards of roads in {nh} neighborhoods, "
                  "according to the department's January 2024 State of the Streets presentation.",
        value=sy, unit="square yards resurfaced (more than)", period=2023, kind="program_output",
        method="Read from the '2023 Completed Projects' slide.",
        confidence="provisional", caveats=HOSTED + " A lower bound ('over')."))

    # ---- MAP Dashboard ----
    ma = led.arc(MAPAZ)
    ma.require(r"Federal Highway Administration \(FHWA\) data on pavement roughness by state and urban area are "
               r"reported as the International Roughness Index \(IRI\)", "IRI source")
    poor = num(ma.get(r"([\d.]+)% of other principal arterials in the Tucson urban area rated in poor condition in 2015",
                      "poor share"))
    good = num(ma.get(r"In 2015, ([\d.]+)% of other principal arterial roadways in the Tucson urban area had a good "
                      r"rating", "good share"))
    ma.require(r"An IRI score of less than 95 is considered good, while roads with ratings 170 or more are considered "
               r"poor", "IRI bands")
    iri = dict(name="International Roughness Index (IRI), from Federal Highway Administration data",
               scale="inches per mile, lower is smoother; under 95 good, 170 or more poor",
               survey_year=2015, network_share_surveyed=NOT_STATED,
               survey_method="sensor in a standard vehicle's wheelbase measuring accumulated suspension motion")
    secondhand = ("A university indicator page restating federal highway data for the Tucson urban area, which is "
                  "wider than the city and not limited to city-maintained streets. Roughness is a different measure "
                  "from the city's Overall Condition Index and is not converted to it.")
    claims.append(led.base(
        MAPAZ, id="tuc-mapaz-principal-arterial-poor-2015",
        statement=f"The University of Arizona MAP Dashboard reports that {poor} percent of other principal arterials in "
                  "the Tucson urban area rated poor on the International Roughness Index in 2015.",
        value=poor, unit="percent of other principal arterials", period=2015, kind="measured_condition",
        condition_index=iri, method="Read from the dashboard's paragraph on pavement quality by road type.",
        confidence="provisional", caveats=secondhand))
    claims.append(led.base(
        MAPAZ, id="tuc-mapaz-principal-arterial-good-2015",
        statement=f"The University of Arizona MAP Dashboard reports that {good} percent of other principal arterial "
                  "roadways in the Tucson urban area had a good rating on the International Roughness Index in 2015.",
        value=good, unit="percent of other principal arterials", period=2015, kind="measured_condition",
        condition_index=dict(iri), method="Read from the dashboard's lead paragraph.",
        confidence="provisional", caveats=secondhand))

    # ---- KOLD, March 2024 ----
    k = led.arc(KOLD)
    k.require(r"Published : Mar\. 14, 2024", "date")
    crews, perday = k.groups(r"(\w+) street maintenance crews are filling an average of (\d+) potholes "
                             r"per day, five days a week", "per day")
    perday = num(perday)
    claims.append(led.base(
        KOLD, id="tuc-potholes-filled-per-day-2024",
        statement=f"In March 2024, KOLD News reported that the city's street maintenance crews were filling an average "
                  f"of {perday} potholes per day, five days a week, after a wet winter.",
        value=perday, unit="potholes filled per day (average)", period="March 2024", kind="program_output",
        method="Read from the body of the report, which attributes the work to five street maintenance crews.",
        confidence="provisional",
        caveats="A press report, last resort. The headline speaks of 400 reports daily while the body gives 400 "
                "potholes filled per day and quotes the department as receiving hundreds of requests daily; the "
                "figure here is the body's. Not a city publication."))
    if str(crews).lower() != "five":
        raise ExtractError(f"crew count word changed: {crews}")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

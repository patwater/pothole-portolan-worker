#!/usr/bin/env python3
"""Extract behavior for Sacramento: derive claims from archived copies in sources/.

Sacramento's figures come from three archived documents:
- The 2025 Pavement Condition Report (Public Works, July 2025): the network PCI and how the network is
  surveyed, PCI by functional class, by council district and in disadvantaged areas, the share of the
  network by condition band, the unfunded backlog, the ten-year funding scenarios, the lane miles
  treated and the average number of potholes filled a year.
- The 2022 Pavement Condition Report (August 2022): the same measures two to three years earlier,
  and its statement of the network PCI in the 2020 report, which was not archived.
- The city's news site, Sacramento City Express (May 8, 2026): potholes repaired in a 49-day blitz,
  with district totals that add to the citywide figure.

Cross-checks: the 2025 report's statement that the 2022 report gave a network PCI of 59 against the
2022 report itself; the 2025 backlog's stated growth over two years against the 2022 backlog; the 2022
backlog against the sum of the council district backlogs printed on its maps; condition bands that add
to 100; ten-year scenario totals against their residential and arterial parts; the blitz total against
its district totals.

Not written: the street maintenance, 311 and 311 incident map pages give no figures on potholes (they
are cited in prose); the address listed for the 2020 report returned the Maintenance Services page,
not the report. The report's projected PCI for 2034 is a model output, not a survey, and is left out.

Run with: python3 -I scripts/extract_sacramento.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "sacramento"
R25 = "sac-pcr-2025"
R22 = "sac-pavement-update-2022"
NEWS = "sac-cityexpress-7700"
R25_DOC = "the City of Sacramento Public Works Department's Pavement Condition Report, 2025 Update (July 2025)"
R22_DOC = "the City of Sacramento Public Works Department's Pavement Condition Report, 2022 Update (August 2022)"
NEWS_DOC = "the City of Sacramento's news site, Sacramento City Express (May 8, 2026)"
USD_M = "million USD"
SCALE = ("0 to 100, where 100 is a newly resurfaced street; 70-100 Excellent/Good, 50-69 Fair, 25-49 Poor, "
         "0-24 Very Poor")
SHARE = "not stated"
CYCLE = (" Arterials and collectors are inspected every two years and about one-fourth of residential streets each "
         "year, so the network figure combines segments inspected in different years; the share surveyed in any one "
         "year is not stated.")
METHOD = {
    2025: "Visual distress surveys under ASTM D6433, run in the city's pavement management program; the report "
          "says no inspection was performed in 2023 and that year's figure was projected in StreetSaver.",
    2022: "Visual distress surveys under ASTM D6433-20, run in the city's pavement management program.",
}


def pci(year, share=SHARE, method=None):
    return {"name": "Pavement Condition Index (PCI), ASTM D6433", "scale": SCALE, "survey_year": year,
            "network_share_surveyed": share, "survey_method": method or METHOD[year] + CYCLE}


def names_sacramento(arc, what):
    if "sacramento" not in arc.flat.lower():
        raise ExtractError(f"{what} does not name Sacramento")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    def add(src, **kw):
        kw.setdefault("confidence", "provisional")
        claims.append(led.base(src, **kw))

    # ---- 2022 report, read first for the cross-checks -------------------------------------------
    b = led.arc(R22)
    names_sacramento(b, "2022 report")
    b.require(r"PAVEMENT CONDITION REPORT 2022 UPDATE", "2022 title")
    b.require(r"surveyed every year using the ASTM D6433-20 pavement distress protocols", "2022 survey standard")
    b.require(r"The arterials are inspected biennially and approximately one-fourth of the residentials are inspected "
              r"every year", "2022 survey cycle")
    net22 = num(b.get(r"In 2022, Sacramento's streets had a citywide average PCI of (\d+)", "2022 network PCI"))
    if net22 != num(b.get(r"with a network PCI of (\d+)\. Approximately", "2022 conclusions PCI")):
        raise ExtractError("the 2022 report states two network PCIs")
    art22, col22, res22 = (num(x) for x in b.groups(
        r"arterials in Sacramento have a slightly higher PCI \((\d+)\) than collectors \((\d+)\) and residential streets "
        r"\((\d+)\)", "2022 PCI by class"))
    ok22, bad22 = (num(x) for x in b.groups(
        r"Currently, (\d+) percent of the network is in \"Excellent/Good\" or \"Fair\" condition, with the remaining (\d+) "
        r"percent in \"Poor\" to \"Very Poor\"", "2022 condition bands"))
    if ok22 + bad22 != 100:
        raise ExtractError("2022 condition bands do not add to 100")
    blog22 = num(b.get(r"current unfunded backlog is approximately \$(\d+) million, about 32% higher", "2022 backlog"))
    districts22 = [num(x) for x in re.findall(r"Pavement Unfunded Backlog \$([\d.]+)M", b.flat)]
    if len(districts22) != 8 or abs(sum(districts22) - blog22) > 1:
        raise ExtractError(f"2022 district backlogs {districts22} do not add to {blog22}")
    pot22 = num(b.get(r"On average, the City fills ([\d,]+) potholes per year", "2022 potholes filled"))
    good22, gr22, ga22 = (num(x.replace(",", "")) for x in b.groups(
        r"would require \$([\d,]+) million over the next 10 years: \$(\d+) million for residential streets and \$(\d+) "
        r"million for arterials and collectors", "2022 good repair scenario"))
    need22 = float(b.get(r"City needs approximately \$([\d.]+) million annually for pavement maintenance in order to "
                         r"improve the PCI of all streets to an average of 75", "2022 annual need"))
    if gr22 + ga22 != good22 or round(good22 / 10, 1) != need22:
        raise ExtractError("2022 good repair scenario does not add up")
    net20 = num(b.get(r"In the last major Pavement Condition Report \(August 2020\), a network PCI of (\d+) was reported",
                      "2020 PCI as restated in 2022"))

    # ---- 2025 report ----------------------------------------------------------------------------
    a = led.arc(R25)
    names_sacramento(a, "2025 report")
    a.require(r"Pavement Condition Report July 2025", "2025 title")
    a.require(r"surveyed using the ASTM D6433", "2025 survey standard")
    a.require(r"The arterials/collectors are inspected biennially and approximately one-fourth of the residentials are "
              r"inspected every year", "2025 survey cycle")
    a.require(r"No inspection was performed in 2023\. 2023 PCI is projected PCI from StreetSaver", "2023 gap")
    a.require(r"PCI is a scale ranging from 0 to 100, where 100 represents a newly resurfaced street", "scale")
    a.require(r"between 70 and 100 is considered \"Excellent/ Good,\" 50 to 69 is \"Fair,\" 25 to 49 is \"Poor,\" and 0 "
              r"to 24 is \"Very Poor\"", "bands")
    net25 = num(a.get(r"In 2025, Sacramento's streets had a citywide average PCI of (\d+)", "2025 network PCI"))
    if net25 != num(a.get(r"with a network PCI of (\d+)\. Approximately", "2025 conclusions PCI")):
        raise ExtractError("the 2025 report states two network PCIs")
    if net22 != num(a.get(r"In the last major Pavement Condition Report \(August 2022\), a network PCI of (\d+) was "
                          r"reported", "2022 PCI as restated in 2025")):
        raise ExtractError("the 2025 report restates the 2022 PCI differently from the 2022 report")
    add(R25, id="sac-network-pci-2025",
        statement=f"Sacramento's street network had a citywide average Pavement Condition Index of {net25} in 2025, "
                  "in the Fair band, according to the city's 2025 Pavement Condition Report.",
        value=net25, unit="PCI points", period="2025", kind="measured_condition",
        method=f"Read from section 2 of {R25_DOC}; the conclusions give the same network PCI.",
        caveats="A network average over segments inspected in different years on a rolling cycle. The report does not "
                "say how the average is weighted.",
        condition_index=pci(2025))
    add(R22, id="sac-network-pci-2022",
        statement=f"Sacramento's street network had a citywide average Pavement Condition Index of {net22} in 2022, "
                  "according to the city's 2022 Pavement Condition Report.",
        value=net22, unit="PCI points", period="2022", kind="measured_condition",
        method=f"Read from section 2 of {R22_DOC}; its conclusions and the 2025 report's conclusions give the same figure.",
        caveats="A network average over segments inspected in different years on a rolling cycle.",
        condition_index=pci(2022))
    add(R22, id="sac-network-pci-2020",
        statement=f"Sacramento's 2022 Pavement Condition Report says the city's August 2020 report gave a network "
                  f"Pavement Condition Index of {net20}.",
        value=net20, unit="PCI points", period="2020", kind="measured_condition",
        method=f"Read from the conclusions of {R22_DOC}, which restates the 2020 report's figure.",
        caveats="Secondhand: the 2020 report itself was not archived (its listed address returned the Maintenance "
                "Services page), so its survey details are not known from it.",
        condition_index=pci(2020, method="not stated in the restating source"))

    art25, col25, res25 = (num(x) for x in a.groups(
        r"arterials in Sacramento have a slightly higher PCI \((\d+)\) than collectors \((\d+)\) and residential streets "
        r"\((\d+)\)", "2025 PCI by class"))
    res_share = num(a.get(r"significantly more residential streets \(([\d.]+) percent\)", "residential share"))
    for year, src, doc, vals in ((2025, R25, R25_DOC, (art25, col25, res25)), (2022, R22, R22_DOC, (art22, col22, res22))):
        for key, value in zip(("arterial", "collector", "residential"), vals):
            add(src, id=f"sac-pci-{key}-{year}",
                statement=f"Sacramento's {key} streets had an average Pavement Condition Index of {value} in {year}.",
                value=value, unit="PCI points", period=str(year), kind="measured_condition",
                method=f"Read from section 2.1 (pavement condition by functional class) of {doc}.",
                caveats="Classes differ in width, traffic and loading, so class averages describe the network's make-up. "
                        + (f"Residential streets are {res_share} percent of the network in the 2025 report." if year == 2025
                           else "The report reads the gap as recent work going mostly to arterials."),
                condition_index=pci(year))

    ok25, bad25 = (num(x) for x in a.groups(
        r"Currently, approximately (\d+) percent of the network is in \"Excellent/Good\" or \"Fair\" condition, with the "
        r"remaining (\d+) percent in \"Poor\" to \"Very Poor\"", "2025 condition bands"))
    if ok25 + bad25 != 100:
        raise ExtractError("2025 condition bands do not add to 100")
    for year, src, doc, value in ((2025, R25, R25_DOC, bad25), (2022, R22, R22_DOC, bad22)):
        add(src, id=f"sac-share-poor-or-worse-{year}",
            statement=f"About {value} percent of Sacramento's street network was in Poor or Very Poor condition "
                      f"(PCI below 50) in {year}.",
            value=value, unit="percent of the street network", period=str(year), kind="measured_condition",
            method=f"Read from the section on projected pavement condition in {doc}; the rest of the network is in "
                   "Excellent/Good or Fair condition, and the two shares add to 100.",
            caveats="The report does not say whether shares are by length or by area.",
            condition_index=pci(year))

    hi, lo = (num(x) for x in a.groups(r"District 1 has the highest PCI \((\d+)\), and District 6 has the lowest PCI "
                                       r"\((\d+)\)", "district range"))
    for key, value, cd in (("highest", hi, 1), ("lowest", lo, 6)):
        add(R25, id=f"sac-district-pci-{key}-2025",
            statement=f"In 2025 the {key} council district average Pavement Condition Index in Sacramento was {value}, "
                      f"in District {cd}.",
            value=value, unit="PCI points", period="2025", kind="measured_condition",
            method=f"Read from section 2.2 (pavement condition by council district) of {R25_DOC}.",
            caveats="The report says the other districts lie in the high 50s to mid 60s. The district maps in "
                    "Appendix A print their summary boxes in overlapping text layers that do not extract cleanly, so "
                    "the figure is taken from the report's text only.",
            condition_index=pci(2025))

    dis, non = (num(x) for x in a.groups(
        r"approximately onethird of the City's network and have an average PCI of (\d+)\. The remaining two-thirds of the "
        r"network has an average PCI of (\d+)", "disadvantaged areas"))
    for key, label, value in (("disadvantaged", "inside", dis), ("other-areas", "outside", non)):
        add(R25, id=f"sac-pci-{key}-2025",
            statement=f"Streets {label} the areas Sacramento identifies as disadvantaged (CalEnviroScreen 4.0) had an "
                      f"average Pavement Condition Index of {value} in 2025.",
            value=value, unit="PCI points", period="2025", kind="measured_condition",
            method=f"Read from section 2.3 of {R25_DOC}.",
            caveats="Disadvantaged areas are about a third of the network. The report attributes the gap to newer "
                    "streets in recently developed areas and calls it not significant.",
            condition_index=pci(2025))

    target = num(a.get(r"desirable to achieve at least a citywide average PCI of (\d+) because", "PCI goal"))
    add(R25, id="sac-pci-goal",
        statement=f"Sacramento's 2025 Pavement Condition Report calls a citywide average PCI of at least {target} "
                  "desirable, and uses it to define a state of good repair.",
        value=target, unit="PCI points (goal)", period="stated July 2025", kind="policy",
        method=f"Read from section 2 of {R25_DOC}; scenario 3 is built on the same figure.",
        caveats="A planning goal in a staff report, not an adopted council target; no date for reaching it is set.")

    blog25 = float(a.get(r"current unfunded backlog is approximately \$([\d.]+) million, which is about \d+% higher",
                         "2025 backlog"))
    growth = num(a.get(r"\$[\d.]+ million, which is about (\d+)% higher than it was two years ago", "backlog growth"))
    if round((blog25 / blog22 - 1) * 100) != growth:
        raise ExtractError(f"backlog growth {blog22} -> {blog25} is not {growth}%")
    add(R25, id="sac-backlog-2025",
        statement=f"Sacramento's unfunded pavement backlog was about {blog25} million dollars in 2025, about "
                  f"{growth} percent more than in the 2022 report.",
        value=blog25, unit=USD_M, period="2025", kind="backlog",
        method=f"Read from section 6.4 of {R25_DOC}; it is {growth} percent above the 2022 report's figure, as stated.",
        caveats="Modelled in the pavement management system. The report says the rise reflects higher treatment costs "
                "and a 4 percent inflation rate against 3 percent in 2022.")
    add(R22, id="sac-backlog-2022",
        statement=f"Sacramento's unfunded pavement backlog was about {blog22} million dollars in 2022.",
        value=blog22, unit=USD_M, period="2022", kind="backlog",
        method=f"Read from section 6.4 of {R22_DOC}; the eight council district backlogs on its maps add to the same "
               "figure within rounding.",
        caveats="Modelled in the pavement management system; the report says it was about 32 percent higher than two "
                "years earlier.")

    fund, rmra, other, ten = (num(x) for x in (
        a.get(r"projected funding level \(average of \$([\d.]+) million/year\)", "projected funding"),
        *a.groups(r"Assuming \$([\d.]+) million annually in RMRA funding and \$([\d.]+) million from Gas Tax/Trench Cut "
                  r"Fee, the City will receive a total of \$(\d+) million over the next 10 years", "scenario 1 funding")))
    if round(rmra + other, 1) != fund or round(fund * 10) != ten:
        raise ExtractError("scenario 1 funding does not add up")
    add(R25, id="sac-paving-funding-2025",
        statement=f"Sacramento expects about {fund} million dollars a year for pavement repair over the next ten "
                  "years under current funding, mostly from the state's Road Maintenance and Rehabilitation Account.",
        value=fund, unit="million USD per year", period="2025-2034", kind="spending",
        method=f"Read from sections 8.1 and 9 of {R25_DOC}; the state account and the gas tax and trench cut fee parts "
               "add to it, and ten years of it give the stated total.",
        caveats="Projected revenue for pavement repairs, not audited spending; operations and emergency repairs such as "
                "pothole filling are paid from other transportation funds.")
    m_tot, m_res, m_art = (num(x) for x in a.groups(
        r"at least \$(\d+) million will be required over the next 10 years, with \$(\d+) million for residential streets "
        r"and \$(\d+) million for arterials/collectors", "scenario 2"))
    m_yr = float(a.get(r"This equates to \$([\d.]+) million per year", "scenario 2 per year"))
    g_tot, g_res, g_art = (num(x.replace(",", "")) for x in a.groups(
        r"would require \$([\d,]+) million over the next 10 years: \$(\d+) million for residential streets and \$(\d+) "
        r"million for arterials and collectors", "scenario 3"))
    g_yr = float(a.get(r"approximately \$([\d.]+) million annually for pavement maintenance in order to improve the PCI",
                       "scenario 3 per year"))
    if m_res + m_art != m_tot or round(m_tot / 10, 1) != m_yr or g_res + g_art != g_tot or round(g_tot / 10, 1) != g_yr:
        raise ExtractError("scenario totals do not add up")
    add(R25, id="sac-need-hold-pci-2025",
        statement=f"Sacramento estimates it needs about {m_yr} million dollars a year for ten years to hold its network "
                  f"PCI at {net25}.",
        value=m_yr, unit="million USD per year", period="2025-2034", kind="spending",
        method=f"Read from section 8.2 of {R25_DOC}: {m_tot} million over ten years, {m_res} million for residential "
               f"streets and {m_art} million for arterials and collectors.",
        caveats="A modelled need, not spending or a budget; the report says the backlog would still grow under it.")
    add(R25, id="sac-need-good-repair-2025",
        statement=f"Sacramento estimates it needs about {g_yr} million dollars a year for ten years to raise its network "
                  f"PCI to {target}.",
        value=g_yr, unit="million USD per year", period="2025-2034", kind="spending",
        method=f"Read from sections 8.3 and 9 of {R25_DOC}: {g_tot:,} million over ten years, {g_res} million for "
               f"residential streets and {g_art} million for arterials and collectors.",
        caveats="A modelled need, not spending or a budget.")
    add(R22, id="sac-need-good-repair-2022",
        statement=f"Sacramento's 2022 report estimated a need of about {need22} million dollars a year for ten years to "
                  f"raise its network PCI to {target}.",
        value=need22, unit="million USD per year", period="2022-2031", kind="spending",
        method=f"Read from section 8 of {R22_DOC}; {good22} million over ten years, {gr22} million residential and "
               f"{ga22} million arterial and collector.",
        caveats="A modelled need, not spending; costs and inflation assumptions differ from the 2025 report.")
    proj = float(a.get(r"current unfunded backlog \(\$\d+ million\) will triple \(\$([\d.]+) billion\)", "scenario 1 backlog"))
    a.require(r"is predicted to occur by 2034", "scenario 1 horizon")
    add(R25, id="sac-backlog-projected-2034",
        statement=f"Under current funding, Sacramento's 2025 report projects the unfunded pavement backlog to triple to "
                  f"about {proj} billion dollars by 2034.",
        value=proj, unit="billion USD", period="2034 (projected)", kind="backlog",
        method=f"Read from section 8.1 (scenario 1) of {R25_DOC}.",
        caveats="A model projection under the current funding scenario, not a measurement.")

    pot25 = num(a.get(r"On average, the City fills ([\d,]+) potholes per year", "2025 potholes filled"))
    for year, src, doc, value in (("2025", R25, R25_DOC, pot25), ("2022", R22, R22_DOC, pot22)):
        add(src, id=f"sac-potholes-filled-average-{year}",
            statement=f"Sacramento's {year} Pavement Condition Report says the city fills {value:,} potholes a year on "
                      "average.",
            value=value, unit="potholes filled per year (average)", period=f"stated {year}", kind="program_output",
            method=f"Read from section 4 (historical pavement maintenance) of {doc}.",
            caveats="A rounded average stated in the report; it does not give the years averaged or how potholes are "
                    "counted. A count of repairs, not a measure of the pavement.")
    lm = num(a.get(r"Between 2022 and 2024, a total of (\d+) lane miles were treated", "2022-2024 lane miles"))
    add(R25, id="sac-lane-miles-treated-2022-2024",
        statement=f"Sacramento treated a total of {lm} lane miles of streets with maintenance or rehabilitation between "
                  "2022 and 2024.",
        value=lm, unit="lane miles", period="2022-2024", kind="program_output",
        method=f"Read from section 4 of {R25_DOC}.",
        caveats="Lane miles treated measure work done, not the condition of the network; the network has over 3,000 "
                "lane miles.")
    avg_old, total_old = (num(x) for x in a.groups(
        r"Between 2008 and 2010, an average of (\d+) lane-miles of streets were maintained or repaired each year, "
        r"totaling (\d+) lane-miles", "2008-2010 lane miles"))
    if round(total_old / 3) != avg_old:
        raise ExtractError("2008-2010 average does not match its total")
    avg_new = num(a.get(r"treated mileage has dropped to an average of (\d+) lane-miles per year", "post-2011 average"))
    for key, period, value, what in (("2008-2010", "2008-2010", avg_old, "from 2008 to 2010, much of it from one-time "
                                      "federal stimulus funds"),
                                     ("since-2011", "2011 onward, as stated July 2025", avg_new, "since 2011")):
        add(R25, id=f"sac-lane-miles-treated-average-{key}",
            statement=f"Sacramento treated an average of {value} lane miles of streets a year {what}.",
            value=value, unit="lane miles per year (average)", period=period, kind="program_output",
            method=f"Read from section 4 of {R25_DOC}."
                   + (f" Three years at that average give the stated total of {total_old}." if key == "2008-2010" else ""),
            caveats="Lane miles treated measure work done, not the condition of the network."
                    + (" The report does not say which year the average runs to." if key == "since-2011" else ""))
    ada = num(a.get(r"committed at least (\d+) percent of its annual transportation funds for ADA compliance", "ADA share"))
    add(R25, id="sac-ada-funds-share",
        statement=f"Sacramento has committed at least {ada} percent of its annual transportation funds to ADA "
                  "compliance, which paving triggers through curb ramp upgrades.",
        value=ada, unit="percent of annual transportation funds", period="stated July 2025", kind="policy",
        method=f"Read from section 5 of {R25_DOC}.",
        caveats="The report says ramp upgrades can add as much as 37 percent to paving costs.")

    # ---- City Express, May 2026 -----------------------------------------------------------------
    n = led.arc(NEWS)
    names_sacramento(n, "City Express article")
    n.require(r"May 8, 2026", "article date")
    total, days = (num(x) for x in n.groups(r"The City of Sacramento repaired ([\d,]+) potholes in (\d+) days as part of a "
                                            r"Citywide .pothole blitz.", "blitz total"))
    parts = [num(x) for x in re.findall(r"District \d: ([\d,]+)", n.flat)[:8]]
    if len(parts) != 8 or sum(parts) != total:
        raise ExtractError(f"blitz district totals {parts} do not add to {total}")
    add(NEWS, id="sac-pothole-blitz-2026",
        statement=f"Sacramento repaired {total:,} potholes in {days} days in a citywide pothole blitz in spring 2026.",
        value=total, unit="potholes repaired", period=f"2026 ({days} days from early March)", kind="program_output",
        method=f"Read from {NEWS_DOC}; the eight council district totals in the article add to the citywide figure.",
        caveats="A count of repairs in a one-off push using overtime and weekend crews, not a measure of the pavement. "
                "The article says the work began after council offices were asked on March 4 to name streets needing "
                "repair, and that repairs were prioritised using pavement condition data, resident service requests "
                "and district surveys.")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

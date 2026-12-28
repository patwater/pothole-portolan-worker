#!/usr/bin/env python3
"""Extract behavior for Leeds: derive claims from archived copies in sources/.

Leeds City Council is the local highway authority for the Leeds metropolitan district. Its highways
maintenance transparency report of September 2026, published as a council web page in the common format
the Department for Transport requires, is the main source: red, amber and green road condition shares by
class for 2023 to 2025, potholes filled in 2025-26, repair timescales by defect category, spending and
funding tables, and lengths treated. A council news release of 27 March 2026 gives pothole repair counts
for the first months of 2026. DfT's statistical release for the year to March 2026 gives the England-wide
shares used as context; the figures are England's, not Leeds's.

Not written: the Data Mill North page describes a small potholes and expenditure dataset for April 2009
to April 2018 but holds no figures (the data file was not archived); DfT's road condition tables page is a
list of links to spreadsheets, none of which was archived. The council's committee papers (the scrutiny
review, the asset management strategy, the capital programme and the budget book) could not be fetched.

Run with: python3 -I scripts/extract_leeds.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num, run  # noqa: E402

SLUG = "leeds"
TR = "leeds-transparency-report"
NEWS = "leeds-pothole-repair-speed-news"
DFT = "leeds-dft-road-conditions-2026"
RAG_SCALE = ("three categories: green, good condition with no further investigation or treatment required; amber, may "
             "need maintenance soon; red, poor condition and should be considered for maintenance")
SCANNER = ("SCANNER laser survey of principal, distributor and some unclassified roads every two years (half each year), "
           "as the report describes it")
U_METHOD = ("SCANNER on some unclassified roads and the council's own condition assessments (an AEI Leeds variation) on "
            "the rest, as the report describes it")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- Highways maintenance transparency report, September 2026 -----------------------------------
    tr = led.arc(TR)
    tr.require(r"Highways maintenance transparency report September 2026", "report title")
    tr.require(r"We undertake Surface Condition Assessment for the National Network of Roads \(SCANNER\) laser-based surveys of "
               r"our principal, distributer and some unclassified roads every 2 years \(50% each year\)", "survey method")
    tr.require(r"For the remainder of the unclassified network, we undertake condition assessments \(AEI Leeds variation\)",
               "unclassified method")
    row = r"(20\d\d) (\d+)% (\d+)% (\d+)%"
    for key, label, pat in (("a", "A roads", r"A2\.1 A roads Year .*?"), ("bc", "B and C roads", r"A2\.2 B and C roads Year .*?")):
        g = tr.groups(pat + " ".join([row] * 3), f"{label} table")
        for i in range(3):
            year, red, amber, green = g[4 * i], int(g[4 * i + 1]), int(g[4 * i + 2]), int(g[4 * i + 3])
            if red + amber + green != 100:
                raise ExtractError(f"Leeds {label} {year} shares do not sum to 100")
            idx = {"name": "Road condition red, amber and green categories, as reported to DfT",
                   "scale": RAG_SCALE, "survey_year": int(year), "network_share_surveyed": NOT_STATED,
                   "survey_method": SCANNER}
            claims.append(led.base(
                TR, id=f"leeds-{key}-road-red-{year}",
                statement=f"Leeds City Council reports {red} percent of its {label} in the red category, poor and to be "
                          f"considered for maintenance, in {year}.",
                value=red, unit="percent of road length", period=year, kind="measured_condition",
                method=f"Read from table A2.{1 if key == 'a' else 2} ({label}) of the September 2026 transparency report: the "
                       f"{year} row reads {red}% red, {amber}% amber, {green}% green, which sum to 100.",
                confidence="provisional",
                caveats=f"In {year} the table puts {amber} percent amber and {green} percent green. The report does not say "
                        "whether the year is a calendar year or the end of a financial year or survey period. Red shares "
                        "are not comparable across road classes.",
                condition_index=idx))
            if year == "2025":
                claims.append(led.base(
                    TR, id=f"leeds-{key}-road-green-{year}",
                    statement=f"Leeds City Council reports {green} percent of its {label} in the green category, good with no "
                              f"further investigation needed, in {year}.",
                    value=green, unit="percent of road length", period=year, kind="measured_condition",
                    method=f"Read from the same {year} row of table A2.{1 if key == 'a' else 2}: {green}% green.",
                    confidence="provisional",
                    caveats="Higher is better on this share, the reverse of a red share. Not comparable across road classes.",
                    condition_index=idx))
    u = [int(x) for x in tr.groups(r"A2\.3 U roads Year Percentage of road in red category 2023 (\d+)% 2024 (\d+)% 2025 (\d+)%",
                                   "U roads table")]
    for year, red in zip(("2023", "2024", "2025"), u):
        claims.append(led.base(
            TR, id=f"leeds-u-road-red-{year}",
            statement=f"Leeds City Council reports {red} percent of its unclassified roads in the red category in {year}.",
            value=red, unit="percent of road length", period=year, kind="measured_condition",
            method=f"Read from table A2.3 (U roads) of the transparency report: the {year} row reads {red}%.",
            confidence="provisional",
            caveats="The table gives the red share alone for unclassified roads. The report says the unclassified network shows "
                    "the greatest fluctuations, and it is surveyed by a mix of methods, so year-to-year changes may reflect "
                    "which roads were surveyed.",
            condition_index={"name": "Road condition red category, as reported to DfT", "scale": RAG_SCALE,
                             "survey_year": int(year), "network_share_surveyed": NOT_STATED, "survey_method": U_METHOD}))

    filled = num(tr.get(r"In 2025/26 ([\d,]+) carriageway potholes were repaired", "potholes repaired, core report"))
    if num(tr.get(r"B3\.2\.1 - Number of potholes filled in 2025-26 ([\d,]+)\.", "potholes filled, annex")) != filled:
        raise ExtractError("Leeds pothole count differs between A3.2 and B3.2.1")
    claims.append(led.base(
        TR, id="leeds-potholes-repaired-2025-26",
        statement=f"Leeds City Council repaired {filled:,} carriageway potholes in 2025-26, most of them by temporary repair.",
        value=filled, unit="potholes repaired", period="2025-26 (financial year)", kind="program_output",
        method=f"Read from section A3.2, 'In 2025/26 {filled:,} carriageway potholes were repaired', and table B3.2.1, which "
               "gives the same count; B3.2.2 puts the whole count under reactive repair by temporary methods.",
        confidence="provisional",
        caveats="Counts reactive repairs only; the report says planned patching and structural work are measured in kilometres, "
                "not potholes. It warns that authorities count potholes differently, so counts should not be summed or "
                "compared across authorities."))
    depth = int(tr.get(r"Pothole \(Carriageway\) Greater than (\d+)mm", "pothole threshold"))
    claims.append(led.base(
        TR, id="leeds-pothole-intervention-depth",
        statement=f"Leeds City Council treats a carriageway pothole as a defect when it is deeper than {depth} mm.",
        value=depth, unit="mm", period="September 2026 report", kind="policy",
        method=f"Read from table B3.1, row 'Pothole (Carriageway)': minimum threshold 'Greater than {depth}mm'.",
        confidence="provisional",
        caveats="An intervention threshold, weighed with location in the carriageway, size and nearness to a crossing."))
    tr.require(r"Category 1 defects due for repair before the end of the next working day following identification", "category 1")
    c2 = int(tr.get(r"Category 2 repairs within (\d+) days", "category 2, core report"))
    c3_core = int(tr.get(r"Category 3 repairs withing (\d+) days", "category 3, core report"))
    c2_t, c3_t = (int(x) for x in tr.groups(r"Pothole \(Carriageway\) .*?CAT2 . (\d+) Calendar Days CAT3 . (\d+) calendar days",
                                             "category times, table"))
    if c2_t != c2:
        raise ExtractError("category 2 time differs between A3.1 and B3.1")
    claims.append(led.base(
        TR, id="leeds-category-2-repair-days",
        statement=f"Leeds City Council's target for Category 2 defects is repair within {c2} days.",
        value=c2, unit="calendar days", period="September 2026 report", kind="policy",
        method=f"Read from section A3.1, 'Category 2 repairs within {c2} days', and table B3.1, 'CAT2 - {c2_t} Calendar Days'.",
        confidence="provisional",
        caveats="A target, not a measured repair time. Category 1 defects are due by the end of the next working day. Some "
                "Category 2 and 3 repairs may be reassessed and delayed where a planned scheme is due."))
    claims.append(led.base(
        TR, id="leeds-category-3-repair-days",
        statement=f"Leeds City Council's table of defect targets gives {c3_t} calendar days for Category 3 defects.",
        value=c3_t, unit="calendar days", period="September 2026 report", kind="policy",
        method=f"Read from table B3.1, 'CAT3 - {c3_t} calendar days', for potholes and other carriageway defects.",
        confidence="provisional",
        caveats=f"A target, not a measured time. The report's own section A3.1 gives {c3_core} days for Category 3 instead, so "
                "the two parts of the report disagree."))
    money = r"£([\d,]+)"
    tot = [num(x) for x in tr.groups(rf"Total spend on highways maintenance {money} {money} {money}", "total spend")]
    cw = [num(x) for x in tr.groups(rf"Carriageways {money} {money} {money}", "carriageway spend")]
    rows = [cw] + [[num(x) for x in tr.groups(rf"{p} {money} {money} ?{money}", p)] for p in
                   (r"Footways", r"Structures \(for example bridges or tunnels\)", r"Drainage",
                    r"Street lighting \(excludes PFI costs\) and Traffic Signals", r"Other assets")]
    for i in range(3):
        if sum(r[i] for r in rows) != tot[i]:
            raise ExtractError(f"Leeds spend rows do not sum to the total in column {i}")
    claims.append(led.base(
        TR, id="leeds-highway-spend-2025-26",
        statement=f"Leeds City Council spent £{tot[1]:,} on highways maintenance in 2025-26, £{cw[1]:,} of it on carriageways.",
        value=tot[1], unit="GBP", period="2025-26 (financial year)", kind="spending",
        method=f"Read from table A4.1: 'Total spend on highways maintenance' for 2025-26 reads £{tot[1]:,} and 'Carriageways' "
               f"£{cw[1]:,}; the six asset rows sum to the total.",
        confidence="provisional", caveats="All highway assets, not carriageways alone."))
    claims.append(led.base(
        TR, id="leeds-carriageway-spend-2025-26",
        statement=f"Leeds City Council spent £{cw[1]:,} on carriageway maintenance in 2025-26.",
        value=cw[1], unit="GBP", period="2025-26 (financial year)", kind="spending",
        method=f"Read from table A4.1, row 'Carriageways', 2025-26 column: £{cw[1]:,}.",
        confidence="provisional", caveats="Capital and revenue together, as the table gives them."))
    prev, struct, patch = tr.groups(r"Area receiving reactive repairs/ patching \(temporary methods\) 2025-26 (\d+\.\d)km "
                                    r"(\d+\.\d)km (\d+)m2", "treatment table")
    for cid, v, unit, label in (
            ("leeds-preventative-treatment-km-2025-26", num(prev), "km of road", "preventative surface treatment"),
            ("leeds-structural-maintenance-km-2025-26", num(struct), "km of road", "planned structural maintenance"),
            ("leeds-patching-area-2025-26", num(patch), "square metres", "planned repair and patching programmes")):
        claims.append(led.base(
            TR, id=cid,
            statement=f"Leeds City Council's {label} covered {v:,} {'km of road' if unit.startswith('km') else 'square metres'} "
                      "in 2025-26.",
            value=v, unit=unit + f" ({label})", period="2025-26 (financial year)", kind="program_output",
            method=f"Read from the 2025-26 row of table B2.1: {prev}km preventative treatment, {struct}km planned structural "
                   f"maintenance, {patch}m2 planned repair and patching.",
            confidence="provisional", caveats="Lengths and areas of work done; they are not a measure of condition."))
    plan = num(tr.get(r"undertake planned Structural maintenance to (\d+\.\d)km of our road network", "2026-27 plan"))
    claims.append(led.base(
        TR, id="leeds-structural-maintenance-planned-km-2026-27",
        statement=f"Leeds City Council plans structural maintenance on {plan} km of its road network in 2026-27.",
        value=plan, unit="km of road (planned)", period="2026-27 (financial year)", kind="policy",
        method=f"Read from section A5.1: 'undertake planned Structural maintenance to {plan}km of our road network'; table "
               "B2.1's projected row gives the same length.",
        confidence="provisional", caveats="A plan, not work done."))

    # ---- Council news release, 27 March 2026 --------------------------------------------------
    n = led.arc(NEWS)
    n.require(r"27 Mar 2026", "release date")
    low, peak = (num(x) for x in n.groups(r"went from ([\d,]+) repairs in the first full week of January to a peak of ([\d,]+) "
                                          r"repairs in the first week of March", "weekly repairs"))
    ytd = num(n.get(r"with (\d+) potholes across the city filled so far in 2026", "potholes filled in 2026"))
    if not low < peak < ytd:
        raise ExtractError("weekly repair figures out of order")
    for cid, v, period, text in (
            ("leeds-pothole-repairs-week-early-january-2026", low, "first full week of January 2026",
             f"made {low:,} pothole repairs in the first full week of January 2026"),
            ("leeds-pothole-repairs-week-early-march-2026", peak, "first week of March 2026",
             f"made {peak:,} pothole repairs in the first week of March 2026, its peak week"),
            ("leeds-potholes-filled-2026-to-march", ytd, "1 January to late March 2026",
             f"filled {ytd:,} potholes in 2026 by late March")):
        claims.append(led.base(
            NEWS, id=cid,
            statement=f"Leeds City Council {text}, according to its news release of 27 March 2026.",
            value=v, unit="pothole repairs" if "week" in cid else "potholes filled", period=period, kind="program_output",
            method=f"Read from the council's release: the rate 'went from {low:,} repairs in the first full week of January to a "
                   f"peak of {peak:,} repairs in the first week of March', with '{ytd} potholes across the city filled so far "
                   "in 2026'.",
            confidence="provisional",
            caveats="From the council's own news release, which does not give the end date of 'so far' or count temporary and "
                    "permanent repairs separately. A count of work done, not of reports or of condition."))

    # ---- DfT, Road conditions in England to March 2026 (England-wide context) ---------------------------
    d = led.arc(DFT)
    d.require(r"Road conditions in England to March 2026", "title")
    a, bc, u = (int(x) for x in d.groups(
        r"local .A. road that .should have been considered for maintenance. to be (\d+)%, unchanged since 2025 .B. and .C. road "
        r"that .should have been considered for maintenance. to be (\d+)%, a decrease from 7% in 2025 unclassified road that "
        r".should have been considered for maintenance. to be (\d+)%", "England shares"))
    eng = ("England's local authority roads as a whole, not Leeds. DfT says the red share is not comparable across road "
           "classes, and that '2026' means data collected up to March 2026, over two years for classified roads and four for "
           "unclassified roads.")
    for cid, v, label, method_cov in (
            ("leeds-england-a-road-red-2026", a, "local A road", "SCANNER survey of 90 percent of local A roads in both directions over two years"),
            ("leeds-england-bc-road-red-2026", bc, "B and C road", "SCANNER survey of 85 percent of B roads in both directions and 80 percent of C roads in one direction over two years"),
            ("leeds-england-u-road-red-2026", u, "unclassified road", "survey of 90 percent of unclassified roads over four years; no mandated method")):
        claims.append(led.base(
            DFT, id=cid,
            statement=f"DfT's statistics put {v} percent of England's {label} in the red category, where maintenance should have "
                      "been considered, in 2026.",
            value=v, unit="percent of road length", period="2026 (data to March 2026)", kind="measured_condition",
            method=f"Read from the headline list of DfT's release 'Road conditions in England to March 2026': {label} 'should "
                   f"have been considered for maintenance' to be {v}%.",
            confidence="provisional", caveats=eng,
            condition_index={"name": "Road condition red category (should have been considered for maintenance), DfT",
                             "scale": RAG_SCALE, "survey_year": "2026 (to March 2026)",
                             "network_share_surveyed": NOT_STATED, "survey_method": method_cov}))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

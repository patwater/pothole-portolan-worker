#!/usr/bin/env python3
"""Extract behavior for Mumbai: derive claims from archived copies in sources/.

Mumbai's record is seasonal and press-heavy. No document of the Brihanmumbai Municipal Corporation
(BMC) was found or archived, and the one court record listed (an Indian Kanoon judgment) could not
be fetched. Every figure here therefore comes from the press reporting BMC data, a BMC official or
a BMC affidavit in the Bombay High Court, and every claim is provisional:

- Free Press Journal (FPJ), 17 July, 19 July, 2 August and 20 August 2025: monsoon complaint counts
  from the Pothole QuickFix app, the helpline and social media, potholes found by BMC engineers,
  complaints resolved and pending, mastic asphalt used, the 48-hour repair standard, and the size
  and concretised share of the road network.
- FPJ, 27 May 2025 and 10 June 2026: the road concretisation project's scope and progress.
- ThePrint (PTI), 11 March 2024: the BMC's affidavit to the High Court on concretised length.

Rupee amounts (pothole repair spending by year, tenders and the concretisation budget) are built
here and held back by extract_common, because the kind_units check does not yet read rupees as a
currency (proposal 2026-12-13-001). Ward-level complaint counts are not extracted: the articles
present them as a league table ('worst-hit'), and a ward count of complaints is not to be ranked.
An official's remark that potholes fell from 92,000 to 32,000 over six years is not extracted: it
does not say what was counted or for which years. The Outlook article on the 2026-27 budget and the
FPJ article on the tree-protection case give no pothole figure besides the held rupee allocation.
See cities/mumbai/notes.md.

Run with: python3 -I scripts/extract_mumbai.py [--root DIR]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, num, run  # noqa: E402

SLUG = "mumbai"
JUL17 = "fpj-quickfix-64pct"
JUL19 = "fpj-live-dashboard"
AUG2 = "fpj-7600-complaints-sward"
AUG20 = "fpj-10000-complaints"
MAY25 = "fpj-154-crore-tender"
JUN26 = "fpj-repair-cost-89-42"
PTI = "theprint-hc-potholes"
OUTLOOK = "outlook-bmc-budget-fy27"
DOCS = {
    JUL17: "a Free Press Journal article of 17 July 2025 citing BMC roads department data",
    JUL19: "a Free Press Journal article of 19 July 2025 citing the BMC's live pothole dashboard and civic data",
    AUG2: "a Free Press Journal article of 2 August 2025 citing civic data",
    AUG20: "a Free Press Journal article of 20 August 2025 citing civic data",
    MAY25: "a Free Press Journal article of 27 May 2025 quoting civic officials",
    JUN26: "a Free Press Journal article of 10 June 2026 quoting BMC officials",
    PTI: "a PTI report of 11 March 2024, republished by ThePrint, on a BMC affidavit to the Bombay High Court",
    OUTLOOK: "an Outlook article of 25 February 2026 on the BMC's 2026-27 budget",
}
INR = "crore rupees"
PRESS = "Reported by the press from BMC data or officials; no BMC document was archived. "
COMPLAINTS = ("A count of complaints, which depends on how readily residents report and on the new app's uptake; it is not "
              "a measure of the roads. Counts include complaints the BMC later marked invalid or unrelated to potholes. ")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    def add(src, cid, statement, value, unit, period, kind, quote, caveats):
        claims.append(led.base(src, id=cid, statement=statement, value=value, unit=unit, period=period, kind=kind,
                               method=f"Read from {DOCS[src]} ('{quote}').", confidence="provisional", caveats=caveats))

    # ---- FPJ, 17 July 2025: the Pothole QuickFix app's first month --------------------------------
    a = led.arc(JUL17)
    a.require(r"Pothole QuickFix' App Sees 64% Redressal Rate", "17 July title")
    app, solved = (num(x) for x in a.groups(
        r"Since the app's launch in mid-June, a total of ([\d,]+) pothole-related complaints have been registered, with "
        r"([\d,]+) complaints resolved as of July 16", "app counts"))
    invalid = num(a.get(r"While (\d+) complaints are deemed invalid", "invalid count"))
    add(JUL17, "mum-quickfix-complaints-2025", f"Residents registered {app:,} pothole complaints (requests) on the BMC's "
        "Pothole QuickFix app from its launch in mid-June to 16 July 2025.", app, "pothole complaints", "2025-06 to 2025-07-16",
        "reported_demand", "a total of 3,193 pothole-related complaints have been registered",
        PRESS + COMPLAINTS + f"The BMC deemed {invalid} of them invalid.")
    add(JUL17, "mum-quickfix-resolved-2025", f"The BMC resolved {solved:,} complaints registered on the Pothole QuickFix app "
        "from mid-June to 16 July 2025.", solved, "complaints resolved", "2025-06 to 2025-07-16", "program_output",
        "with 2,059 complaints resolved as of July 16",
        PRESS + "Resolved is the BMC's status; the article does not say whether a repair is temporary. Potholes are filled "
        "with mastic asphalt.")
    last = num(a.get(r"Last monsoon, till mid-July, the BMC had received only (\d+) pothole-related complaints on its app",
                     "2024 app count"))
    add(JUL17, "mum-app-complaints-2024", f"The BMC had received {last} pothole complaints (requests) on its earlier app by "
        "mid-July in the 2024 monsoon.", last, "pothole complaints", "2024-06 to 2024-07", "reported_demand",
        "Last monsoon, till mid-July, the BMC had received only 413 pothole-related complaints on its app",
        PRESS + COMPLAINTS + "Attributed to 'reports'. The earlier app (MyBMC pothole fixit) was replaced in 2025, so the "
        "two years are not comparable.")
    hours = num(a.get(r"The staff has (\d+) hours to address the complaint", "48 hours"))
    add(JUL17, "mum-repair-standard-hours", f"The BMC gives its staff {hours} hours to address a pothole complaint, its chief "
        "engineer for roads said in 2025.", hours, "hours", "2025", "policy", "The staff has 48 hours to address the complaint",
        PRESS + "A stated standard; other articles quote '24 to 48 hours'. No measure of performance against it was archived.")

    # ---- FPJ, 19 July 2025: the live dashboard --------------------------------------------------------
    b = led.arc(JUL19)
    b.require(r"City Records 6,758 Potholes Since June; BMC Launches Live Dashboard", "19 July title")
    total, cit, eng = (num(x) for x in b.groups(
        r"the BMC has recorded ([\d,]+) potholes, with ([\d,]+) complaints raised by citizens and ([\d,]+) identified by road "
        r"engineers", "dashboard counts"))
    eng_fix, cit_fix = (num(x) for x in b.groups(
        r"Of these, ([\d,]+) engineer-detected potholes and ([\d,]+) citizen complaints have been resolved", "resolved"))
    b.require(r"(\d,\d+) were reported between June 11 and July 18", "period")
    gap = cit + eng - total
    if abs(gap) > 20:
        raise ExtractError(f"citizen {cit} + engineer {eng} differs from total {total} by {gap}")
    split = (f"The article gives the total as {total:,}, which is {gap} fewer than citizens' complaints plus "
             "engineer-detected potholes; the difference is not explained. ")
    add(JUL19, "mum-citizen-complaints-jun-jul-2025", f"Residents raised {cit:,} pothole complaints (requests) with the BMC "
        "from 11 June to 18 July 2025, through the app, chatbot, social media and the 1916 helpline.", cit,
        "pothole complaints", "2025-06-11 to 2025-07-18", "reported_demand",
        "the BMC has recorded 6,758 potholes, with 3,468 complaints raised by citizens", PRESS + COMPLAINTS + split)
    add(JUL19, "mum-engineer-potholes-jun-jul-2025", f"BMC road engineers identified {eng:,} potholes on their own "
        "inspections from 11 June to 18 July 2025.", eng, "potholes identified by engineers", "2025-06-11 to 2025-07-18",
        "program_output", "3,297 identified by road engineers",
        PRESS + split + "A count of what inspections found, which depends on how much was inspected; it is not a survey of "
        "the network.")
    add(JUL19, "mum-citizen-complaints-resolved-jun-jul-2025", f"The BMC resolved {cit_fix:,} citizen pothole complaints "
        "from 11 June to 18 July 2025.", cit_fix, "complaints resolved", "2025-06-11 to 2025-07-18", "program_output",
        "3,258 citizen complaints have been resolved", PRESS + "Resolved is the BMC's status.")
    add(JUL19, "mum-engineer-potholes-resolved-jun-jul-2025", f"The BMC resolved {eng_fix:,} engineer-detected potholes from "
        "11 June to 18 July 2025.", eng_fix, "potholes resolved", "2025-06-11 to 2025-07-18", "program_output",
        "2,961 engineer-detected potholes ... have been resolved", PRESS + "Resolved is the BMC's status.")

    # ---- FPJ, 2 August 2025 -----------------------------------------------------------------------------
    c = led.arc(AUG2)
    c.require(r"Over 7,600 Pothole Complaints Filed Since June", "2 August title")
    aug, res, pend = (num(x) for x in c.groups(
        r"with ([\d,]+) complaints recorded on the BMC's portal since June\. .{0,90}?The BMC claims to have resolved ([\d,]+) "
        r"complaints by Saturday evening\. However, work remains pending on ([\d,]+) pothole complaints", "2 August counts"))
    prior = num(c.get(r"In comparison, the same period last year saw ([\d,]+) complaints", "2024 comparison"))
    add(AUG2, "mum-complaints-jun-aug2-2025", f"Residents filed {aug:,} pothole complaints (requests) on the BMC's portal "
        "from June to 2 August 2025.", aug, "pothole complaints", "2025-06 to 2025-08-02", "reported_demand",
        "7,675 complaints recorded on the BMC's portal since June",
        PRESS + COMPLAINTS + f"The BMC resolved {res:,} and {pend:,} were pending; the two sum to one fewer than the total.")
    add(AUG2, "mum-complaints-same-period-2024", f"The BMC received about {prior:,} pothole complaints (requests) in the same "
        "period of 2024, June to early August.", prior, "pothole complaints", "2024-06 to 2024-08", "reported_demand",
        "the same period last year saw 6,500 complaints",
        PRESS + COMPLAINTS + "A rounded figure; the 2024 count came through different channels, including an earlier app.")
    mastic = num(c.get(r"In 2024, we used around ([\d,]+) metric tonnes of mastic for repairs and pre-monsoon maintenance",
                       "mastic 2024"))
    add(AUG2, "mum-mastic-tonnes-2024", f"The BMC used about {mastic:,} metric tonnes of mastic asphalt for pothole repairs "
        "and pre-monsoon maintenance in 2024, an official said.", mastic, "metric tonnes of mastic asphalt", "2024",
        "program_output", "In 2024, we used around 25,632 metric tonnes of mastic for repairs and pre-monsoon maintenance",
        PRESS + "An official's figure. The same official said only 35 to 40 percent of that quantity had been used by early "
                "August 2025.")
    peak24, peak25 = (num(x) for x in c.groups(
        r"with a daily peak of (\d+) in 2024 compared to just (\d+) this year", "mastic cookers"))
    for yr, v in (("2024", peak24), ("2025", peak25)):
        add(AUG2, f"mum-mastic-cookers-peak-{yr}", f"The BMC deployed at most {v} mastic cookers for pothole repairs in a day in "
            f"{yr}{' (to early August)' if yr == '2025' else ''}, an official said.", v, "mastic cookers a day (peak)", yr,
            "program_output", "with a daily peak of 33 in 2024 compared to just 24 this year", PRESS + "An official's figure.")

    # ---- FPJ, 20 August 2025 ----------------------------------------------------------------------------
    d = led.arc(AUG20)
    d.require(r"BMC Receives Over 10,000 Pothole Complaints Between June To August", "20 August title")
    tot = num(d.get(r"Between June 1 and August 19, the BMC received ([\d,]+) complaints related to potholes", "total"))
    via_app = num(d.get(r"the highest.(\d,\d+) complaints.came through the mobile app", "via app"))
    inv, unrel, other, reopen, valid = (num(x) for x in d.groups(
        r"([\d,]+) were found to be invalid, ([\d,]+) were unrelated to potholes, ([\d,]+) fell under the jurisdiction of other "
        r"agencies, and (\d+) were reopened cases\. Out of ([\d,]+) valid pothole-related complaints", "breakdown"))
    if tot - inv - unrel - other != valid:
        raise ExtractError("valid complaints do not equal the total less invalid, unrelated and other agencies")
    resolved, pending = (num(x) for x in d.groups(
        r"So far, the BMC has resolved ([\d,]+) complaints, while ([\d,]+) remain pending", "resolved and pending"))
    if resolved + pending != tot:
        raise ExtractError("resolved and pending do not sum to the total")
    add(AUG20, "mum-complaints-jun-aug19-2025", f"The BMC received {tot:,} pothole complaints (requests) from 1 June to 19 August "
        "2025, through the app, social media and the 1916 helpline.", tot, "pothole complaints", "2025-06-01 to 2025-08-19",
        "reported_demand", "Between June 1 and August 19, the BMC received 10,361 complaints related to potholes",
        PRESS + COMPLAINTS + f"{via_app:,} came through the app.")
    add(AUG20, "mum-valid-complaints-jun-aug19-2025", f"Of the pothole complaints (requests) the BMC received from 1 June to 19 "
        f"August 2025, it counted {valid:,} as valid.", valid, "valid pothole complaints", "2025-06-01 to 2025-08-19",
        "reported_demand", "Out of 5,550 valid pothole-related complaints",
        PRESS + f"Equal to the total less {inv:,} invalid, {unrel:,} unrelated to potholes and {other} under other agencies. "
        "Still a count of complaints, not of potholes, and not a measure of the roads.")
    add(AUG20, "mum-complaints-resolved-jun-aug19-2025", f"The BMC had resolved {resolved:,} pothole complaints from 1 June to "
        "19 August 2025.", resolved, "complaints resolved", "2025-06-01 to 2025-08-19", "program_output",
        "So far, the BMC has resolved 8,983 complaints", PRESS + "Resolved includes complaints closed as invalid or unrelated, "
        "which number more than the pending ones; it is not a count of potholes filled.")
    add(AUG20, "mum-complaints-pending-aug19-2025", f"{pending:,} pothole complaints were pending with the BMC on 19 August "
        "2025.", pending, "complaints pending", "2025-08-19", "backlog", "while 1,378 remain pending",
        PRESS + "A backlog of complaints at one date, not of road work.")
    net, done_km = (num(x) for x in d.groups(r"Of Mumbai's ([\d,]+) km road network, ([\d,]+) km have already been concretised",
                                             "network"))
    add(AUG20, "mum-road-network-km", f"Mumbai's road network is {net:,} kilometres long, as reported in 2025.", net,
        "kilometres of road", "2025", "policy", "Of Mumbai's 2,050 km road network",
        PRESS + "The size of the BMC's network; the same figure appears in the BMC's 2024 affidavit to the High Court.")
    add(AUG20, "mum-concretised-km-2025", f"{done_km:,} kilometres of Mumbai's road network had been concretised by August "
        "2025.", done_km, "kilometres of road concretised", "2025", "program_output", "1,333 km have already been concretised",
        PRESS + "Cumulative over many years. Concrete roads need far less pothole patching than asphalt, which is the BMC's "
        "reason for the programme.")

    # ---- PTI, 11 March 2024: the BMC affidavit ---------------------------------------------------------------
    e = led.arc(PTI)
    e.require(r"BMC's responsibility to ensure motorable roads", "PTI title")
    net24, conc24, prog24 = (num(x) for x in e.groups(
        r"of the total ([\d,]+) km roads in the city, ([\d,]+) km roads have been concretised and work on (\d+) km is in progress",
        "affidavit"))
    if net24 != net:
        raise ExtractError("network length differs between 2024 and 2025 reports")
    add(PTI, "mum-concretised-km-2024", f"The BMC told the Bombay High Court in March 2024 that {conc24:,} kilometres of the "
        "city's roads had been concretised, with work in progress on a further 356 kilometres.", conc24,
        "kilometres of road concretised", "2024", "program_output",
        "of the total 2,050 km roads in the city, 1,224 km roads have been concretised", PRESS + "From a BMC affidavit as "
        "reported by PTI; the affidavit itself was not archived.")

    # ---- FPJ, 10 June 2026: concretisation progress ------------------------------------------------------------
    f = led.arc(JUN26)
    f.require(r"Road Concretisation Drive Cuts Pothole Repair Cost", "June 2026 title")
    roads, km, comp, prog, notyet = f.groups(
        r"Of the ([\d,]+) roads spanning ([\d.]+) km identified for upgrading, work has been completed on ([\d,]+) roads, while "
        r"(\d+) are at various stages of completion\. Work on the remaining (\d+) roads", "project progress")
    roads, comp, prog, notyet, km = num(roads), num(comp), num(prog), num(notyet), float(km)
    if comp + prog + notyet != roads:
        raise ExtractError("project roads do not sum")
    add(JUN26, "mum-concretisation-roads-completed-2026", f"The BMC had completed concretisation on {comp:,} of the {roads:,} "
        "roads in its concretisation project by June 2026.", comp, "roads", "2026", "program_output",
        "work has been completed on 1,575 roads",
        PRESS + f"{prog} more were in progress and {notyet} not begun. A count of roads, which vary in length.")
    add(JUN26, "mum-concretisation-project-km", f"The BMC's road concretisation project covers {km} kilometres of road, as "
        "reported in 2026.", km, "kilometres of road", "2026", "policy", "2,175 roads spanning 714.10 km identified for upgrading",
        PRESS + "The project's scope; a May 2025 article gives 701 km. Phase I is to finish in December 2026 and Phase II in "
        "May 2027.")

    # ---- Rupee amounts, built and held back by extract_common --------------------------------------------------
    y23, y24, y25 = (num(x) for x in f.groups(
        r"Spending on pothole repairs fell from Rs (\d+) crore in 2023.24 to Rs (\d+) crore in 2024.25, a decline of 23 per "
        r"cent\. In 2025.26, the expenditure dropped further to Rs (\d+) crore", "spending by year"))
    for fy, v in (("2023-24", y23), ("2024-25", y24), ("2025-26", y25)):
        add(JUN26, f"mum-pothole-repair-spending-{fy}", f"The BMC spent {v} crore rupees on pothole repairs in {fy}, an official "
            "said.", v, INR, fy, "spending", "Spending on pothole repairs fell from Rs 202 crore in 2023-24 to Rs 156 crore in "
            "2024-25 ... In 2025-26, the expenditure dropped further to Rs 89 crore", PRESS + "Rupees; no conversion.")
    tender = num(f.get(r"the BMC has floated a pothole repair tender worth around Rs (\d+) crore", "2026 tender"))
    add(JUN26, "mum-pothole-tender-2026-27", f"The BMC floated a pothole repair tender of about {tender} crore rupees for "
        "2026-27.", tender, INR, "2026-27", "spending", "a pothole repair tender worth around Rs 42 crore",
        PRESS + "A tender, not money spent.")
    hc = num(e.get(r"Rs (\d+) crore was spent last monsoon for the filling of potholes", "affidavit spending"))
    add(PTI, "mum-pothole-spending-monsoon-2023", f"The BMC told the Bombay High Court it spent {hc} crore rupees filling "
        "potholes in the 2023 monsoon.", hc, INR, "2023", "spending", "Rs 273 crore was spent last monsoon for the filling of "
        "potholes", PRESS + "Differs from the 202 crore the BMC later gave for 2023-24; the periods may differ.")
    o = led.arc(OUTLOOK)
    cc = float(o.get(r"The .([\d,.]+) crore allocation for the Roads Cement Concretisation Mega Project", "FY27 allocation")
               .replace(",", ""))
    add(OUTLOOK, "mum-concretisation-budget-2026-27", f"The BMC's 2026-27 budget allocates {cc:,} crore rupees to the Roads "
        "Cement Concretisation Mega Project.", cc, INR, "2026-27", "spending", "The ₹5,520.48 crore allocation for the Roads "
        "Cement Concretisation Mega Project", PRESS + "A budget allocation, not money spent.")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))

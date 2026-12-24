#!/usr/bin/env python3
"""Assess behavior for San Diego: re-derive every claim from its archive by a second path.

Extract read the PDFs in layout mode and, where columns interleave, in reading order. This script
reads the `pdftotext -raw` lines joined into one text (content-stream order), and the portal page
through html.parser. Where a document gives a figure two ways, the second way is used here: the
FY2025 lane-mile total is rebuilt from its parts, the FY2026 funding total from maintenance plus
rehabilitation, the FY2026 goal from its three parts, the 2023 condition bands are checked to sum
to 100, and the 2023 network PCI must appear both in the executive summary and in section 2.2.1.

Usage: python3 -I scripts/assess_san_diego.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "san-diego"
PMP, UPD, IBA = "sd-pmp-report-2024", "sd-pmp-fy2026", "sd-iba-pmp-fy2025-review"
AUD, REV, TIPS = "sd-auditor-street-maintenance-2024", "sd-auditor-pothole-rereview-2024", "sd-gid-tips"

JUDGMENT = {
    "sd-network-pci-2011": "converted from the Overall Condition Index by the city, a different survey method",
    "sd-network-pci-2016": "converted from the Overall Condition Index by the city, a different survey method",
    "sd-share-poor-or-worse-2023": "the plan says nearly, and the rounded bands give 31 percent",
    "sd-inhouse-rehab-lane-miles-fy2025": "the update gives it as approximate",
    "sd-inhouse-cost-per-lane-mile-fy2025": "an approximate reported average whose cost basis is not shown",
    "sd-contractor-cost-per-lane-mile-fy2025": "an approximate reported average whose cost basis is not shown",
    "sd-annual-need-pci70-fy2026": "a modeled need, given as approximate",
    "sd-known-funding-10yr-fy2027-2036": "a planning scenario",
    "sd-need-10yr-pci65": "a planning scenario",
    "sd-gap-10yr-pci65": "a planning scenario",
    "sd-need-10yr-pci70": "a planning scenario",
    "sd-gap-10yr-pci70": "a planning scenario",
    "sd-pothole-repairs-proactive-oct-2025": "an approximate share for one month chosen by the city",
    "sd-pothole-completions-equity-q1-fy2026": "an approximate share for one quarter",
    "sd-deferred-maintenance-backlog-2024": "a lower bound (over)",
    "sd-pothole-requests-fy2023": "a lower bound (over)",
    "sd-potholes-filled-per-year": "a range the department reported, not an audited count",
    "sd-pothole-liability-payouts-since-2018": "an approximate total",
    "sd-gid-reports-since-launch": "a lower bound (more than), all report types",
    "sd-pothole-program-budget": "the fiscal year of the budget is not stated",
}

BANDS = ("good", "satisfactory", "fair", "poor", "very-poor", "serious", "failed")


def n(s):
    s = s.replace(",", "")
    return int(s) if s.isdigit() else float(s)


# claim id -> (source, regex over the joined raw text, group)
SIMPLE = {
    "sd-pci-prime-2023": (PMP, r"Prime (\d+) Major \d+ Collector \d+ Local \d+ Residential \d+ Alley \d+", 1),
    "sd-pci-major-2023": (PMP, r"Prime \d+ Major (\d+) Collector", 1),
    "sd-pci-collector-2023": (PMP, r"Major \d+ Collector (\d+) Local", 1),
    "sd-pci-local-2023": (PMP, r"Collector \d+ Local (\d+) Residential", 1),
    "sd-pci-residential-2023": (PMP, r"Local \d+ Residential (\d+) Alley", 1),
    "sd-pci-alley-2023": (PMP, r"Residential \d+ Alley (\d+)", 1),
    "sd-district-pci-lowest-2023": (PMP, r"ranged from a PCI of (\d+) \(CD 2\)", 1),
    "sd-district-pci-highest-2023": (PMP, r"\(CD 2\) to (\d+) \(CD 5\)", 1),
    "sd-network-pci-2011": (PMP, r"in 2011 the City.s overall PCI was (\d+)", 1),
    "sd-network-pci-2016": (PMP, r"in 2016 it had increased to (\d+)", 1),
    "sd-share-poor-or-worse-2023": (PMP, r"nearly (\d+)% of the City's street network has a PCI of 54", 1),
    "sd-network-lane-miles": (PMP, r"The ([\d,]+) lane miles of roadway in the City", 1),
    "sd-maintenance-allocation-fy2024": (PMP, r"In FY 2024, the City allocated \$([\d.]+)M and", 1),
    "sd-rehabilitation-allocation-fy2024": (PMP, r"allocated \$[\d.]+M and \$([\d.]+)M for roadway maintenance and rehabilitation", 1),
    "sd-inhouse-rehab-lane-miles-fy2025": (UPD, r"completed approximately (\d+) lane miles of curb-to-curb", 1),
    "sd-inhouse-cost-per-lane-mile-fy2025": (UPD, r"teams was approximately \$([\d.]+)\s*million per mile", 1),
    "sd-contractor-cost-per-lane-mile-fy2025": (UPD, r"compared to approximately \$([\d.]+) million per\s*mile", 1),
    "sd-pci-goal-current": (UPD, r"goal of maintaining an average PCI of (\d+)", 1),
    "sd-pci-goal-original": (UPD, r"Pavement Condition Index \(PCI\) of (\d+)\. It also introduced", 1),
    "sd-annual-need-pci70-fy2026": (UPD, r"annual funding level required was approximately \$(\d+)\s*million", 1),
    "sd-funding-share-of-need-fy2026": (UPD, r"The FY26 allocation therefore represents (\d+)%", 1),
    "sd-funding-share-of-need-fy2025": (UPD, r"FY25: The City allocated only (\d+)%", 1),
    "sd-need-10yr-pci65": (UPD, r"maintain the PCI of 65 over the next decade, the 10-year financial need is \$([\d.]+)B", 1),
    "sd-gap-10yr-pci65": (UPD, r"the 10-year financial need is \$[\d.]+B, with a funding gap of \$([\d.]+)B, as shown in Table 4-2", 1),
    "sd-need-10yr-pci70": (UPD, r"Over the next 10 years, the financial need is \$([\d.]+)B", 1),
    "sd-gap-10yr-pci70": (UPD, r"funding gap of \$([\d.]+)B to reach a PCI of 70", 1),
    "sd-equity-paving-goal": (UPD, r"selecting at least (\d+)% of streets for paving within communities with equity needs", 1),
    "sd-equity-streets-selected-fy2025": (UPD, r"In FY25, (\d+)% of streets were selected", 1),
    "sd-pothole-reports-responded": (UPD, r"responds to (\d+)% of Get It Done", 1),
    "sd-pothole-repairs-proactive-oct-2025": (UPD, r"approximately (\d+)% of pothole repairs were proactively", 1),
    "sd-pothole-completions-equity-q1-fy2026": (UPD, r"approximately (\d+)% of completed pothole service", 1),
    "sd-pci-equity-communities-2023": (IBA, r"the PCI for roads in this category was (\d+) in the condition assessment", 1),
    "sd-deferred-maintenance-backlog-2024": (AUD, r"estimated at over \$([\d.]+) billion", 1),
    "sd-unimproved-streets-miles-2024": (AUD, r"currently has (\d+) miles of unimproved streets", 1),
    "sd-unimproved-alleys-miles-2024": (AUD, r"streets and (\d+) miles of unimproved alleys", 1),
    "sd-share-allocated-funds-spent": (AUD, r"only spent (\d+) percent of the funds", 1),
    "sd-repair-mileage-goal-share-max": (AUD, r"only completed (\d+) percent or less of the street repair mileage goals", 1),
    "sd-condition-assessment-request-fy2020": (AUD, r"requested \$([\d,]+) for a condition assessment in FY2020", 1),
    "sd-pothole-requests-fy2023": (REV, r"submitted over ([\d,]+) Get It Done requests for pothole repairs", 1),
    "sd-pothole-program-budget": (REV, r"\$([\d.]+) million budget", 1),
    "sd-pothole-liability-payouts-since-2018": (REV, r"road defects .{0,160}?totaled approximately \$(\d+) million", 1),
    "sd-pothole-crew-goal-per-workday": (REV, r"internal crew goal to respond to (\d+) pothole requests per workday", 1),
    "sd-patch-trucks-all-available-workdays": (REV, r"all nine patch trucks available for only (\d+) out of 200", 1),
}


def derive(t, cid):
    if cid in SIMPLE:
        src, pat, g = SIMPLE[cid]
        j = t.joined(src)
        if "san diego" not in j.lower():
            return None, f"{src} does not name San Diego"
        return n(re.search(pat, j, re.S).group(g)), f"pdftotext -raw text: /{pat[:48]}/"
    if cid == "sd-network-pci-2023":
        j = t.joined(PMP)
        a = int(re.search(r"overall network PCI score was (\d+) at the time of the survey", j).group(1))
        b = int(re.search(r"weighted average PCI of (\d+)", j).group(1))
        return (a if a == b else None), "raw text: executive summary and section 2.2.1 agree"
    if cid.startswith("sd-share-") and cid.endswith("-2023") and cid[9:-5] in BANDS:
        m = re.search(r"Condition Assessment (\d+)% (\d+)% (\d+)% (\d+)% (\d+)% (\d+)% (\d+)%", t.joined(IBA))
        vals = [int(x) for x in m.groups()]
        if sum(vals) != 100:
            return None, f"bands sum to {sum(vals)}"
        return vals[BANDS.index(cid[9:-5])], "raw text: IBA condition assessment row, seven bands summing to 100"
    j = t.joined(UPD)
    if cid in ("sd-total-lane-miles-fy2025", "sd-maintenance-lane-miles-fy2025", "sd-rehabilitation-lane-miles-fy2025"):
        m = re.search(r"\((\d+) lane miles of maintenance and (\d+) lane miles of rehabilitation\)", j)
        mnt, reh = int(m.group(1)), int(m.group(2))
        if not re.search(rf"with {mnt + reh} lane miles of pavement maintenance and rehabilitation completed", j):
            return None, "parts do not add to the printed total"
        got = {"total": mnt + reh, "maintenance": mnt, "rehabilitation": reh}[cid.split("-")[1]]
        return got, "raw text: maintenance and rehabilitation parts, their sum equal to the printed total"
    if cid.startswith("sd-paving-funding-"):
        m = re.search(r"allocated \$(\d+) million for pavement maintenance and \$(\d+) million\s*for rehabilitation, a total of "
                      r"\$(\d+) million", j)
        mnt, reh, tot = (int(x) for x in m.groups())
        if mnt + reh != tot:
            return None, "funding parts do not add up"
        return {"total": tot, "maintenance": mnt, "rehabilitation": reh}[cid.split("-")[3]], "raw text: parts and total agree"
    if cid == "sd-lane-mile-goal-fy2026":
        m = re.search(r"completion of (\d+) lane\s*miles of pavement maintenance and (\d+) lane\s*miles of pavement rehabilitation "
                      r"via contractors, and (\d+) lane miles", j)
        return sum(int(x) for x in m.groups()), "raw text: sum of the three goal parts"
    if cid == "sd-known-funding-10yr-fy2027-2036":
        vals = re.findall(r"\$([\d.]+)B \(Anticipated\)", j)
        return (float(vals[0]) if vals and len(set(vals)) == 1 else None), f"raw text: Anticipated column in {len(vals)} tables"
    if cid == "sd-assessment-cycle-years":
        w = re.search(r"conducted on a (\w+)-year cycle", j).group(1)
        return {"four": 4}.get(w), f"raw text: {w}-year cycle"
    if cid == "sd-unimproved-streets-goal":
        w = re.search(r"improve (\w+) unimproved streets per year", j).group(1)
        return {"two": 2}.get(w), f"raw text: {w} unimproved streets per year"
    if cid == "sd-potholes-filled-per-year":
        m = re.search(r"filling an average of ([\d,]+).([\d,]+) potholes annually", t.joined(REV))
        return f"{m.group(1)}-{m.group(2)}", "raw text: filling an average of A-B potholes annually"
    if cid == "sd-gid-reports-since-launch":
        m = re.search(r"more than (\d+) million reports since it launched in 2016", t.joined(TIPS))
        return int(m.group(1)), "html.parser text"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

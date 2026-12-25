#!/usr/bin/env python3
"""Assess behavior for Sacramento: re-derive every claim from its archive by a second path.

Extract read the two pavement condition reports as layout and reading-order text and matched the
sentences that state each figure. This script reads them as `pdftotext -raw` lines joined into one
string and, wherever the report states a figure twice, takes it from the other statement: the network
PCI from the funding scenario built to hold it, the 2022 PCI from the 2025 report's look back, the 2022
backlog from the scenario that starts from it, and the share in Poor or Very Poor condition from the
complement of the share in better condition stated in the conclusions. The news item is read through
the HTML parser and its total re-derived as the sum of the district totals.

Kept provisional, with the reason: the 2020 PCI (restated secondhand), the projected 2034 backlog (a
model projection), the rounded averages of potholes filled and the average since 2011 (no years
given), and the district range (the district maps do not extract cleanly enough to confirm it).

Usage: python3 -I scripts/assess_sacramento.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "sacramento"
R25 = "sac-pcr-2025"
R22 = "sac-pavement-update-2022"
NEWS = "sac-cityexpress-7700"
AVERAGE = "a rounded average stated in the report, with no years or counting method given"
JUDGMENT = {
    "sac-network-pci-2020": "restated in the 2022 report; the 2020 report itself was not archived",
    "sac-backlog-projected-2034": "a model projection under the current funding scenario, not a measurement",
    "sac-potholes-filled-average-2025": AVERAGE,
    "sac-potholes-filled-average-2022": AVERAGE,
    "sac-lane-miles-treated-average-since-2011": "the report does not say which year the average runs to",
    "sac-district-pci-highest-2025": "stated once in the text; the district map boxes do not extract cleanly "
                                     "enough to confirm it",
    "sac-district-pci-lowest-2025": "stated once in the text; the district map boxes do not extract cleanly "
                                    "enough to confirm it",
}


def one(text, pattern, cast=int):
    m = re.search(pattern, text)
    if not m:
        raise ValueError(pattern)
    g = m.groups()
    vals = [cast(x.replace(",", "")) for x in g]
    return vals[0] if len(vals) == 1 else vals


def derive(t, cid):
    a, b = t.joined(R25), t.joined(R22)
    if cid == "sac-network-pci-2025":
        x = one(a, r"keeping the PCI at (\d+) will require")
        y = one(a, r"Scenario 2: Maintain Current Condition \(PCI = (\d+)\)")
        return (x, "raw: 'keeping the PCI at N', matching the scenario 2 heading") if x == y else (None, f"{x} != {y}")
    if cid == "sac-network-pci-2022":
        x = one(b, r"deteriorated slightly to (\d+)")
        y = one(a, r"\(August 2022\), a network PCI of (\d+)")
        return (x, "raw 2022 conclusions, matching the 2025 report's look back") if x == y else (None, f"{x} != {y}")
    if cid == "sac-network-pci-2020":
        return one(b, r"\(August 2020\), a network PCI of (\d+)"), "raw 2022 conclusions"
    m = re.fullmatch(r"sac-pci-(arterial|collector|residential)-(2025|2022)", cid)
    if m:
        vals = one(a if m.group(2) == "2025" else b,
                   r"PCI \((\d+)\) than collectors \((\d+)\) and residential streets \((\d+)\)")
        return vals[("arterial", "collector", "residential").index(m.group(1))], "raw functional class sentence"
    m = re.fullmatch(r"sac-share-poor-or-worse-(2025|2022)", cid)
    if m:
        txt = a if m.group(1) == "2025" else b
        better = one(txt, r"Approximately (\d+) percent of the streets currently fall")
        stated = one(txt, r"remaining (\d+) percent in \"Poor\" to \"Very Poor\"")
        if 100 - better != stated:
            return None, f"100 - {better} != {stated}"
        return 100 - better, f"raw conclusions: 100 minus {better} percent in Excellent/Good or Fair"
    if cid in ("sac-district-pci-highest-2025", "sac-district-pci-lowest-2025"):
        hi, lo = one(a, r"highest PCI \((\d+)\), and District 6 has the lowest PCI \((\d+)\)")
        return (hi if "highest" in cid else lo), "raw district sentence"
    if cid in ("sac-pci-disadvantaged-2025", "sac-pci-other-areas-2025"):
        d, o = one(a, r"average PCI of (\d+)\. The remaining two-thirds of the network has an average PCI of (\d+)")
        return (d if "disadvantaged" in cid else o), "raw disadvantaged areas sentence"
    if cid == "sac-pci-goal":
        return one(a, r"Improve Conditions to a State of Good Repair \(PCI = (\d+)\)"), "raw scenario 3 heading"
    if cid == "sac-backlog-2025":
        x = one(a, r"backlog is approximately \$([\d.]+) million", float)
        r = one(a, r"current unfunded backlog \(\$(\d+) million\) will triple")
        return (x, f"raw section 6.4, rounding to scenario 1's {r} million") if round(x) == r else (None, f"{x} vs {r}")
    if cid == "sac-backlog-2022":
        return one(b, r"backlog would decrease from \$(\d+) million"), "raw 2022 scenario 3 starting backlog"
    if cid == "sac-paving-funding-2025":
        rmra, other = one(a, r"\$([\d.]+) million annually in RMRA funding and \$([\d.]+) million", float)
        stated = one(a, r"average of \$([\d.]+) million/year", float)
        s = round(rmra + other, 1)
        return (s, f"raw scenario 1: {rmra} + {other}") if s == stated else (None, f"{s} != {stated}")
    if cid == "sac-need-hold-pci-2025":
        return one(a, r"equates to \$([\d.]+) million per year", float), "raw scenario 2 per-year figure"
    if cid == "sac-need-good-repair-2025":
        total = one(a, r"would require \$([\d,]+) million over")
        return round(total / 10, 1), f"raw scenario 3 ten-year total {total:,} divided by ten"
    if cid == "sac-need-good-repair-2022":
        return one(b, r"needs at least \$([\d.]+) million per year", float), "raw 2022 conclusions callout"
    if cid == "sac-backlog-projected-2034":
        return one(a, r"triple to \$([\d.]+) billion by 2034", float), "raw conclusions"
    if cid == "sac-potholes-filled-average-2025":
        return one(a, r"City fills ([\d,]+) potholes"), "raw section 4"
    if cid == "sac-potholes-filled-average-2022":
        return one(b, r"City fills ([\d,]+) potholes"), "raw 2022 section 4"
    if cid == "sac-lane-miles-treated-2022-2024":
        return one(a, r"Between 2022 and 2024, a total of (\d+) lane miles"), "raw section 4"
    if cid == "sac-lane-miles-treated-average-2008-2010":
        total = one(a, r"totaling (\d+) lane-miles")
        return round(total / 3), f"raw section 4: three-year total {total} divided by three"
    if cid == "sac-lane-miles-treated-average-since-2011":
        return one(a, r"dropped to an average of (\d+) lane-miles per year"), "raw section 4"
    if cid == "sac-ada-funds-share":
        return one(a, r"least (\d+) percent of its annual transportation funds"), "raw section 5"
    if cid == "sac-pothole-blitz-2026":
        n = t.joined(NEWS)
        parts = [int(x.replace(",", "")) for x in re.findall(r"District \d: ([\d,]+)", n)[:8]]
        return sum(parts), f"parsed HTML: sum of the eight district totals {parts}"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

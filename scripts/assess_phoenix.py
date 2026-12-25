#!/usr/bin/env python3
"""Assess behavior for Phoenix: re-derive every claim from its archive by a second path.

Extract read the three Street Transportation Department pages as flattened text with one pattern per figure,
from the pavement maintenance page first. This script reads each page through the HTML parser, finds the
line that carries each figure, and takes the figure from the page the claim does not cite where the claim
names a repeat (the preservation page for the network size and the budget paragraphs, the pavement page's
teaser for the accelerated program), then checks that it equals the cited page's.

The typical budget before Transportation 2050 stays provisional, since the department names no years or
budget documents for it, and so does the Transportation 2050 allocation, a rounded figure ("nearly") over
the life of the tax.

Usage: python3 -I scripts/assess_phoenix.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "phoenix"
PAVE = "phx-pavement"
PRES = "phx-preservation-program"
ACC = "phx-accelerated-maintenance"
JUDGMENT = {
    "phx-street-maintenance-budget-pre-t2050": "a typical range the department states with no years or budget documents",
    "phx-t2050-street-allocation": "a rounded planned allocation ('nearly') over the 35-year life of the tax",
}


def both(t, needle, pattern):
    """The figure groups from the line carrying `needle` on the preservation and pavement pages, which must agree."""
    got = [re.search(pattern, t.line_with(sid, needle)).groups() for sid in (PRES, PAVE)]
    if got[0] != got[1]:
        raise ValueError(f"pages disagree: {got}")
    return got[0]


def derive(t, cid):
    if cid == "phx-street-network-miles":
        vals = {int(re.search(r"more than ([\d,]+) miles", t.line_with(s, "miles of public streets")).group(1).replace(",", ""))
                for s in (PAVE, PRES, ACC)}
        return (vals.pop(), "parsed opening line on all three pages, which agree") if len(vals) == 1 else (None, f"pages differ {vals}")
    if cid == "phx-street-maintenance-budget-fy2027-2031":
        g = both(t, "is programmed to include", r"fiscal years (\d{4}) through (\d{4}) is programmed to include \$(\d+) million")
        return int(g[2]), f"Program Budget line on the preservation page, FY{g[0]}-FY{g[1]}, equal on the pavement page"
    if cid == "phx-street-maintenance-budget-pre-t2050":
        g = both(t, "typically between", r"typically between \$(\d+) - \$(\d+) million")
        return f"{g[0]} to {g[1]}", "line beginning 'Prior to the voter' on the preservation page, equal on the pavement page"
    if cid == "phx-t2050-street-allocation":
        g = both(t, "Through T2050 nearly", r"nearly \$(\d+) billion")
        return int(g[0]), "line beginning 'Through T2050' on the preservation page, equal on the pavement page"
    if cid == "phx-accelerated-program":
        a = int(re.search(r"approved \$(\d+) million", t.line_with(ACC, "approved $")).group(1))
        b = int(re.search(r"This \$(\d+) million program", t.line_with(PAVE, "million program includes")).group(1))
        return (a, f"parsed line on the accelerated page, equal to the pavement page teaser ({b})") if a == b else (None, f"{a} vs {b}")
    if cid == "phx-pci-scale":
        g = both(t, "pavement condition index (PCI) rating", r"measured (\d+)-(\d+) \(worst to excellent\)")
        return f"{g[0]} to {g[1]}", "PCI sentence on the preservation page, equal on the pavement page"
    if cid == "phx-asphalt-life-target":
        g = both(t, "life cycle of asphalt", r"life cycle of asphalt (\d+)-(\d+) years")
        return f"{g[0]} to {g[1]}", "Pavement Life line on the preservation page, equal on the pavement page"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

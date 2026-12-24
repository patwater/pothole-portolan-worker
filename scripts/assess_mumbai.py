#!/usr/bin/env python3
"""Assess behavior for Mumbai: re-derive every claim from its archive by a second path.

Extract read each press article through a regex-stripped, whitespace-collapsed text. This script
reads them through html.parser, one text node per line, finds the line that carries each figure and
reads it with a short pattern of its own. Where an article prints the same paragraph twice (lead and
body), the first line that holds the figure is used. The sums the extract script checked (valid
complaints as the total less exclusions, resolved plus pending as the total, the concretisation
project's roads) are checked again here from the second reading.

Every claim is the press reporting BMC data or officials, with no BMC document archived, so every
claim that re-derives is kept provisional.

Usage: python3 -I scripts/assess_mumbai.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "mumbai"
PRESS = "a figure reported by the press from BMC data or officials, with no BMC document archived"
IDS = ["mum-quickfix-complaints-2025", "mum-quickfix-resolved-2025", "mum-app-complaints-2024", "mum-repair-standard-hours",
       "mum-citizen-complaints-jun-jul-2025", "mum-engineer-potholes-jun-jul-2025",
       "mum-citizen-complaints-resolved-jun-jul-2025", "mum-engineer-potholes-resolved-jun-jul-2025",
       "mum-complaints-jun-aug2-2025", "mum-complaints-same-period-2024", "mum-mastic-tonnes-2024",
       "mum-mastic-cookers-peak-2024", "mum-mastic-cookers-peak-2025", "mum-complaints-jun-aug19-2025",
       "mum-valid-complaints-jun-aug19-2025", "mum-complaints-resolved-jun-aug19-2025", "mum-complaints-pending-aug19-2025",
       "mum-road-network-km", "mum-concretised-km-2025", "mum-concretised-km-2024", "mum-concretisation-roads-completed-2026",
       "mum-concretisation-project-km"]
JUDGMENT = {cid: PRESS for cid in IDS}
JUDGMENT["mum-app-complaints-2024"] = PRESS + ", attributed by the article only to 'reports'"
JUDGMENT["mum-complaints-same-period-2024"] = PRESS + ", and rounded"
for _cid in ("mum-citizen-complaints-jun-jul-2025", "mum-engineer-potholes-jun-jul-2025"):
    JUDGMENT[_cid] = PRESS + ", and the article's total differs from the sum of its parts by seven"


def i(s):
    return int(s.replace(",", ""))


def grab(t, sid, needle, pattern, group=1):
    ln = t.line_with(sid, needle)
    return re.search(pattern, ln).group(group)


def derive(t, cid):
    J17, J19, A2, A20 = "fpj-quickfix-64pct", "fpj-live-dashboard", "fpj-7600-complaints-sward", "fpj-10000-complaints"
    J26, PTI = "fpj-repair-cost-89-42", "theprint-hc-potholes"
    if cid in ("mum-quickfix-complaints-2025", "mum-quickfix-resolved-2025"):
        g = 1 if cid.endswith("complaints-2025") else 2
        return i(grab(t, J17, "Since the app's launch", r"total of ([\d,]+) pothole-related complaints.*?with ([\d,]+) complaints "
                      r"resolved", g)), "html.parser line: a total of N ... with M complaints resolved"
    if cid == "mum-app-complaints-2024":
        return i(grab(t, J17, "Last monsoon, till mid-July", r"received only (\d+)")), "html.parser line: received only N"
    if cid == "mum-repair-standard-hours":
        return i(grab(t, J17, "hours to address", r"has (\d+) hours")), "html.parser line: has N hours to address"
    if cid in ("mum-citizen-complaints-jun-jul-2025", "mum-engineer-potholes-jun-jul-2025"):
        ln = t.line_with(J19, "complaints raised by citizens and")
        m = re.search(r"([\d,]+) complaints raised by citizens and ([\d,]+) identified by road engineers", ln)
        return i(m.group(1 if "citizen" in cid else 2)), "html.parser line: N complaints raised by citizens and M identified"
    if cid in ("mum-citizen-complaints-resolved-jun-jul-2025", "mum-engineer-potholes-resolved-jun-jul-2025"):
        ln = t.line_with(J19, "engineer-detected potholes and")
        m = re.search(r"([\d,]+) engineer-detected potholes and ([\d,]+) citizen complaints", ln)
        return i(m.group(2 if "citizen" in cid else 1)), "html.parser line: N engineer-detected potholes and M citizen complaints"
    if cid == "mum-complaints-jun-aug2-2025":
        return i(grab(t, A2, "complaints recorded on the BMC", r"([\d,]+) complaints recorded")), "html.parser line: N complaints recorded"
    if cid == "mum-complaints-same-period-2024":
        return i(grab(t, A2, "the same period last year", r"saw ([\d,]+) complaints")), "html.parser line: the same period last year saw N"
    if cid == "mum-mastic-tonnes-2024":
        return i(grab(t, A2, "metric tonnes of mastic", r"around ([\d,]+) metric tonnes")), "html.parser line: around N metric tonnes"
    if cid.startswith("mum-mastic-cookers-peak-"):
        ln = t.line_with(A2, "daily peak of")
        m = re.search(r"peak of (\d+) in 2024 compared to just (\d+)", ln)
        return int(m.group(1 if cid.endswith("2024") else 2)), "html.parser line: peak of N in 2024 compared to just M"
    if cid in ("mum-complaints-jun-aug19-2025", "mum-valid-complaints-jun-aug19-2025",
               "mum-complaints-resolved-jun-aug19-2025", "mum-complaints-pending-aug19-2025"):
        tot = i(grab(t, A20, "Between June 1 and August 19", r"received ([\d,]+) complaints"))
        ln = t.line_with(A20, "were found to be invalid")
        inv, unrel, other = (i(x) for x in re.search(
            r"([\d,]+) were found to be invalid, ([\d,]+) were unrelated to potholes, ([\d,]+) fell under", ln).groups())
        valid = i(re.search(r"Out of ([\d,]+) valid", ln).group(1))
        res, pend = (i(x) for x in re.search(r"resolved ([\d,]+) complaints, while ([\d,]+) remain pending",
                                             t.line_with(A20, "remain pending")).groups())
        if tot - inv - unrel - other != valid or res + pend != tot:
            return None, "the article's breakdown does not add up on the second reading"
        got = {"mum-complaints-jun-aug19-2025": tot, "mum-valid-complaints-jun-aug19-2025": valid,
               "mum-complaints-resolved-jun-aug19-2025": res, "mum-complaints-pending-aug19-2025": pend}[cid]
        return got, "html.parser lines, with the total less exclusions equal to the valid count and resolved plus pending equal to the total"
    if cid in ("mum-road-network-km", "mum-concretised-km-2025"):
        ln = t.line_with(A20, "km road network")
        m = re.search(r"Mumbai's ([\d,]+) km road network, ([\d,]+) km", ln.replace("’", "'"))
        return i(m.group(1 if cid == "mum-road-network-km" else 2)), "html.parser line: Of Mumbai's N km road network, M km"
    if cid == "mum-concretised-km-2024":
        return i(grab(t, PTI, "km roads have been concretised", r"([\d,]+) km roads have been concretised")), \
            "html.parser line: N km roads have been concretised"
    if cid in ("mum-concretisation-roads-completed-2026", "mum-concretisation-project-km"):
        ln = t.line_with(J26, "identified for upgrading")
        m = re.search(r"Of the ([\d,]+) roads spanning ([\d.]+) km.*?completed on ([\d,]+) roads, while (\d+) are.*?remaining (\d+)", ln)
        roads, km, comp, prog, rest = m.groups()
        if i(comp) + i(prog) + i(rest) != i(roads):
            return None, "project roads do not sum on the second reading"
        return (i(comp), "html.parser line: completed on N roads, with the parts summing to the project") \
            if cid.endswith("completed-2026") else (float(km), "html.parser line: roads spanning N km")
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

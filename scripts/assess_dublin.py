#!/usr/bin/env python3
"""Assess behavior for Dublin: re-derive every claim from its archive by a second path.

Extract matched each NOAC indicator's full label in whitespace-collapsed layout text. This script
reads the `pdftotext -raw` lines instead, finds each indicator by its code alone (for example
"B. (b.1)") and takes the value that ends the line after it, then checks independently that each
road class's four PSCI bands add up to its share rated. The narrative figures and the 2025 service
delivery table are read from the raw lines the same way, by their opening words.

Usage: python3 -I scripts/assess_dublin.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "dublin"
AR = "dcc-annual-report-2024"
SD = "dcc-service-delivery-progress-2025"
LETTER = {"primary": "b", "secondary": "c", "tertiary": "d"}
BAND = {"1to4": "1", "5to6": "2", "7to8": "3", "9to10": "4"}

JUDGMENT = {
    "dub-requests-resolved-2024": "a lower bound ('over') that mixes enquiries with service requests",
    "dub-defects-made-safe-2024": "a lower bound ('over')",
    "dub-carriageway-upgraded-km-2024": "approximate, and the same report expected about 35 km earlier in the year",
    "dub-footpath-upgraded-km-2024": "approximate",
    "dub-carriageway-planned-km-2024": "an expectation the year-end figures do not bear out, unexplained in the report",
    "dub-critical-defects-24h-2024": "critical defects are not defined and no target is stated",
    "dub-local-tertiary-psci-1to4-2024": "only 10.88 percent of the class was rated, over 60 months",
    "dub-local-tertiary-psci-5to6-2024": "only 10.88 percent of the class was rated, over 60 months",
    "dub-local-tertiary-psci-7to8-2024": "only 10.88 percent of the class was rated, over 60 months",
    "dub-local-tertiary-psci-9to10-2024": "only 10.88 percent of the class was rated, over 60 months",
    "dub-roads-service-requests-resolved-2025": "requests resolved in the year need not be those recorded in it",
}


def value_after(lines, code):
    """The number that ends the first or second line from the line starting with `code`."""
    i = next(k for k, ln in enumerate(lines) if ln.startswith(code))
    for ln in lines[i:i + 3]:
        m = re.search(r"(€?[\d,]+(?:\.\d+)?) ?(%|km)?$", ln)
        if m and (m.group(2) or m.group(1).startswith("€")):
            return m.group(1).lstrip("€").replace(",", "")
    raise ValueError(f"no value after {code}")


def n(s):
    return int(s) if re.fullmatch(r"\d+", s) else float(s)


def derive(t, cid):
    ar = t.lines(AR)
    m = re.fullmatch(r"dub-local-(primary|secondary|tertiary)-psci-(rated|1to4|5to6|7to8|9to10)-2024", cid)
    if m:
        letter = LETTER[m.group(1)]
        rated = float(value_after(ar, f"A. ({letter})"))
        bands = [float(value_after(ar, f"B. ({letter}.{k})")) for k in "1234"]
        if abs(sum(bands) - rated) > 0.011:
            return None, f"bands {bands} do not sum to the share rated {rated}"
        got = rated if m.group(2) == "rated" else bands[int(BAND[m.group(2)]) - 1]
        return n(f"{got:g}"), "raw lines: value after the indicator code, bands summed to the share rated"
    m = re.fullmatch(r"dub-(regional|local)-road-(strengthened|resealed)-km-2024", cid)
    if m:
        code = {("regional", "strengthened"): "A.1", ("regional", "resealed"): "B.1",
                ("local", "strengthened"): "C.1", ("local", "resealed"): "D.1"}[m.groups()]
        ln = next(x for x in ar if x.startswith(f"{code} Kilometres of {m.group(1)} road {m.group(2)}"))
        return float(re.search(r"([\d.]+) km$", ln).group(1)), f"raw line {code}"
    j = t.joined(AR)
    if cid in ("dub-requests-resolved-2024", "dub-defects-made-safe-2024"):
        mm = re.search(r"over ([\d,]+) customer enquiries and service requests were resolved and over ([\d,]+) defects", j)
        return int(mm.group(1 if "requests" in cid else 2).replace(",", "")), "raw lines: 'over N customer enquiries ... over M defects'"
    if cid == "dub-critical-defects-24h-2024":
        return float(re.search(r"on average ([\d.]+)% of critical defects", j).group(1)), "raw line"
    if cid in ("dub-carriageway-upgraded-km-2024", "dub-footpath-upgraded-km-2024"):
        mm = re.search(r"upgrading of approximately (\d+)km of carriageway and (\d+)km of footpaths", j)
        return int(mm.group(1 if "carriageway" in cid else 2)), "raw lines: works programme highlight"
    if cid == "dub-carriageway-planned-km-2024":
        return int(re.search(r"This will achieve approximately (\d+)km of carriageway", j).group(1)), "raw lines: objective 4.5.1"
    sd = t.lines(SD)
    m = re.fullmatch(r"dub-(roads-service-requests-recorded|roads-service-requests-resolved|defects-made-safe)-2025", cid)
    if m:
        start = {"roads-service-requests-recorded": "Total number of service requests recorded",
                 "roads-service-requests-resolved": "Total number of service requests resolved",
                 "defects-made-safe": "Total number of defects repaired and/or"}[m.group(1)]
        i = next(k for k, ln in enumerate(sd) if ln.startswith(start))
        row = next(ln for ln in sd[i:i + 3] if "Total for 2025:" in ln)
        h1, h2, tot = (int(x.replace(",", "")) for x in re.search(r"([\d,]+) ([\d,]+) Total for 2025: ([\d,]+)", row).groups())
        if h1 + h2 != tot:
            return None, "halves do not sum to the total"
        return tot, "raw lines: 'H1 H2 Total for 2025: T', halves summed"
    if cid.startswith("dub-priority-1-within-24h-2025"):
        i = next(k for k, ln in enumerate(sd) if ln.startswith("Percentage of Priority 1 service requests"))
        row = next(ln for ln in sd[i:i + 5] if re.fullmatch(r"[\d.]+% [\d.]+%", ln))
        h1, h2 = (n(x.rstrip("%")) for x in row.split())
        return (h1 if cid.endswith("h1") else h2), "raw lines: the two half-year percentages under the indicator"
    if cid == "dub-carriageway-target-km-2025":
        return int(re.search(r"upgrade c\. (\d+)km of carriageways", t.joined(SD)).group(1)), "raw lines: target column"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

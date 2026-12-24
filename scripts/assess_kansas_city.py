#!/usr/bin/env python3
"""Assess behavior for Kansas City: re-derive every claim from its archive by a second path.

Extract parsed the Socrata count response with the json module. This script reads the same archive
as text and takes the count with a regular expression, and it checks the dataset's name and city
in the 2022 chart through html.parser text rather than Extract's regex over the raw page.

Usage: python3 -I scripts/assess_kansas_city.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "kansas-city"
JUDGMENT = {
    "kc-pothole-tracker-2022-rows": "a row count taken without reading the dataset's columns, so whether every row is "
                                    "one 2022 request is not confirmed",
}


def derive(t, cid):
    if cid == "kc-pothole-tracker-2022-rows":
        chart = t.joined("kc-2022-complaints-chart")
        if "2022 Kansas City pothole complaints resolved" not in chart or "Open Data KC" not in chart:
            return None, "the chart no longer names Kansas City and Open Data KC"
        raw = (t.root / t.sources["kc-pothole-tracker-2022-count"]["archive"]).read_text(encoding="utf-8")
        m = re.fullmatch(r'\s*\[\s*\{\s*"count"\s*:\s*"(\d+)"\s*\}\s*\]\s*', raw)
        return (int(m.group(1)) if m else None), "regex on the archived count response; chart text via html.parser"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

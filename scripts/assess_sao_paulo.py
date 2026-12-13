#!/usr/bin/env python3
"""Assess behavior for São Paulo: re-derive every claim from its archive by a second path.

Extract read the Ouvidoria reports as whitespace-collapsed text and matched each year-on-year pair
with a pattern fitted to that month's layout. This script reads the `pdftotext -layout` lines one
by one: it finds the comparison chart's line for "Buraco e Pavimentação" and takes the two figures
printed on it (or, for August, on the line below, where the chart wraps), and where the report's
narrative gives the year-on-year change in percent, it checks the pair against that too. The news
pages are read through html.parser lines rather than the regex-stripped text Extract used.

Usage: python3 -I scripts/assess_sao_paulo.py [--root DIR] [--dry-run]
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "sao-paulo"
JUDGMENT = {
    "sp-156-calls-per-day-2022": "a rounded figure from a news release, covering every service",
    "sp-pothole-requests-open-2019": "a rounded figure from a news release",
    "sp-pothole-drive-goal-per-day-2019": "a goal stated in a news release, with no result reported",
    "sp-pothole-operations-2019-q1": "from a news release that does not define an operation",
    "sp-potholes-repaired-2018": "from a news release, not an annual report",
    "sp-tcm-pothole-sites-inspected-2023": "a press account of the inspection, not the TCM's own report",
    "sp-resurfacing-goal-2024": "a press account of the mayor's goal",
}
OGM = {"aug": "sp-ouvidoria-ago25", "sep": "sp-ouvidoria-set", "mar": "sp-ouvidoria-mar26"}
LAST_YEAR = {"aug": 2024, "sep": 2025, "mar": 2025}
YOY = {"sep": r"[\"“]Buraco e Pavimentação[\"”] \(\+([\d,]+)%\)"}


def layout_lines(root, sources, source_id):
    path = Path(root) / sources[source_id]["archive"]
    out = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True, check=True).stdout
    return [ln for ln in out.splitlines() if ln.strip()]


def ogm_pair(t, label):
    ls = layout_lines(t.root, t.sources, OGM[label])
    for i, ln in enumerate(ls):
        if "Buraco e Pavimentação" not in ln:
            continue
        here = re.findall(r"Buraco e Pavimentação\s+(\d+)\s+(\d+)(?!\S)", ln)
        if here:
            return tuple(int(x) for x in here[0]), f"layout line {i}: label followed by both figures"
        if "Processo Administrativo" in ln and re.fullmatch(r"\s*(\d+)\s+(\d+)\s*", ls[i + 1]):
            return tuple(int(x) for x in ls[i + 1].split()), f"layout lines {i}-{i + 1}: chart wraps after the label"
    return None, "no comparison line found"


def derive(t, cid):
    m = re.fullmatch(r"sp-ouvidoria-buraco-(\d{4})-(\w+)", cid)
    if m:
        year, label = int(m.group(1)), m.group(2)
        pair, how = ogm_pair(t, label)
        if pair is None:
            return None, how
        prev, cur = pair
        if label in YOY:
            pct = float(re.search(YOY[label], t.joined(OGM[label])).group(1).replace(",", "."))
            if abs((cur / prev - 1) * 100 - pct) > 0.1:
                return None, f"pair {prev}/{cur} disagrees with the narrative's +{pct}%"
            how += f"; agrees with the narrative's +{pct}%"
        return (prev if year == LAST_YEAR[label] else cur), how
    if cid == "sp-156-calls-per-day-2022":
        ln = t.line_with("sp-156-volume", "ligações e")
        return int(re.search(r"cerca de (\d+) mil ligações", ln).group(1)) * 1000, "html.parser line: cerca de N mil ligações"
    mut = "sp-mutirao-tapa-buraco"
    if cid == "sp-pothole-requests-open-2019":
        ln = t.line_with(mut, "mil solicitações")
        return int(re.search(r"registro de (\d+) mil solicitações", ln).group(1)) * 1000, "html.parser line"
    if cid == "sp-pothole-drive-goal-per-day-2019":
        ln = t.line_with(mut, "sejam tapados por dia")
        word = re.search(r"que (\S+) buracos sejam tapados por dia", ln).group(1)
        return {"mil": 1000}.get(word), f"html.parser line: {word} buracos por dia"
    if cid == "sp-pothole-operations-2019-q1":
        ln = t.line_with(mut, "trimestre")
        return int(re.search(r"realizou ([\d.]+) operações", ln).group(1).replace(".", "")), "html.parser line"
    if cid == "sp-potholes-repaired-2018":
        ln = t.line_with(mut, "sanados")
        return int(re.search(r"sanados ([\d.]+) buracos", ln).group(1).replace(".", "")), "html.parser line"
    press = "sp-tcm-recapeamento-press"
    if cid == "sp-tcm-pothole-sites-inspected-2023":
        ln = t.line_with(press, "auditores do TCM visitaram")
        return int(re.search(r"mais de (\d+) buracos", ln).group(1)), "html.parser line"
    if cid == "sp-resurfacing-goal-2024":
        ln = t.line_with(press, "pretende entregar")
        return int(re.search(r"entregar (\d+) milhões de metros quadrados", ln).group(1)), "html.parser line"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

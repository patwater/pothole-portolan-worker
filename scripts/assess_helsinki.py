#!/usr/bin/env python3
"""Assess behavior for Helsinki: re-derive every claim from its archive by a second path.

Extract read the gravel street report's table totals in layout mode. This script reads the
`pdftotext -raw` lines, where each table prints one row per district, and re-derives each total by
adding the district rows (and, for 2021, the six district captions of chapter 6), then requires the
printed total to agree. The feedback page and the asphalting news are read through html.parser.

Usage: python3 -I scripts/assess_helsinki.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "helsinki"
G = "hel-aineistoja-05-22"
F = "hel-feedback-statistics"
A = "hel-asphalting-news"
DISTRICTS = ("Eteläinen", "Läntinen", "Keskinen", "Pohjoinen", "Koillinen", "Kaakkoinen", "Itäinen", "Östersundom")
JUDGMENT = {
    "hel-feedback-per-year": "the page gives it as approximate and covers feedback on every city service",
    "hel-feedback-urban-environment-share": "the page gives it as approximate",
    "hel-resurfacing-site-weeks-2026": "an approximate aim that the city says weather may extend",
    "hel-unbuilt-gravel-streets-1995": "a 1995 inventory known only through the 2022 report's summary table",
    "hel-unbuilt-gravel-streets-km-1995": "a 1995 inventory known only through the 2022 report's summary table",
}


def fi(s):
    return float(s.replace(",", "."))


def table(t, total_count):
    """District rows and the printed total of the table whose total row starts 'Yhteensä <total_count>'."""
    ls = t.lines(G)
    end = next(i for i, ln in enumerate(ls) if ln.startswith(f"Yhteensä {total_count} "))
    rows = []
    for ln in reversed(ls[:end]):
        m = re.fullmatch(r"(\w+) (\d+) ([\d,]+) [\d,]+ [\d,]+ [\d,]+", ln)
        if not m or m.group(1) not in DISTRICTS:
            break
        rows.append((int(m.group(2)), fi(m.group(3))))
    printed = ls[end].split()
    return rows, int(printed[1]), fi(printed[2])


def derive(t, cid):
    if not any("Helsingin" in ln or "Helsinki" in ln for ln in t.lines(G)):
        return None, "report does not name Helsinki"
    m = re.fullmatch(r"hel-unbuilt-gravel-streets-(km-)?(\d{4})", cid)
    if m:
        year = m.group(2)
        total = {"1995": 406, "2007": 262, "2021": 212}[year]
        rows, count, km = table(t, total)
        if len(rows) < 7:
            return None, f"only {len(rows)} district rows above the {year} total"
        s_count, s_km = sum(r[0] for r in rows), round(sum(r[1] for r in rows), 1)
        if (s_count, s_km) != (count, km):
            return None, f"district rows sum to {s_count} streets and {s_km} km, table prints {count} and {km}"
        detail = f"sum of {len(rows)} district rows of the {year} table in pdftotext -raw, equal to the printed total"
        if year == "2021":
            caps = [re.search(r"rakentamattomat sorakadut: (\d+) kpl; ([\d,]+) km", ln) for ln in t.lines(G)
                    if re.match(r"Kuva [1-6]\. ", ln)]
            caps = [c for c in caps if c]
            if len(caps) != 6 or sum(int(c.group(1)) for c in caps) != count or \
                    round(sum(fi(c.group(2)) for c in caps), 1) != km:
                return None, "chapter 6 district captions do not add up to the 2021 total"
            detail += ", and of the six chapter 6 captions"
        return (s_km if m.group(1) else s_count), detail
    if cid == "hel-gravel-surface-condition-scale":
        j = t.joined(G)
        sc = re.search(r"pölyävyyden mukaan asteikolla (\d)-(\d)", j)
        if not ("5 pistettä Erittäin huonokuntoinen" in t.lines(G) and "1 piste Hyvä" in t.lines(G)):
            return None, "score labels not found"
        return int(sc.group(2)), "raw lines: scale 1-5 with 5 labelled Erittäin huonokuntoinen (very poor)"
    fj = t.joined(F)
    if "City of Helsinki" not in fj:
        return None, "feedback page does not name Helsinki"
    if cid == "hel-feedback-per-year":
        return int(re.search(r"approximately ([\d,]+) pieces of feedback annually", fj).group(1).replace(",", "")), \
            "html.parser text: approximately N pieces of feedback annually"
    if cid == "hel-feedback-urban-environment-share":
        return int(re.search(r"about (\d+)%, concerns the Urban Environment Division", fj).group(1)), "html.parser text"
    if cid == "hel-feedback-response-time-2025":
        return float(re.search(r"In 2025, the average response time to feedback was ([\d.]+) days", fj).group(1)), \
            "html.parser text"
    if cid == "hel-feedback-response-aim-days":
        w = re.search(r"respond within (\w+) working days", fj).group(1)
        return {"five": 5}.get(w), f"html.parser text: within {w} working days"
    if cid == "hel-resurfacing-site-weeks-2026":
        aj = t.joined(A)
        if "Helsinki" not in aj:
            return None, "news item does not name Helsinki"
        w = re.search(r"each location within around (\w+) weeks", aj).group(1)
        return {"two": 2}.get(w), f"html.parser text: within around {w} weeks"
    return "PENDING", "no derivation written"


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))

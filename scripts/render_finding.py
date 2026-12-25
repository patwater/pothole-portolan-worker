#!/usr/bin/env python3
"""Render a cross-city piece (findings/<slug>.md, or any Markdown file) to publishable Markdown.

A cross-city piece cites claims from several cities' ledgers, so its markers name the city:
{{claim:<city>/<claim-id>}}. Each marker becomes "<value> <unit>[^n]", and each footnote carries the
claim's statement, source URL, retrieval date, archived copy and confidence, read from
cities/<city>/claims.yaml. An unknown claim, or one whose confidence is speculative, stops the render,
the same rule render_dossier.py applies to a single city. HTML comments are stripped.

Prints to stdout. Usage: python3 -I scripts/render_finding.py [--root DIR] PATH
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate  # noqa: E402
from render_dossier import fmt_value  # noqa: E402

MARKER = re.compile(r"\{\{claim:([a-z0-9]+(?:-[a-z0-9]+)*)/([a-z0-9]+(?:-[a-z0-9]+)*)\}\}")


def render(root, path):
    root = Path(root)
    text = re.sub(r"<!--.*?-->", "", Path(path).read_text(encoding="utf-8"), flags=re.S)
    ledgers, order, problems = {}, {}, []
    for city, cid in MARKER.findall(text):
        if city not in ledgers:
            f = root / "cities" / city / "claims.yaml"
            ledgers[city] = {c["id"]: c for c in (validate.load_yaml(f) or [])} if f.is_file() else {}
        c = ledgers[city].get(cid)
        if c is None:
            problems.append(f"unknown claim {city}/{cid}")
        elif c["confidence"] not in ("supported", "provisional"):
            problems.append(f"{city}/{cid} is {c['confidence']}")
    if problems:
        raise SystemExit("cannot render: " + "; ".join(sorted(set(problems))))

    def sub(m):
        key = (m.group(1), m.group(2))
        c = ledgers[key[0]][key[1]]
        n = order.setdefault(key, len(order) + 1)
        return f"{fmt_value(c['value'])} {c['unit']}[^{n}]"

    body = MARKER.sub(sub, text)
    notes = []
    for (city, cid), n in order.items():
        c = ledgers[city][cid]
        notes.append(f"[^{n}]: {c['statement']} Source: <{c['source_url']}>, retrieved {c['retrieved']}. "
                     f"Archived copy: `{c['archive']}`. Ledger: cities/{city}/claims.yaml, claim {cid} "
                     f"({c['confidence']}).")
    return body.rstrip() + "\n\n" + "\n\n".join(notes) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("path")
    args = ap.parse_args(argv)
    sys.stdout.write(render(args.root, args.path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

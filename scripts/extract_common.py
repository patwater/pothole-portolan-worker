"""Shared helpers for the per-city extract scripts (scripts/extract_<slug>.py).

Each city script defines build(root) -> list of claims and calls run(slug, build). Every claim is
tied to anchor text in an archived file; if any anchor is missing or a cross-check fails, nothing is
written and the exit status is 1. Values come only from archived text. Re-running regenerates
claims.yaml and keeps any `confidence` that Assess set for a claim whose other fields are unchanged.

Untrusted input: archives are only read as text. pdftotext is called with an argument list, never
through a shell.
"""
import argparse
import html
import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate  # noqa: E402

NOT_STATED = "not stated"


class ExtractError(Exception):
    pass


def html_text(raw):
    t = raw.decode("utf-8", "replace")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S | re.I)
    t = re.sub(r"<(br|/p|/li|/h\d|/div|/tr|/td|/th)[^>]*>", "\n", t, flags=re.I)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"[ \t]+", " ", t)


def pdf_text(path, layout=True):
    return subprocess.run(["pdftotext", *(["-layout"] if layout else []), str(path), "-"], capture_output=True,
                          text=True, check=True).stdout


def flat(text):
    return re.sub(r"\s+", " ", text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"'))


def num(s):
    s = s.replace(",", "").replace("£", "").replace("$", "").strip()
    return int(s) if re.fullmatch(r"-?\d+", s) else float(s)


def num_es(s):
    """A number written the Spanish way: '.' groups thousands, ',' is the decimal mark (15.138,6)."""
    s = s.strip().replace(".", "").replace(",", ".")
    return int(s) if re.fullmatch(r"-?\d+", s) else float(s)


class Archive:
    """Text of one archived source: `raw` keeps layout (tables), `flat` is whitespace-collapsed."""

    def __init__(self, root, entry):
        self.entry = entry
        self.path = Path(root) / entry["archive"]
        pdf = self.path.suffix == ".pdf"
        # Private-use glyphs (icon fonts, such as up and down arrows in tables) are dropped.
        self.raw = re.sub(r"[\ue000-\uf8ff]", "", pdf_text(self.path) if pdf else html_text(self.path.read_bytes()))
        self.flat = flat(self.raw)
        # Multi-column PDFs break sentences in layout mode; reading order keeps them whole.
        self.alt = flat(pdf_text(self.path, layout=False)) if pdf else self.flat

    def match(self, pattern, what):
        m = re.search(pattern, self.flat, re.S) or re.search(pattern, self.alt, re.S)
        if not m:
            raise ExtractError(f"anchor not found for {what}: /{pattern}/")
        return m

    def get(self, pattern, what, group=1):
        return self.match(pattern, what).group(group)

    def groups(self, pattern, what):
        return self.match(pattern, what).groups()

    def require(self, pattern, what):
        self.match(pattern, what)


class Ledger:
    """Source lookup for one city: arc(id) opens a fetched archive, base(id, **fields) starts a claim."""

    def __init__(self, root, slug):
        self.root = root
        self.sources = {s["id"]: s for s in validate.load_yaml(Path(root) / "cities" / slug / "sources.yaml")}

    def arc(self, source_id):
        s = self.sources[source_id]
        if s.get("status") != "fetched":
            raise ExtractError(f"source {source_id} is not fetched")
        return Archive(self.root, s)

    def base(self, source_id, **fields):
        s = self.sources[source_id]
        return dict(source_url=s["url"], retrieved=s["retrieved"], archive=s["archive"], **fields)


def _currency_ok(unit):
    """Ask the publish check itself which units it reads as a currency, so a held claim
    is written again on its own once the check accepts its currency."""
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "checks"))
    try:
        from run_checks import CURRENCY_UNIT
    finally:
        sys.path.pop(0)
    return bool(CURRENCY_UNIT.search(str(unit)))


def run(slug, build, argv=None, doc=None):
    ap = argparse.ArgumentParser(description=doc)
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    args = ap.parse_args(argv)
    try:
        claims = build(args.root)
    except ExtractError as exc:
        print(f"EXTRACT FAILED, nothing written: {exc}")
        return 1
    held = [c for c in claims if c.get("kind") == "spending" and not _currency_ok(c.get("unit", ""))]
    if held:
        claims = [c for c in claims if c not in held]
        for c in held:
            print(f"HELD {c['id']}: unit {c['unit']!r} is not a currency the kind_units check accepts yet "
                  "(see queue/proposals/2026-12-13-001-currency-units-beyond-usd.md); not written")
    ids = [c["id"] for c in claims]
    if len(ids) != len(set(ids)):
        print("EXTRACT FAILED, nothing written: duplicate claim ids")
        return 1
    out = Path(args.root) / "cities" / slug / "claims.yaml"
    prior = {c["id"]: c for c in (validate.load_yaml(out) or [])} if out.exists() else {}
    for c in claims:
        old = prior.get(c["id"])
        if old and {k: v for k, v in old.items() if k != "confidence"} == {k: v for k, v in c.items() if k != "confidence"}:
            c["confidence"] = old["confidence"]
    header = (f"# Generated by scripts/extract_{slug.replace('-', '_')}.py from the archives in sources/. Do not hand-edit\n"
              "# values; re-run the script. Assess may change `confidence`, which the script preserves.\n")
    out.write_text(header + yaml.safe_dump(claims, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
    errors = validate.validate_file(out, "claims.schema.json")
    for line in errors:
        print("SCHEMA", line)
    for c in claims:
        print(f"{c['id']:48} {c['value']!s:>14} {c['unit']}")
    print(f"{len(claims)} claims written")
    return 1 if errors else 0

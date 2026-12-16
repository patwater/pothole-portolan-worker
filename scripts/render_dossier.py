#!/usr/bin/env python3
"""Render cities/<slug>/dossier.md to publishable Markdown.

- Each {{claim:id}} marker becomes "<value> <unit>[^n]".
- Each footnote carries the claim's statement, source URL, retrieval date, archive path, method and caveats.
  A method or caveat text that repeats an earlier note is not repeated; it points to that note.
- The "## Sources" section is filled with every source in sources.yaml: fetched sources with their URL,
  retrieval date and archived copy, and sources that were not retrieved, marked as such.
- An unknown claim id stops the render, so unchecked text cannot be published by accident.
- When the root is a Git work tree, a "## Reproduce these figures" section is added before
  "## Sources". It links the city's claim ledger, source list, extract and assess scripts, the
  fetcher and the shared helpers on GitHub, pinned to the last commit that changed the city's
  claims, sources or own scripts, and every archived copy becomes a link pinned to that commit.
  The pin comes from committed history, so re-rendering after the draft is committed gives the
  same text. While those inputs have uncommitted changes there is no pin and paths stay plain
  text: commit them, then render. Outside a Git work tree (as in the tests) paths stay plain too.

Prints to stdout. Usage: python3 -I scripts/render_dossier.py [--root DIR] SLUG
"""
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate  # noqa: E402

MARKER = re.compile(r"\{\{claim:([a-z0-9]+(?:-[a-z0-9]+)*)\}\}")
# The public repository the links point at. POTHOLE_REPO_URL overrides it for a fork.
REPO_URL = "https://github.com/patwater/pothole-portolan-worker"
SHARED_SCRIPTS = [
    ("scripts/fetch_source.py", "Fetcher", "retrieves each source and archives it by content hash."),
    ("scripts/extract_common.py", "Shared extract helpers", "used by the extract script."),
    ("scripts/assess_common.py", "Shared assess helpers", "used by the assess script."),
]


def _git(root, *args):
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def city_inputs(root, slug):
    """Repo-relative paths whose last commit pins the city's links."""
    u = slug.replace("-", "_")
    paths = [f"cities/{slug}/claims.yaml", f"cities/{slug}/sources.yaml"]
    paths += [f"scripts/{b}_{u}.py" for b in ("extract", "assess") if (Path(root) / "scripts" / f"{b}_{u}.py").is_file()]
    return paths


def pin_for(root, slug):
    """(repo_url, commit) when root is a Git work tree with the city's inputs committed; else None."""
    root = Path(root).resolve()
    top = _git(root, "rev-parse", "--show-toplevel")
    if not top or Path(top).resolve() != root:
        return None
    paths = city_inputs(root, slug)
    if _git(root, "status", "--porcelain", "--", *paths):
        return None  # uncommitted inputs: a pinned link would show other files
    commit = _git(root, "log", "-1", "--format=%H", "--", *paths)
    if not commit:
        return None
    return os.environ.get("POTHOLE_REPO_URL", REPO_URL).rstrip("/"), commit


def at_pin(root, pin, path):
    """True if path exists in the pinned commit."""
    return _git(root, "cat-file", "-e", f"{pin[1]}:{path}") is not None


def blob(pin, path):
    return f"{pin[0]}/blob/{pin[1]}/{path}"


def archive_ref(pin, path):
    """An archive path as Markdown: a pinned link when pinned, else code text."""
    return f"[{path}]({blob(pin, path)})" if pin else f"`{path}`"


def reproduce_block(root, slug, pin):
    u = slug.replace("-", "_")
    repo = pin[0].split("github.com/", 1)[-1]
    ex, asx = f"scripts/extract_{u}.py", f"scripts/assess_{u}.py"
    lead = "Every figure above was read from an archived copy of its source by a script"
    has_ex, has_as = at_pin(root, pin, ex), at_pin(root, pin, asx)
    lead += (", and read again by a second script before it was used." if has_as else ".")
    lines = [
        lead + " The code and data behind this dossier are pinned to commit "
        f"[{pin[1][:7]}]({pin[0]}/tree/{pin[1]}) of [{repo}]({pin[0]}):",
        "",
        f"- [Claim ledger]({blob(pin, f'cities/{slug}/claims.yaml')}): each figure with its source, "
        "retrieval date, archived copy, method and caveats.",
        f"- [Source list]({blob(pin, f'cities/{slug}/sources.yaml')}): every source consulted, "
        "including those that could not be retrieved.",
    ]
    if has_ex:
        lines.append(f"- [Extract script]({blob(pin, ex)}): reads the archived copies and writes the claim ledger.")
    if has_as:
        lines.append(f"- [Assess script]({blob(pin, asx)}): derives each figure again from the archive "
                     "and sets its confidence.")
    for path, name, what in SHARED_SCRIPTS:
        if at_pin(root, pin, path):
            lines.append(f"- [{name}]({blob(pin, path)}): {what}")
    run = []
    if has_ex:
        run.append(f"`python3 -I {ex}`")
    if has_as:
        run.append(f"`python3 -I {asx} --dry-run`")
    if run:
        lines += ["", "To rerun the analysis, clone the repository, check out that commit, install the packages in "
                  "`scripts/requirements.txt` (and `pdftotext` for PDF sources), then run "
                  + " and ".join(run) + ". The extract script rewrites the claim ledger from the archives, "
                  "so `git diff` shows nothing when every figure reproduces."]
    return "\n".join(lines)


def fmt_value(v):
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return f"{v:,}"
    return str(v)


def sources_block(sources, pin=None):
    lines = []
    for s in sources:
        if s.get("status") == "fetched":
            lines.append(f"- {s['name']}. <{s['url']}>, retrieved {s['retrieved']}, archived copy {archive_ref(pin, s['archive'])}.")
        elif s.get("status") == "unavailable":
            lines.append(f"- {s['name']}. <{s['url']}>, not retrieved (attempted {s.get('retrieved', 'date not recorded')}); see the section on what could not be found.")
        else:
            lines.append(f"- {s['name']}. <{s['url']}>, listed and not yet retrieved.")
    return "\n".join(lines)


def render(root, slug):
    d = Path(root) / "cities" / slug
    claims = {c["id"]: c for c in validate.load_yaml(d / "claims.yaml")}
    sources = validate.load_yaml(d / "sources.yaml")
    pin = pin_for(root, slug)
    text = re.sub(r"<!--.*?-->", "", (d / "dossier.md").read_text(encoding="utf-8"), flags=re.S)
    unknown = sorted({m for m in MARKER.findall(text) if m not in claims})
    if unknown:
        raise SystemExit("unknown claim id(s): " + ", ".join(unknown))
    order = {}

    def sub(m):
        cid = m.group(1)
        c = claims[cid]
        n = order.setdefault(cid, len(order) + 1)
        return f"{fmt_value(c['value'])} {c['unit']}[^{n}]"

    body = MARKER.sub(sub, text)

    block = sources_block(sources, pin)
    if pin:
        block_heading = "## Reproduce these figures\n\n" + reproduce_block(root, slug, pin) + "\n\n"
        if re.search(r"^## Sources\s*$", body, re.M):
            body = re.sub(r"^(## Sources)\s*$", lambda m: block_heading + m.group(1), body, count=1, flags=re.M)
        else:
            body = body.rstrip() + "\n\n" + block_heading.rstrip()
    if re.search(r"^## Sources\s*$", body, re.M):
        body = re.sub(r"^(## Sources)\s*$", lambda m: m.group(1) + "\n\n" + block, body, count=1, flags=re.M)
    else:
        body = body.rstrip() + "\n\n## Sources\n\n" + block

    notes, seen_method, seen_caveat = [], {}, {}
    for cid, n in order.items():
        c = claims[cid]
        parts = [f"{c['statement']} Source: <{c['source_url']}>, retrieved {c['retrieved']}. Archived copy: {archive_ref(pin, c['archive'])}."]
        parts.append(f"Method: same as note [^{seen_method[c['method']]}]." if c["method"] in seen_method else f"Method: {c['method']}")
        seen_method.setdefault(c["method"], n)
        if c.get("caveats"):
            parts.append(f"Caveats: same as note [^{seen_caveat[c['caveats']]}]." if c["caveats"] in seen_caveat else f"Caveats: {c['caveats']}")
            seen_caveat.setdefault(c["caveats"], n)
        notes.append(f"[^{n}]: " + " ".join(parts))
    return body.rstrip() + "\n\n" + "\n\n".join(notes) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("slug")
    args = ap.parse_args(argv)
    sys.stdout.write(render(args.root, args.slug))


if __name__ == "__main__":
    main()

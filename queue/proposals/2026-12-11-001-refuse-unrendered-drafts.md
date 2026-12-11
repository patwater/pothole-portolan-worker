# Proposal 2026-12-11-001: refuse queued drafts that still hold claim markers

**Problem it relieves.** On 2026-12-11 the Chicago draft reached the Studio with every table cell
showing `{{claim:id}}` in place of a number. The publish step in `registry.yaml` says to *copy*
`cities/<slug>/dossier.md` to `queue/drafts/`, but `push_drafts.py` expects a draft already rendered by
`scripts/render_dossier.py`, which is how the San Francisco draft was made. Nothing between the two
noticed. The supervisor caught it before publishing.

**Proposed changes (both supervisor-owned paths).**

1. `registry.yaml`, behavior `publish`: replace "copy cities/<slug>/dossier.md to
   queue/drafts/<slug>-v<version>.md" with "write the output of
   `python3 -I scripts/render_dossier.py <slug>` to queue/drafts/<slug>-v<version>.md", and add that
   command to the behavior's tools.
2. `scripts/blygger_client/render.py`, `to_blyg_markdown`: raise `RenderError` when the body matches
   `\{\{\s*claim:`, so an unrendered draft is never sent. One test in `tests/test_blygger_client.py`
   with a table cell holding a marker.

**Done now without these.** The Chicago draft in `queue/drafts/` was re-rendered by hand on
2026-12-11.

#!/usr/bin/env python3
"""Run the funnel from a Claude Duet session instead of a GitHub Actions runner.

In GitHub Actions, scripts/funnel_loop.py starts one `claude -p` invocation per behavior with the
ANTHROPIC_API_KEY secret. In a Duet session the session itself is the model, so there is nothing to
start: the session does the behavior's work in the checkout, and this script does the loop's
bookkeeping around it, with the same rules. See docs/duet.md for the whole run.

  next     Print the next (city, behavior, stage) and the behavior's prompt from registry.yaml, as
           JSON, with `waiting_on_fetch`, the cities that only the fetch workflow can move. Fetch is
           skipped: it runs on GitHub with no model. --city SLUG asks for that city's next behavior
           instead of the agenda's first. Exit 0 with "behavior": null when nothing is left, 3 when
           the run must not go on (PAUSE, wrong phase, dirty tree).
  finish   Judge the working tree exactly as the loop judges an invocation (ownership guard, one stage
           at most, tests, validator, content checks, the fetch_incomplete allowance). If it passes,
           write the ledger row and the notebook entry and commit. If it fails, change nothing and
           exit 1, so the session can fix its work; unlike the scheduled loop, nothing is discarded.
           A publish step that queues a draft must queue the renderer's output exactly (see
           DUET_PROMPTS below).

Usage:
  python3 -I scripts/duet_run.py next
  python3 -I scripts/duet_run.py next --city seattle
  python3 -I scripts/duet_run.py finish --city chicago --behavior extract --stage-before fetched \
      --message-file /path/to/final-message.md

Spend is not metered here: a Duet session cannot read its own cost, so the ledger row leaves usd
blank and says so in its note, and the daily cap in permissions.yaml does not apply to Duet runs.
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import funnel_loop  # noqa: E402
import next_behavior  # noqa: E402
import render_dossier  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
# Fetch runs on GitHub Actions with no model (funnel_loop.py --fetch-only): a Duet session in the
# cloud cannot reach the source hosts. Every other behavior runs here, on Duet's own usage.
DUET_BEHAVIORS = set(next_behavior.BEHAVIOR_FOR_STAGE.values()) - {"fetch"}
GUARD = ROOT / "checks" / "check_ownership.py"

# Prompts that differ from registry.yaml for Duet runs. registry.yaml's publish prompt says to copy
# dossier.md into queue/drafts/, but a copy keeps the {{claim:id}} markers, and on 2026-12-11 the
# Chicago draft reached the Studio unrendered. Proposal 2026-12-11-001 asks the supervisor to change
# the registry; until then a Duet run renders, and finish() refuses a draft that is not rendered.
DUET_PROMPTS = {
    "publish": (
        "Phase 2: do not publish. Run python3 -I checks/run_checks.py --content-only --city <slug>. If every "
        "check passes, write the output of python3 -I scripts/render_dossier.py <slug> to "
        "queue/drafts/<slug>-v<version>.md, where version is the front matter version of "
        "cities/<slug>/dossier.md, and set stage to queued. If a check fails, change nothing except "
        "status.yaml: set blocked_on to type run_failure with the failing check names in note."
    ),
}
FETCH_SKIP = re.compile(r"^([a-z0-9][a-z0-9-]*): fetch is not run here$")


class DuetFunnel(funnel_loop.Funnel):
    """The scheduled loop's bookkeeping, for work a Duet session has already done in the tree."""

    verdict = None

    def judge(self, result, error, cost, city, stage_before, behavior):
        # A Duet session cannot report its cost, so the cost check is the one check skipped. The
        # verdict is kept, so step() does not run the tests a second time on the same tree.
        if self.verdict is None:
            self.verdict = super().judge(result, error, 0.0 if cost is None else cost, city, stage_before, behavior)
        return self.verdict

    def discard(self, n, city, behavior):
        raise RuntimeError("duet_run never discards: finish judges first and commits only a passing tree")

    def notebook(self, now, step, final_text, error):
        path = self.root / "notebook" / f"{now.date().isoformat()}.md"
        path.parent.mkdir(exist_ok=True)
        quoted = "\n".join("> " + line for line in (final_text or "").strip()[:3000].splitlines()) or "> (no final message)"
        block = (f"\n## {now.strftime('%H:%M')}Z, Duet run {self.run_id}: {step['behavior']} on {step['city']}\n\n"
                 f"Outcome: {step['outcome']}. Stage {step['stage_before']} to {step['stage_after'] or step['stage_before']}. "
                 "Run by a Claude Duet session, which cannot read its own cost, so no cost is recorded.\n"
                 f"\nThe session's summary, copied verbatim:\n\n{quoted}\n")
        with open(path, "a", encoding="utf-8") as f:
            if path.stat().st_size == 0:
                f.write(f"# {now.date().isoformat()}: funnel runs\n")
            f.write(block)

    def commit(self, step, city, behavior):
        funnel_loop.git(self.root, "add", "-A")
        subject = f"{behavior}: {city}, stage {step['stage_before']} to {step['stage_after']}"
        body = f"Duet funnel run {self.run_id}. Spend is not metered for Duet runs."
        funnel_loop.git(self.root, "-c", "user.name=Claude (Duet)", "-c", "user.email=noreply@anthropic.com",
                        "commit", "-q", "-m", subject, "-m", body)


def make_funnel(run_id):
    registry = funnel_loop.read_yaml(ROOT / "registry.yaml")
    permissions = funnel_loop.read_yaml(ROOT / "permissions.yaml")
    return DuetFunnel(ROOT, registry, permissions, runner=None, verifier=funnel_loop.default_verifier,
                      guard=funnel_loop.default_guard(GUARD), run_id=run_id)


def pick_city(root, city):
    """(choice, reason): the named city's next Duet behavior, or None with the reason there is none."""
    status = next_behavior.load_status(root, city)
    stage = status["stage"] if status else "proposed"
    if status and status.get("blocked_on"):
        block = status["blocked_on"]
        return None, f"{city}: blocked on {block['type']} {block.get('ref', '')}".rstrip()
    behavior = next_behavior.BEHAVIOR_FOR_STAGE.get(stage)
    if behavior is None:
        return None, f"{city}: stage {stage}, no funnel work"
    if behavior not in DUET_BEHAVIORS:
        return None, f"{city}: {behavior} is not run here"
    return {"city": city, "behavior": behavior, "stage": stage}, None


def prompt_for(registry, behavior, city):
    text = DUET_PROMPTS.get(behavior) or registry["behaviors"][behavior]["prompt"]
    return " ".join(text.split()).replace("<slug>", city)


def cmd_next(run_id, city=None, root=ROOT):
    funnel = make_funnel(run_id)
    stop = funnel.preflight()
    if stop and stop[0] != "cap_unset":   # the cap governs API spend, which a Duet run does not make
        print(json.dumps({"stop": stop[0], "message": stop[1]}))
        return 3
    choice, skipped = next_behavior.pick(root, behaviors=DUET_BEHAVIORS)
    waiting = [m.group(1) for m in map(FETCH_SKIP.match, skipped) if m]
    if city:
        choice, reason = pick_city(root, city)
        if reason:
            skipped = [reason]
    if choice is None:
        print(json.dumps({"behavior": None, "skipped": skipped, "waiting_on_fetch": waiting}, default=str))
        return 0
    spec = funnel.registry["behaviors"][choice["behavior"]]
    print(json.dumps({**choice, "model_tier": spec["model_tier"],
                      "prompt": prompt_for(funnel.registry, choice["behavior"], choice["city"]),
                      "waiting_on_fetch": waiting}, indent=2))
    return 0


def draft_problem(root, city):
    """For a step that leaves the city queued: None if the queued draft is the renderer's output."""
    m = re.search(r"^version:\s*(\d+)\s*$", (root / "cities" / city / "dossier.md").read_text(encoding="utf-8"), re.M)
    if not m:
        return "cities/{city}/dossier.md has no front matter version".format(city=city)
    path = root / "queue" / "drafts" / f"{city}-v{m.group(1)}.md"
    if not path.is_file():
        return f"{path.relative_to(root)} does not exist"
    text = path.read_text(encoding="utf-8")
    if "{{claim:" in text:
        return f"{path.relative_to(root)} still holds claim markers; write the output of scripts/render_dossier.py {city}"
    try:
        rendered = render_dossier.render(root, city)
    except SystemExit as exc:
        return f"render_dossier.py failed: {exc}"
    if text != rendered:
        return f"{path.relative_to(root)} is not the current output of scripts/render_dossier.py {city}"
    return None


def cmd_finish(run_id, city, behavior, stage_before, message):
    return finish(make_funnel(run_id), city, behavior, stage_before, message)


def finish(funnel, city, behavior, stage_before, message):
    """Judge the tree; commit it if it passes. Returns 0 when committed, 1 when not."""
    result = {"subtype": "success", "is_error": False, "total_cost_usd": None, "num_turns": None,
              "session_id": "duet", "result": message}
    reason, _block, _soft = funnel.judge(result, "", None, city, stage_before, behavior)
    if not reason and (funnel.read_status(city)[0] or {}).get("stage") == "queued":
        reason = draft_problem(funnel.root, city)
    if reason:
        print(f"duet: not committed, fix the work and run finish again: {reason}")
        return 1
    funnel.runner = lambda argv, env, cwd, timeout_s: (result, "")
    outcome, text = funnel.step(1, {"city": city, "behavior": behavior, "stage": stage_before}, 0.0)
    step = funnel.steps[-1]
    print(f"duet: {behavior} on {city}: {step['outcome']} ({stage_before} -> {step['stage_after']})"
          + (f"; {outcome}: {text}" if outcome else ""))
    return 0 if step["outcome"] == "ok" else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    nxt = sub.add_parser("next")
    nxt.add_argument("--city", help="this city's next Duet behavior, instead of the agenda's first")
    fin = sub.add_parser("finish")
    fin.add_argument("--city", required=True)
    fin.add_argument("--behavior", required=True)
    fin.add_argument("--stage-before", required=True)
    fin.add_argument("--message-file", required=True, help="the session's summary, copied into the notebook")
    ap.add_argument("--run-id", default="duet-" + datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d"))
    args = ap.parse_args(argv)
    if args.cmd == "next":
        return cmd_next(args.run_id, args.city)
    message = Path(args.message_file).read_text(encoding="utf-8")
    return cmd_finish(args.run_id, args.city, args.behavior, args.stage_before, message)


if __name__ == "__main__":
    sys.exit(main())

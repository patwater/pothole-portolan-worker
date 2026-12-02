#!/usr/bin/env python3
"""Run the funnel from a Claude Duet session instead of a GitHub Actions runner.

In GitHub Actions, scripts/funnel_loop.py starts one `claude -p` invocation per behavior with the
ANTHROPIC_API_KEY secret. In a Duet session the session itself is the model, so there is nothing to
start: the session does the behavior's work in the checkout, and this script does the loop's
bookkeeping around it, with the same rules. See docs/duet.md for the whole run.

  next     Print the next (city, behavior, stage) and the behavior's prompt from registry.yaml, as
           JSON. Fetch is skipped: it runs on GitHub with no model. Exit 0 with "behavior": null when nothing is left, 3 when the run must not go on
           (PAUSE, wrong phase, dirty tree).
  finish   Judge the working tree exactly as the loop judges an invocation (ownership guard, one stage
           at most, tests, validator, content checks, the fetch_incomplete allowance). If it passes,
           write the ledger row and the notebook entry and commit. If it fails, change nothing and
           exit 1, so the session can fix its work; unlike the scheduled loop, nothing is discarded.

Usage:
  python3 -I scripts/duet_run.py next
  python3 -I scripts/duet_run.py finish --city chicago --behavior extract --stage-before fetched \
      --message-file /path/to/final-message.md

Spend is not metered here: a Duet session cannot read its own cost, so the ledger row leaves usd
blank and says so in its note, and the daily cap in permissions.yaml does not apply to Duet runs.
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import funnel_loop  # noqa: E402
import next_behavior  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
# Fetch runs on GitHub Actions with no model (funnel_loop.py --fetch-only): a Duet session in the
# cloud cannot reach the source hosts. Every other behavior runs here, on Duet's own usage.
DUET_BEHAVIORS = set(next_behavior.BEHAVIOR_FOR_STAGE.values()) - {"fetch"}
GUARD = ROOT / "checks" / "check_ownership.py"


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


def cmd_next(run_id):
    funnel = make_funnel(run_id)
    stop = funnel.preflight()
    if stop and stop[0] != "cap_unset":   # the cap governs API spend, which a Duet run does not make
        print(json.dumps({"stop": stop[0], "message": stop[1]}))
        return 3
    choice, skipped = next_behavior.pick(ROOT, behaviors=DUET_BEHAVIORS)
    if choice is None:
        print(json.dumps({"behavior": None, "skipped": skipped}, default=str))
        return 0
    spec = funnel.registry["behaviors"][choice["behavior"]]
    prompt = " ".join(spec["prompt"].split()).replace("<slug>", choice["city"])
    print(json.dumps({**choice, "model_tier": spec["model_tier"], "prompt": prompt}, indent=2))
    return 0


def cmd_finish(run_id, city, behavior, stage_before, message):
    return finish(make_funnel(run_id), city, behavior, stage_before, message)


def finish(funnel, city, behavior, stage_before, message):
    """Judge the tree; commit it if it passes. Returns 0 when committed, 1 when not."""
    result = {"subtype": "success", "is_error": False, "total_cost_usd": None, "num_turns": None,
              "session_id": "duet", "result": message}
    reason, _block, _soft = funnel.judge(result, "", None, city, stage_before, behavior)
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
    sub.add_parser("next")
    fin = sub.add_parser("finish")
    fin.add_argument("--city", required=True)
    fin.add_argument("--behavior", required=True)
    fin.add_argument("--stage-before", required=True)
    fin.add_argument("--message-file", required=True, help="the session's summary, copied into the notebook")
    ap.add_argument("--run-id", default="duet-" + datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d"))
    args = ap.parse_args(argv)
    if args.cmd == "next":
        return cmd_next(args.run_id)
    message = Path(args.message_file).read_text(encoding="utf-8")
    return cmd_finish(args.run_id, args.city, args.behavior, args.stage_before, message)


if __name__ == "__main__":
    sys.exit(main())

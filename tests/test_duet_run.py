"""Tests for scripts/duet_run.py. Run: python3 -I tests/test_duet_run.py -v

The Duet runner judges work already done in the tree, so these tests edit a throwaway repository
the way a Duet session would and then ask DuetFunnel to judge and commit it. No network, no model.
"""
import csv
import datetime
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import duet_run  # noqa: E402

NOW = datetime.datetime(2026, 12, 2, 2, 0, tzinfo=datetime.timezone.utc)


class DuetRunTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "t@example.org")
        self.git("config", "user.name", "t")
        self.write("registry.yaml", (REPO / "registry.yaml").read_text())
        self.write("ledger/costs.csv", "timestamp_utc,behavior,model_tier,input_tokens,output_tokens,usd,note\n")
        self.write("queue/drafts/.gitkeep", "")
        self.set_status("alpha", "fetched")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")
        self.verifier_calls = 0

    def tearDown(self):
        shutil.rmtree(self.root)

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True, text=True).stdout

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def set_status(self, city, stage):
        self.write(f"cities/{city}/status.yaml",
                   yaml.safe_dump({"stage": stage, "blocked_on": None, "last_run": None}, sort_keys=False))

    def funnel(self, guard_ok=True, verify_ok=True):
        def verifier(root, city, pre_draft):
            self.verifier_calls += 1
            return verify_ok, "ok" if verify_ok else "tests failed"
        registry = yaml.safe_load((self.root / "registry.yaml").read_text())
        return duet_run.DuetFunnel(self.root, registry, {"phase": 2, "spend": {"daily_cap_usd": 2.5}},
                                   runner=None, verifier=verifier, guard=lambda root: (guard_ok, "guard detail"),
                                   clock=lambda: NOW, run_id="duet-test")

    def finish(self, funnel):
        return duet_run.finish(funnel, "alpha", "extract", "fetched", "Wrote two claims.\nNext is assess.")

    def test_passing_work_is_committed_once_with_a_blank_cost(self):
        self.set_status("alpha", "extracted")
        funnel = self.funnel()
        self.assertEqual(self.finish(funnel), 0)
        self.assertEqual(self.verifier_calls, 1, "the tests should run once, not again inside step()")
        self.assertEqual(self.git("status", "--porcelain").strip(), "")
        log = self.git("log", "-1", "--format=%an%n%s%n%b")
        self.assertIn("Claude (Duet)", log)
        self.assertIn("extract: alpha, stage fetched to extracted", log)
        rows = list(csv.DictReader((self.root / "ledger" / "costs.csv").read_text().splitlines()))
        self.assertEqual(rows[-1]["behavior"], "extract")
        self.assertEqual(rows[-1]["usd"], "", "a Duet run cannot read its cost, so none is recorded")
        notebook = (self.root / "notebook" / "2026-12-02.md").read_text()
        self.assertIn("Duet run duet-test: extract on alpha", notebook)
        self.assertIn("> Wrote two claims.", notebook)
        status = yaml.safe_load((self.root / "cities/alpha/status.yaml").read_text())
        self.assertEqual(status["last_run"]["workflow_run"], "duet-test")

    def test_failing_work_is_left_in_the_tree_and_not_committed(self):
        self.set_status("alpha", "extracted")
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(self.finish(self.funnel(verify_ok=False)), 1)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.assertIn("cities/alpha/status.yaml", self.git("status", "--porcelain"))
        status = yaml.safe_load((self.root / "cities/alpha/status.yaml").read_text())
        self.assertIsNone(status["blocked_on"], "a Duet session fixes its work; the city is not blocked")

    def test_a_protected_path_is_refused(self):
        self.set_status("alpha", "extracted")
        self.assertEqual(self.finish(self.funnel(guard_ok=False)), 1)
        self.assertNotEqual(self.git("status", "--porcelain").strip(), "")

    def test_a_two_stage_jump_is_refused(self):
        self.set_status("alpha", "assessed")
        self.assertEqual(self.finish(self.funnel()), 1)

    # ---- the queue step: only the renderer's output may be queued --------------------------------

    def queue_alpha(self, draft_text):
        self.set_status("alpha", "queued")
        self.write("cities/alpha/dossier.md", "---\nslug: alpha\ncity: Alpha\nversion: 1\ndrafted: 2026-12-02\n"
                                              "ledger: claims.yaml\n---\n# Alpha\n\nNo numbers here.\n")
        self.write("cities/alpha/claims.yaml", "[]\n")
        self.write("cities/alpha/sources.yaml", "[]\n")
        self.write("queue/drafts/alpha-v1.md", draft_text)

    def publish(self, funnel):
        return duet_run.finish(funnel, "alpha", "publish", "drafted", "Queued the draft.")

    def test_a_draft_with_claim_markers_is_refused(self):
        self.queue_alpha("# Alpha\n\nThe city filled {{claim:alpha-fills}}.\n")
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(self.publish(self.funnel()), 1)
        self.assertEqual(self.git("rev-parse", "HEAD"), head, "an unrendered draft must not be committed")

    def test_a_draft_that_is_not_the_render_output_is_refused(self):
        self.queue_alpha("# Alpha, edited by hand\n")
        self.assertIn("is not the current output", duet_run.draft_problem(self.root, "alpha"))

    def test_the_rendered_draft_is_accepted(self):
        self.queue_alpha("")
        import render_dossier
        self.write("queue/drafts/alpha-v1.md", render_dossier.render(self.root, "alpha"))
        self.assertIsNone(duet_run.draft_problem(self.root, "alpha"))
        self.assertEqual(self.publish(self.funnel()), 0)

    def test_the_duet_publish_prompt_renders_rather_than_copies(self):
        registry = yaml.safe_load((self.root / "registry.yaml").read_text())
        prompt = duet_run.prompt_for(registry, "publish", "alpha")
        self.assertIn("python3 -I scripts/render_dossier.py alpha", prompt)
        self.assertNotIn("<slug>", prompt)
        self.assertEqual(duet_run.prompt_for(registry, "extract", "alpha"),
                         " ".join(registry["behaviors"]["extract"]["prompt"].split()).replace("<slug>", "alpha"))

    # ---- picking a named city -------------------------------------------------------------------

    def test_pick_city_names_the_city_s_next_duet_behavior(self):
        self.assertEqual(duet_run.pick_city(self.root, "alpha")[0], {"city": "alpha", "behavior": "extract", "stage": "fetched"})

    def test_pick_city_explains_a_city_waiting_on_fetch(self):
        self.set_status("alpha", "discovered")
        choice, reason = duet_run.pick_city(self.root, "alpha")
        self.assertIsNone(choice)
        self.assertEqual(reason, "alpha: fetch is not run here")
        self.assertEqual(duet_run.FETCH_SKIP.match(reason).group(1), "alpha")


if __name__ == "__main__":
    unittest.main()

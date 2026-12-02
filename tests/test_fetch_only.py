"""Tests for the fetch-only run (funnel_loop.FetchOnlyFunnel). Run: python3 -I tests/test_fetch_only.py -v

Each test builds a throwaway repository with a stand-in scripts/fetch_source.py, so no test touches
the network. The point of the run is that Fetch needs no model, so the stand-in is all it calls.
"""
import csv
import datetime
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import funnel_loop as fl  # noqa: E402

NOW = datetime.datetime(2026, 12, 3, 10, 17, tzinfo=datetime.timezone.utc)
AGENDA = "# Agenda\n\n## Queue\n\n1. alpha: status `discovered`\n2. beta: status `discovered`\n3. gamma: status `fetched`\n"

# Reads cities/<slug>/mode: "all" fetches every source and sets stage fetched; "some" fetches one and
# leaves the other listed with exit 2, as fetch_source.py does after a timeout; "crash" exits 1.
FAKE_FETCH = textwrap.dedent('''
    import sys, yaml
    from pathlib import Path
    city = sys.argv[1]
    folder = Path("cities") / city
    mode = (folder / "mode").read_text().strip()
    if mode == "crash":
        sys.exit(1)
    if mode == "refused":
        print("BLOCKED s0: blocked by the environment's network policy; left as listed")
        sys.exit(2)
    sources = yaml.safe_load((folder / "sources.yaml").read_text())
    for i, s in enumerate(sources):
        if mode == "all" or i == 0:
            s.update(status="fetched", retrieved="2026-12-03", archive="sources/" + "a" * 64 + ".json", robots_checked=True)
        else:
            s["note"] = "left listed to retry later"
    (folder / "sources.yaml").write_text(yaml.safe_dump(sources, sort_keys=False))
    if mode == "all":
        status = yaml.safe_load((folder / "status.yaml").read_text())
        status["stage"] = "fetched"
        (folder / "status.yaml").write_text(yaml.safe_dump(status, sort_keys=False))
        print("FETCHED s0\\nFETCHED s1")
    else:
        print("FETCHED s0\\nBLOCKED s1: left as listed\\n1 source(s) left as listed")
        sys.exit(2)
''')


class FetchOnlyTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "t@example.org")
        self.git("config", "user.name", "t")
        self.write("agenda.md", AGENDA)
        self.write("registry.yaml", (REPO / "registry.yaml").read_text())
        self.write("scripts/fetch_source.py", FAKE_FETCH)
        self.write("ledger/costs.csv", "timestamp_utc,behavior,model_tier,input_tokens,output_tokens,usd,note\n")
        for city, stage in (("alpha", "discovered"), ("beta", "discovered"), ("gamma", "fetched")):
            self.write(f"cities/{city}/status.yaml",
                       yaml.safe_dump({"stage": stage, "blocked_on": None, "last_run": None}, sort_keys=False))
            self.write(f"cities/{city}/sources.yaml", yaml.safe_dump(
                [{"id": f"s{i}", "name": "n", "source_type": "other", "url": f"https://example.org/{i}",
                  "status": "listed"} for i in range(2)], sort_keys=False))
        self.mode("alpha", "all")
        self.mode("beta", "some")
        self.mode("gamma", "all")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")
        self.permissions = {"phase": 2, "spend": {"daily_cap_usd": 2.5}}

    def tearDown(self):
        shutil.rmtree(self.root)

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True, text=True).stdout

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def mode(self, city, mode):
        self.write(f"cities/{city}/mode", mode + "\n")

    def commit(self):
        self.git("add", "-A"), self.git("commit", "-q", "-m", "change")

    def funnel(self):
        registry = yaml.safe_load((self.root / "registry.yaml").read_text())
        return fl.FetchOnlyFunnel(self.root, registry, self.permissions, verifier=lambda root, city, pre: (True, "ok"),
                                  guard=fl.default_guard(REPO / "checks" / "check_ownership.py"),
                                  clock=lambda: NOW, run_id="7", environ={"PATH": "/usr/bin:/bin"})

    def status(self, city):
        return yaml.safe_load((self.root / "cities" / city / "status.yaml").read_text())

    def test_every_city_waiting_on_fetch_gets_one_try_and_nothing_else_runs(self):
        out = self.funnel().run()
        self.assertEqual(out["outcome"], "fetch_only_done")
        self.assertEqual([(s["city"], s["behavior"], s["outcome"]) for s in out["steps"]],
                         [("alpha", "fetch", "ok"), ("beta", "fetch", "ok")])
        self.assertEqual(self.status("alpha")["stage"], "fetched")
        self.assertEqual(self.status("gamma")["stage"], "fetched", "extract belongs to Duet, not this run")
        self.assertIn("beta", out["message"])
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.git("log", "--format=%s").splitlines()[:2],
                         ["fetch: beta, stage discovered to discovered", "fetch: alpha, stage discovered to fetched"])

    def test_a_fetch_cut_short_is_kept_and_does_not_block_the_city(self):
        self.funnel().run()
        status = self.status("beta")
        self.assertEqual(status["stage"], "discovered")
        self.assertIsNone(status["blocked_on"])
        self.assertEqual(status["last_run"]["behavior"], "fetch")

    def test_no_model_no_key_and_a_zero_cost_ledger_row(self):
        self.funnel().run()
        rows = list(csv.DictReader((self.root / "ledger" / "costs.csv").read_text().splitlines()))
        self.assertEqual([r["usd"] for r in rows], ["0.000000", "0.000000"])
        self.assertTrue(all("session=no-model" in r["note"] for r in rows))
        notebook = (self.root / "notebook" / "2026-12-03.md").read_text()
        self.assertIn("Fetch-only run, no model", notebook)

    def test_the_spend_cap_does_not_stop_a_run_that_spends_nothing(self):
        self.permissions["spend"]["daily_cap_usd"] = None
        self.assertEqual(self.funnel().run()["outcome"], "fetch_only_done")

    def test_pause_still_stops_it(self):
        self.write("PAUSE", "")
        self.commit()
        out = self.funnel().run()
        self.assertEqual(out["outcome"], "paused")
        self.assertEqual(out["steps"], [])

    def test_a_crashed_fetch_fails_the_run_and_blocks_that_city(self):
        self.mode("alpha", "crash")
        self.commit()
        out = self.funnel().run()
        self.assertEqual(out["outcome"], "failed")
        self.assertEqual(self.status("alpha")["blocked_on"]["type"], "run_failure")

    def test_a_fetch_that_could_reach_nothing_does_not_block_the_city_or_stop_the_others(self):
        self.mode("alpha", "refused")
        self.commit()
        out = self.funnel().run()
        self.assertEqual(out["outcome"], "fetch_only_done")
        self.assertEqual([(s["city"], s["outcome"]) for s in out["steps"]], [("alpha", "failed"), ("beta", "ok")])
        self.assertIsNone(self.status("alpha")["blocked_on"])
        self.assertEqual(self.status("alpha")["stage"], "discovered")
        self.assertIn("alpha", out["message"])

    def test_nothing_to_do_when_no_city_waits_on_fetch(self):
        for city in ("alpha", "beta"):
            self.write(f"cities/{city}/status.yaml",
                       yaml.safe_dump({"stage": "fetched", "blocked_on": None, "last_run": None}, sort_keys=False))
        self.commit()
        out = self.funnel().run()
        self.assertEqual(out["outcome"], "nothing_to_do")
        self.assertEqual(out["steps"], [])


if __name__ == "__main__":
    unittest.main()

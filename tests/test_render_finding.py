"""Tests for scripts/render_finding.py, the renderer for cross-city pieces."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import render_finding  # noqa: E402

CLAIM = """- id: tv-pci-2025
  statement: Testville reported a PCI of 70 in 2025.
  value: 70
  unit: PCI points
  period: '2025'
  kind: measured_condition
  source_url: https://example.org/report.pdf
  retrieved: '2026-12-01'
  archive: sources/abc.pdf
  method: Read from the table.
  confidence: {conf}
  caveats: None.
"""


class RenderFindingTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "cities" / "testville").mkdir(parents=True)

    def tearDown(self):
        self.tmp.cleanup()

    def piece(self, text, conf="supported"):
        (self.root / "cities" / "testville" / "claims.yaml").write_text(CLAIM.format(conf=conf))
        p = self.root / "piece.md"
        p.write_text(text)
        return p

    def test_marker_becomes_value_and_footnote(self):
        out = render_finding.render(self.root, self.piece("Index <!-- note --> was {{claim:testville/tv-pci-2025}}.\n"))
        self.assertIn("Index  was 70 PCI points[^1].", out)
        self.assertIn("[^1]: Testville reported a PCI of 70 in 2025. Source: <https://example.org/report.pdf>", out)
        self.assertIn("claim tv-pci-2025 (supported)", out)

    def test_repeated_marker_reuses_note(self):
        out = render_finding.render(self.root, self.piece("{{claim:testville/tv-pci-2025}} {{claim:testville/tv-pci-2025}}"))
        self.assertEqual(out.count("[^1]:"), 1)
        self.assertNotIn("[^2]", out)

    def test_unknown_or_speculative_claim_stops(self):
        with self.assertRaises(SystemExit):
            render_finding.render(self.root, self.piece("{{claim:testville/nope}}"))
        with self.assertRaises(SystemExit):
            render_finding.render(self.root, self.piece("{{claim:testville/tv-pci-2025}}", conf="speculative"))
        with self.assertRaises(SystemExit):
            render_finding.render(self.root, self.piece("{{claim:elsewhere/tv-pci-2025}}"))


if __name__ == "__main__":
    unittest.main()

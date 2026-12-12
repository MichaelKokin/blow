import json
import sys
import unittest
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "skills/blow/scripts"))
from review_posting import decide


class Review(unittest.TestCase):
    def test_examples(self):
        cases = json.loads((root / "examples/postings.json").read_text())
        self.assertEqual([decide(x["saved"], x["employer"]) for x in cases],
                         ["Review for application", "Archive listing", "Verify with employer"])
        self.assertTrue(cases[1]["saved"]["applied"])

    def test_guards(self):
        saved = {"company": "A", "location": "BCN", "reference": "1"}
        live = dict(saved, filled=False, form="accepting")
        self.assertEqual(decide(saved, live), "Check application history")
        self.assertEqual(decide(dict(saved, applied=True), live), "Already applied")
        for key in saved:
            self.assertEqual(decide(saved, dict(live, **{key: "other"})), "Check identity")
        self.assertEqual(decide({}, {}), "Check identity")
        self.assertEqual(decide(saved, dict(live, filled=True)), "Archive listing")

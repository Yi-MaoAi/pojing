import json
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from feedback_stats import stats  # noqa: E402


class FeedbackStatsTest(unittest.TestCase):
    def test_stats_ignores_invalid_scores(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "f.jsonl"
            p.write_text(
                json.dumps({"score": 5, "actionable": 1}) + "\n"
                + json.dumps({"score": 2, "actionable": 0, "synthetic": True}) + "\n"
                + json.dumps({"score": 9, "actionable": 1}) + "\n",
                encoding="utf-8",
            )
            res = stats(p)
            self.assertEqual(res["total"], 3)
            self.assertEqual(res["valid"], 2)
            self.assertEqual(res["real_user_count"], 1)
            self.assertEqual(res["avg_score"], 3.5)
            self.assertEqual(res["low_score_count"], 1)


if __name__ == "__main__":
    unittest.main()

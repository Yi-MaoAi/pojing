import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from match import match  # noqa: E402

SAMPLE = """# 27 乘虚而入

- **篇号**：27
- **篇名**：乘虚而入
- **原文**：故善攻者，敌不知其所守。
- **白话释义**：从对手防备薄弱处切入。
- **核心模型**：薄弱点切入模型
- **适用场景**：竞品压价、市场空白、拓客、避实击虚
- **不适用场景**：对手防线完整且资源碾压
- **风险提醒**：须先核实所谓薄弱点是否真实
- **关联篇目**：26、29
"""


class MatchTest(unittest.TestCase):
    def test_match_returns_candidate(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "27-乘虚而入.md").write_text(SAMPLE, encoding="utf-8")
            hits = match("竞品压价，想找市场空白", Path(tmp), top=3)
            self.assertTrue(hits)
            self.assertEqual(hits[0]["篇号"], "27")
            self.assertGreater(hits[0]["score"], 0)

    def test_no_match_returns_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "27-乘虚而入.md").write_text(SAMPLE, encoding="utf-8")
            self.assertEqual(match("zzzz", Path(tmp)), [])


if __name__ == "__main__":
    unittest.main()

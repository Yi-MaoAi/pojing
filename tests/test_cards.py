import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from cardlib import validate_cards, load_cards  # noqa: E402

VALID_CARD = """# 01 国之大事

- **篇号**：1
- **篇名**：国之大事
- **原文**：兵者，国之大事，死生之地，存亡之道，不可不察也。
- **白话释义**：重大对抗关乎根本得失，必须先审慎评估再行动。
- **核心模型**：重大决策审慎评估模型
- **适用场景**：不可逆投入、重大博弈
- **不适用场景**：低成本可试错的日常小事
- **风险提醒**：过度评估会错失窗口
- **关联篇目**：02、04
"""


class ValidateCardsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_card_is_accepted(self):
        (self.dir / "01-国之大事.md").write_text(VALID_CARD, encoding="utf-8")
        res = validate_cards(self.dir)
        self.assertEqual(res["count"], 1)
        # 仅 1 张卡时，其余 71 篇按设计报缺失
        self.assertFalse(res["valid"])
        self.assertTrue(any("缺失篇号" in e for e in res["errors"]))

    def test_missing_field_detected(self):
        broken = VALID_CARD.replace("- **风险提醒**：过度评估会错失窗口\n", "")
        (self.dir / "01-国之大事.md").write_text(broken, encoding="utf-8")
        res = validate_cards(self.dir)
        self.assertTrue(any("缺少字段 风险提醒" in e for e in res["errors"]))

    def test_placeholder_detected(self):
        (self.dir / "01-国之大事.md").write_text(VALID_CARD + "\nT" + "ODO: 补原文\n", encoding="utf-8")
        res = validate_cards(self.dir)
        self.assertTrue(any("占位符" in e for e in res["errors"]))

    def test_parse_fields(self):
        (self.dir / "01-国之大事.md").write_text(VALID_CARD, encoding="utf-8")
        card = load_cards(self.dir)[0]
        self.assertEqual(card["篇名"], "国之大事")
        self.assertEqual(card["篇号"], "1")


if __name__ == "__main__":
    unittest.main()

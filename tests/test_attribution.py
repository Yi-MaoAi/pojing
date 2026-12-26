"""署名加固校验：确保知识资产与核心文件逐文件携带作者与许可信息。"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUTHOR_MARKER = "© 2026 KouZiQiang"
LICENSE_MARKER = "Pojing Community License v1.0"


class AttributionTest(unittest.TestCase):
    def _targets(self):
        targets = [
            ROOT / "SKILL.md",
            ROOT / "README.md",
            ROOT / "expert/agents/pojing.md",
            ROOT / "expert/README.md",
            ROOT / "examples/sample-runs.md",
        ]
        targets += sorted((ROOT / "references").rglob("*.md"))
        return [p for p in targets if p.is_file()]

    def test_every_content_file_has_attribution(self):
        missing = []
        for p in self._targets():
            text = p.read_text(encoding="utf-8")
            if AUTHOR_MARKER not in text or LICENSE_MARKER not in text:
                missing.append(str(p.relative_to(ROOT)).replace("\\", "/"))
        self.assertEqual(missing, [], f"缺少署名或许可信息: {missing}")

    def test_license_and_notice_have_author(self):
        for name in ("LICENSE", "NOTICE"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn("KouZiQiang", text)
            self.assertIn("lyxiaokou@126.com", text)

    def test_citation_file(self):
        text = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn("KouZiQiang", text)
        self.assertIn("github.com/Yi-MaoAi/pojing", text)


if __name__ == "__main__":
    unittest.main()

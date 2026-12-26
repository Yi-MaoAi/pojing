"""校验 72 张模型卡完整性。

用法：python scripts/validate_cards.py [strategies_dir]
默认 strategies_dir = references/strategies
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cardlib import validate_cards  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    base = Path(__file__).resolve().parent.parent
    strategies_dir = Path(args[0]) if args else base / "references" / "strategies"
    result = validate_cards(strategies_dir)
    print(f"卡片数: {result['count']} / 72")
    if result["valid"]:
        print("校验通过：字段完整、篇号 1-72 连续、无占位符")
        return 0
    for err in result["errors"]:
        print("ERROR:", err)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

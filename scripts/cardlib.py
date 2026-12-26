"""破境模型卡读写与字段校验（Python 标准库，零第三方依赖）。

每张模型卡为 references/strategies/NN-篇名.md，含固定字段：
篇号 / 篇名 / 原文 / 白话释义 / 核心模型 / 适用场景 / 不适用场景 / 风险提醒 / 关联篇目
"""
from __future__ import annotations

import json
import re
from pathlib import Path

REQUIRED_FIELDS = (
    "篇号", "篇名", "原文", "白话释义", "核心模型",
    "适用场景", "不适用场景", "风险提醒", "关联篇目",
)
FIELD_RE = re.compile(r"^-\s*\*\*(.+?)\*\*[：:]\s*(.*)$", re.MULTILINE)
PLACEHOLDER_RE = re.compile(
    r"\u3014|T" + "ODO|\u5f85\u586b|" + "YOUR" + "_|<" + "your-" + "username>|[A-Za-z]:\\\\"
)


def parse_card(path: Path) -> dict:
    """解析单张模型卡为字段字典；缺失字段值为空字符串。"""
    text = path.read_text(encoding="utf-8")
    data = {field: "" for field in REQUIRED_FIELDS}
    for key, value in FIELD_RE.findall(text):
        if key in data:
            data[key] = value.strip()
    data["_file"] = path.name
    data["_text"] = text
    return data


def load_cards(strategies_dir: Path) -> list[dict]:
    """加载目录下全部 NN-*.md 模型卡，按篇号排序。"""
    paths = sorted(strategies_dir.glob("[0-9][0-9]-*.md"))
    return [parse_card(p) for p in paths]


def validate_cards(strategies_dir: Path) -> dict:
    """校验卡片完整性与编号连续性，返回可机读结果。"""
    cards = load_cards(strategies_dir)
    errors: list[str] = []
    numbers: list[int] = []
    seen: set[int] = set()
    for card in cards:
        name = card["_file"]
        try:
            num = int(card["篇号"])
        except ValueError:
            errors.append(f"{name}: 篇号不是整数")
            continue
        numbers.append(num)
        if num in seen:
            errors.append(f"{name}: 篇号 {num} 重复")
        seen.add(num)
        for field in REQUIRED_FIELDS:
            if not card[field]:
                errors.append(f"{name}: 缺少字段 {field}")
        if PLACEHOLDER_RE.search(card["_text"]):
            errors.append(f"{name}: 含占位符或本机路径")
    expected = set(range(1, 73))
    missing = sorted(expected - seen)
    extra = sorted(seen - expected)
    if missing:
        errors.append("缺失篇号: " + ",".join(map(str, missing)))
    if extra:
        errors.append("越界篇号: " + ",".join(map(str, extra)))
    return {
        "count": len(cards),
        "valid": not errors,
        "errors": errors,
        "numbers": numbers,
    }


def dump_json(obj: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

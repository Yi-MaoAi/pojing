"""按局面描述对 72 张模型卡做关键词粗筛（辅助，不替代智能体判断）。

用法：python scripts/match.py "同事总把活推给我" [--top 3]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cardlib import load_cards  # noqa: E402

SCENE_TERMS = {
    "同事相处": ["同事", "推活", "协作", "甩锅", "汇报", "职场", "领导", "团队"],
    "工作调用": ["调度", "调用", "资源", "跨部门", "排期", "人力", "配合"],
    "生意竞争": ["竞品", "对手", "压价", "价格战", "客户", "订单", "竞争"],
    "创业拓市": ["创业", "市场", "拓客", "渠道", "获客", "冷启动", "投放"],
    "商业竞技": ["谈判", "合作", "博弈", "合同", "收购", "联盟", "投标"],
}


def _tokens(query: str) -> list[str]:
    """把中文查询切成 2 字词与场景词，纯标准库实现。"""
    clean = "".join(ch for ch in query if "\u4e00" <= ch <= "\u9fff" or ch.isalnum())
    bigrams = [clean[i:i + 2] for i in range(len(clean) - 1)]
    words = [w for w in bigrams if w not in SCENE_TERMS]
    for scene, terms in SCENE_TERMS.items():
        if any(t in query for t in terms):
            words.append(scene)
    return list(dict.fromkeys(words))


def match(query: str, strategies_dir: Path, top: int = 3) -> list[dict]:
    """返回按相关度降序的候选卡片列表（仅作粗筛，结论须由智能体核证）。"""
    cards = load_cards(strategies_dir)
    tokens = _tokens(query)
    scored = []
    for card in cards:
        haystack = " ".join(
            card[f] for f in ("篇名", "白话释义", "核心模型", "适用场景", "不适用场景")
        )
        hits = [t for t in tokens if t in haystack]
        if hits:
            scored.append({
                "篇号": card["篇号"],
                "篇名": card["篇名"],
                "score": len(hits),
                "hits": hits,
                "适用场景": card["适用场景"],
            })
    scored.sort(key=lambda x: (-x["score"], int(x["篇号"])))
    return scored[:top]


def main() -> int:
    parser = argparse.ArgumentParser(description="破境谋略卡片关键词粗筛")
    parser.add_argument("query", help="局面描述")
    parser.add_argument("--top", type=int, default=3)
    args = parser.parse_args()
    strategies_dir = Path(__file__).resolve().parent.parent / "references" / "strategies"
    for item in match(args.query, strategies_dir, args.top):
        print(f"第{item['篇号']}篇 {item['篇名']} | 命中 {item['score']} | 适用：{item['适用场景']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

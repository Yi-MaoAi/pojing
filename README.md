# 破境 · Pojing

> © 2026 KouZiQiang · Pojing Community License v1.0 · 非商用免费，商用需书面授权 <lyxiaokou@126.com>

> 以《孙子兵法》七十二谋略模型，把真实困境拆成清晰的局面，再给出有出处、能执行的破法。

一个面向 WorkBuddy 的**谋略破局顾问**：先追问看清局，再匹配 1 篇主策 + 0–2 篇辅策，输出「局面拆解 / 主策与出处 / 分步骤行动 / 可直接使用的话术 / 风险与反制及备选策」，并请用户打分反馈。

## 两种安装方式（同一套知识资产）

| 方式 | 适用 | 操作 |
|---|---|---|
| **WorkBuddy 专家模式**（推荐） | 想直接在专家中心对话 | 使用 `expert/` 目录注册为「我的专家」；或在 WorkBuddy 中导入专家包 |
| **WorkBuddy 技能** | 想用 `@pojing` 或触发词唤起 | 将本仓库打包为顶层直接含 `SKILL.md` 的 zip →「添加技能 → 上传技能」→ 新开会话 |

触发词：`破境`、`用孙子兵法帮我破局`、`我遇到个难题`、`怎么破这个局`。

## 目录结构

```
pojing/
├── SKILL.md                 # 技能入口：触发词、铁律、四步法
├── README.md
├── LICENSE  NOTICE  DISCLAIMER.md  CONTRIBUTING.md  SECURITY.md
├── references/
│   ├── sop.md               # 处境采集→谋略匹配→方案输出→反馈收口
│   ├── report-template.md   # 五段式方案模板
│   ├── scenario-index.md    # 场景→候选篇目速查
│   └── strategies/          # 72 张结构化模型卡 + README 目录
├── scripts/                 # 纯标准库辅助工具（可选增强）
├── examples/                # 脱敏实测样例与反馈格式
├── tests/                   # unittest
├── expert/                  # WorkBuddy Agent 型专家包
│   ├── .codebuddy-plugin/plugin.json
│   ├── agents/pojing.md
│   └── avatars/pojing.png
└── .github/workflows/ci.yml
```

## 本地校验

```bash
python scripts/validate_cards.py          # 72 张卡片字段与篇号连续性
python scripts/match.py "同事总把活推给我"  # 关键词粗筛
python scripts/feedback_stats.py examples/sample-feedback.jsonl
python -m unittest discover -s tests -v
```

核心对话能力**不依赖脚本**：即使运行通道只能读 `SKILL.md` 与 `references/`，也能按 SOP 完整工作。

## 72 篇模型卡怎么来的

- 古籍原文取自《孙子兵法》公有领域本文，据用户提供的扫描件 OCR 校对，个别异体字按通行本规范。
- 白话释义、核心模型、适用场景、不适用场景、风险提醒、关联篇目均为本项目**自研**。
- **本仓库不包含源 PDF 扫描件、OCR 全文、现代译读与视觉图**。源资料版权归济南不知文化传播有限公司所有，请勿上传或分发。

## 实测与验证状态

- `examples/sample-runs.md`：6 例脱敏真样本（覆盖同事相处、工作调用、生意竞争、创业拓市、商业竞技 + 1 例情绪倾诉边界），5 例有效样本四维均分 4.75 / 4.8 / 5.0 / 5.0，出处全部可核。
- **外部用户 7 天试用与执行率尚待采集**，当前属于验证版，不宣称已完成用户效果验证。

## 许可

Pojing Community License v1.0（Source-Available）：源码公开、非商用免费、商用需书面授权（<lyxiaokou@126.com>）。详见 `LICENSE` 与 `NOTICE`。
